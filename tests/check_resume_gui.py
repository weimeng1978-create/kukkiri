"""Manual check (offscreen): no online update check, and the queue + kept restore come back after a restart.
Run: python.exe tests\\check_resume_gui.py   (from the kukkiri-main\\kukkiri folder)"""
import os, sys, json, tempfile
from pathlib import Path
os.environ["QT_QPA_PLATFORM"] = "offscreen"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from PySide6 import QtCore, QtNetwork
from PySide6.QtWidgets import QApplication
from kukkiri import gui
from kukkiri.split import job_dir

tmp = Path(tempfile.mkdtemp())
ini = tmp / "k.ini"
gui.QSettings = lambda *_a: QtCore.QSettings(str(ini), QtCore.QSettings.Format.IniFormat)
gui._nvidia_gpus = lambda: []
made = []
orig = QtNetwork.QNetworkAccessManager.get
QtNetwork.QNetworkAccessManager.get = lambda self, req: made.append(req.url().toString()) or orig(self, req)
app = QApplication.instance() or QApplication([])

src = tmp / "clip.mp4"; src.write_bytes(b"x")
other = tmp / "next.mp4"; other.write_bytes(b"x")
out = tmp / "clip.kukkiri-kiyo-ltx-v1.2.mp4"
job_dir(out).mkdir()
(job_dir(out) / "part000.json").write_text("{}")

w = gui.MainWindow()
for _ in range(30):
    app.processEvents(); QtCore.QThread.msleep(100)   # past the old 2 s update-check timer
assert not made, f"network requests at startup: {made}"
assert not hasattr(w, "_net"), "update checker created"
print("1) no update check / announcements at startup: OK")

w.add_files([str(src), str(other)])
w.set_section(1, "0:10", "0:30")
w.jobs[0].resume_output, w.jobs[0].status = out, "Paused"
w._save_resume()
saved = json.loads(QtCore.QSettings(str(ini), QtCore.QSettings.Format.IniFormat).value("resume_queue"))
print("saved queue:", saved)
w.close(); del w

w2 = gui.MainWindow()
assert [j.src for j in w2.jobs] == [src, other], w2.jobs
assert w2.jobs[0].resume_output == out and w2.jobs[1].resume_output is None
assert (w2.jobs[1].start, w2.jobs[1].duration) == ("0:10", "0:30")
print("status shown:", w2.table.item(0, gui._STATUS).text(), "|", w2.statusBar().currentMessage())
print("2) queue and kept restore reloaded after restart: OK")

# a carried-over job keeps its output name (so its kept parts are used)
w2.outdir.setText(str(tmp))
w2.cancelled = False
started = []
gui.QProcess.start = lambda self, prog, args: started.append(args)
w2._next()
args = started[0]
assert args[args.index("-o") + 1] == str(out), args
assert w2.proc.processEnvironment().value("KUKKIRI_RESUMABLE") == "1"
print("3) resumed run uses", Path(args[args.index('-o') + 1]).name, "with KUKKIRI_RESUMABLE=1: OK")
w2.proc = None
print("ALL GUI CHECKS PASSED")
