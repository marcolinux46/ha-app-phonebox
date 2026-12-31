"""Runs the PhoneBox agent and the nginx that shows its settings page in the Home Assistant sidebar.

Settings and pairings are kept in /data, which survives restarts and updates. The agent itself is part of the image.
"""

import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

AGENT = Path("/opt/phonebox/PhoneBoxAgent")
CONFIG_HOME = Path("/data/config")
DATA_HOME = Path("/data/share")
SETTINGS = CONFIG_HOME / "PhoneBox" / "config.json"
USER = "phonebox"
PORT = 8770  # the agent's local port, only on 127.0.0.1; nginx.conf uses it too
RESTART_CODE = 75  # the agent asks its service manager for a restart ("Restart to apply")

stopping = False


def log(text: str) -> None:
    print(f"[app] {text}", flush=True)


def prepare() -> None:
    """Creates the folders and makes sure the agent uses our local port, whatever was saved or imported."""
    for folder in (SETTINGS.parent, DATA_HOME / "PhoneBox"):
        folder.mkdir(parents=True, exist_ok=True)
    subprocess.run(["chown", "-R", f"{USER}:{USER}", CONFIG_HOME, DATA_HOME], check=True)
    set_port()


def set_port() -> None:
    """Saves our port the way PhoneBox's own installer does. On a first start this also writes the default settings."""
    if SETTINGS.exists() and re.search(rf'^  "port"\s*:\s*{PORT}\b', SETTINGS.read_text("utf-8"), re.M):
        return
    done = start([str(AGENT), "--print-install-dir", "--save-port", str(PORT)],
                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    output, _ = done.communicate(timeout=60)
    if done.returncode:
        log(f"The local port could not be saved, so the settings page may not open: {output.strip()}")


def start(command: list[str], **options: object) -> subprocess.Popen:
    """Starts a program as the user phonebox, without Home Assistant's tokens in its environment."""
    env = {k: v for k, v in os.environ.items() if k not in ("SUPERVISOR_TOKEN", "HASSIO_TOKEN")}
    env |= {
        "HOME": f"/home/{USER}",
        "USER": USER,
        "XDG_CONFIG_HOME": str(CONFIG_HOME),
        "XDG_DATA_HOME": str(DATA_HOME),
    }
    return subprocess.Popen(command, env=env, user=USER, group=USER, extra_groups=[], **options)


def start_agent() -> subprocess.Popen:
    # Without a service manager the agent restarts by starting a copy of itself, which would run beside the one
    # started here. These are the variables systemd sets: with them it exits with RESTART_CODE instead.
    script = 'export INVOCATION_ID=home-assistant SYSTEMD_EXEC_PID=$$; exec "$0"'
    return start(["/bin/sh", "-c", script, str(AGENT)])


def stop(process: subprocess.Popen) -> None:
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(8)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def on_signal(*_: object) -> None:
    global stopping
    stopping = True


def main() -> int:
    signal.signal(signal.SIGTERM, on_signal)
    signal.signal(signal.SIGINT, on_signal)
    prepare()
    web = start(["nginx", "-c", "/app/nginx.conf", "-g", "daemon off;"])
    agent = start_agent()
    log("Settings: PhoneBox in the Home Assistant sidebar (administrators only).")
    code = 0
    while not stopping:
        if web.poll() is not None:
            log("The settings page stopped (is port 8772 used by another app?). Stopping.")
            code = 1
            break
        if (ended := agent.poll()) is not None:
            if ended == RESTART_CODE:
                log("The agent restarts to apply its settings.")
            else:
                log(f"The agent stopped (code {ended}): starting it again in 5 seconds.")
                time.sleep(5)
            if not stopping:
                set_port()
                agent = start_agent()
        time.sleep(0.5)
    stop(agent)
    stop(web)
    return code


if __name__ == "__main__":
    sys.exit(main())
