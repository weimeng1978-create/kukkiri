"""Windows Job Objects: tie every helper process (ffmpeg, ffprobe, part workers) to its owner, so none
outlives a restore that is stopped, closed or crashes and keeps the video files locked.

Every process started inside a job joins it automatically; with KILL_ON_JOB_CLOSE, Windows kills them
all when the last handle to the job closes, i.e. when the owning process ends for any reason."""
from __future__ import annotations

import sys

_SELF: list = []

if sys.platform == "win32":
    import ctypes
    from ctypes import wintypes

    _k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _k32.CreateJobObjectW.restype = wintypes.HANDLE
    _k32.CreateJobObjectW.argtypes = (wintypes.LPVOID, wintypes.LPCWSTR)
    _k32.SetInformationJobObject.argtypes = (wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD)
    _k32.AssignProcessToJobObject.argtypes = (wintypes.HANDLE, wintypes.HANDLE)
    _k32.TerminateJobObject.argtypes = (wintypes.HANDLE, wintypes.UINT)
    _k32.OpenProcess.restype = wintypes.HANDLE
    _k32.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    _k32.CloseHandle.argtypes = (wintypes.HANDLE,)
    _k32.GetCurrentProcess.restype = wintypes.HANDLE

    class _IoCounters(ctypes.Structure):
        _fields_ = [(n, ctypes.c_ulonglong) for n in ("ReadOperationCount", "WriteOperationCount",
                                                      "OtherOperationCount", "ReadTransferCount",
                                                      "WriteTransferCount", "OtherTransferCount")]

    class _BasicLimits(ctypes.Structure):
        _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                    ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                    ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                    ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
                    ("SchedulingClass", wintypes.DWORD)]

    class _ExtendedLimits(ctypes.Structure):
        _fields_ = [("BasicLimitInformation", _BasicLimits), ("IoInfo", _IoCounters),
                    ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
                    ("PeakProcessMemoryLimit", ctypes.c_size_t), ("PeakJobMemoryLimit", ctypes.c_size_t)]

    _EXTENDED_LIMIT_INFORMATION = 9
    _KILL_ON_JOB_CLOSE = 0x2000
    _PROCESS_SET_QUOTA, _PROCESS_TERMINATE = 0x0100, 0x0001


def create():
    """A new job that kills all of its processes when its last handle closes (None off Windows or on failure)."""
    if sys.platform != "win32":
        return None
    job = _k32.CreateJobObjectW(None, None)
    if not job:
        return None
    info = _ExtendedLimits()
    info.BasicLimitInformation.LimitFlags = _KILL_ON_JOB_CLOSE
    if not _k32.SetInformationJobObject(job, _EXTENDED_LIMIT_INFORMATION, ctypes.byref(info), ctypes.sizeof(info)):
        _k32.CloseHandle(job)
        return None
    return job


def assign(job, pid: int) -> bool:
    """Put a running process (and so everything it starts from now on) into the job."""
    if job is None or not pid:
        return False
    h = _k32.OpenProcess(_PROCESS_SET_QUOTA | _PROCESS_TERMINATE, False, int(pid))
    if not h:
        return False
    try:
        return bool(_k32.AssignProcessToJobObject(job, h))
    finally:
        _k32.CloseHandle(h)


def terminate(job) -> None:
    """Kill every process in the job now."""
    if job is not None:
        _k32.TerminateJobObject(job, 1)


def close(job) -> None:
    if job is not None:
        _k32.CloseHandle(job)


def bind_self() -> bool:
    """Put this process in a job of its own: whatever it starts (ffmpeg, workers) is killed when it ends,
    however it ends (stopped, its window closed, killed from Task Manager, crashed)."""
    if _SELF or sys.platform != "win32":
        return bool(_SELF)
    job = create()
    if job is None:
        return False
    if not _k32.AssignProcessToJobObject(job, _k32.GetCurrentProcess()):
        _k32.CloseHandle(job)
        return False
    _SELF.append(job)  # never closed: the handle goes away with this process, and the job kills the rest
    return True
