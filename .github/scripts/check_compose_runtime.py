"""Verify the Python runtime and permissions inside the production Compose app."""
import os
import pwd
import shutil
import sys
from pathlib import Path


venv = Path("/opt/venv")
if Path(sys.prefix) != venv or sys.prefix == sys.base_prefix:
    sys.exit(f"Expected Python in {venv}, got {sys.prefix}")
print(f"Python environment: {sys.prefix}")

app_uid = pwd.getpwnam("app").pw_uid
if app_uid == 0 or os.geteuid() != app_uid:
    sys.exit("The permission check must run as the non-root app user")

# /proc lists real, effective, saved and filesystem UIDs, in that order.
uid_line = next(line for line in Path("/proc/1/status").read_text().splitlines()
                if line.startswith("Uid:"))
if int(uid_line.split()[2]) != app_uid:
    sys.exit("PID 1 must run as app")

uvicorn = str(venv / "bin" / "uvicorn")
argv = Path("/proc/1/cmdline").read_bytes().split(b"\0")
if shutil.which("uvicorn") != uvicorn or os.fsencode(uvicorn) not in argv:
    sys.exit(f"Expected PID 1 to run {uvicorn}")
print(f"Uvicorn: {uvicorn} (PID 1, app, UID {app_uid})")

# Check directories too, since write access would allow replacing a package.
def fail_on_error(error):
    raise error


for directory, subdirs, files in os.walk(venv, onerror=fail_on_error):
    for path in [Path(directory), *(Path(directory) / name for name in subdirs + files)]:
        if os.access(path, os.W_OK, effective_ids=True):
            sys.exit(f"Unexpected write access for app: {path}")
print(f"Verified: app has no write access under {venv}")
