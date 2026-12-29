"""Starts the built image as the Supervisor does and uses the settings page in a browser, through a fake ingress.

  python3 tests/test_app.py IMAGE AGENT_VERSION [folder for screenshots]
"""

import json
import os
import socket
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

IMAGE, VERSION = sys.argv[1:3]
SHOTS = Path(sys.argv[3]) if len(sys.argv) > 3 else None
HERE = Path(__file__).resolve().parent
SITE = "http://127.0.0.1:8123"
BASE = "/api/hassio_ingress/test-token"
APP, HOME, NETWORK, DATA = "pbtest-app", "pbtest-home", "pbtest-hassio", "pbtest-data"


def docker(*args: str, check: bool = True) -> str:
    done = subprocess.run(["docker", *args], capture_output=True, text=True)
    if check and done.returncode:
        raise SystemExit(f"docker {' '.join(args)}\n{done.stdout}{done.stderr}")
    return done.stdout.strip()


def clean() -> None:
    docker("rm", "-f", APP, HOME, check=False)
    docker("network", "rm", NETWORK, check=False)
    docker("volume", "rm", DATA, check=False)


def passed(what: str) -> None:
    print(f"ok  {what}", flush=True)


def wait(what: str, ready, seconds: int = 60):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        try:
            if value := ready():
                return value
        except (OSError, ValueError):
            pass
        time.sleep(0.5)
    raise AssertionError(f"Timeout: {what}")


def status_of(url: str, **headers: str) -> int:
    request = urllib.request.Request(url, headers={k.replace("_", "-"): v for k, v in headers.items()})
    try:
        with urllib.request.urlopen(request, timeout=10) as answer:
            return answer.status
    except urllib.error.HTTPError as error:
        return error.code


def agent(path: str, *options: str) -> dict:
    """Asks the agent from inside the app: it refuses programs of other users."""
    return json.loads(docker("exec", "-u", "phonebox", APP, "curl", "-s", "-m", "10", *options, f"http://127.0.0.1:8770{path}",
                             check=False) or "{}")


def info() -> dict:
    return agent("/api/info")


def agents() -> list[str]:
    return docker("exec", APP, "pgrep", "-x", "PhoneBoxAgent", check=False).split()


def saved() -> str:
    return docker("exec", APP, "cat", "/data/config/PhoneBox/config.json")


def basics() -> None:
    assert wait("the agent starts", info)["version"] == VERSION, "Another agent version is in the image"
    update = agent("/api/update")
    assert update["managedBy"] == "home-assistant" and not update["installed"], update
    passed(f"PhoneBox {VERSION} runs and leaves its updates to Home Assistant")

    pid = agents()[0]
    environ = docker("exec", "-u", "phonebox", APP, "cat", f"/proc/{pid}/environ")
    owner = docker("exec", APP, "stat", "-c", "%U", f"/proc/{pid}")
    assert "secret-token" not in environ and owner == "phonebox", owner
    passed("The agent is not root and does not see the Supervisor's token")

    for port in (8770, 8772):
        for address in {docker("network", "inspect", "bridge", "-f", "{{(index .IPAM.Config 0).Gateway}}"), "127.0.0.1"}:
            with socket.socket() as probe:
                probe.settimeout(3)
                is_open = probe.connect_ex((address, port)) == 0
            assert is_open == (port == 8770 and address == "127.0.0.1"), f"{address}:{port} open: {is_open}"
    other = docker("run", "--rm", "--network", NETWORK, "--ip", "172.30.32.9", "--entrypoint", "curl", IMAGE,
                   "-s", "-o", "/dev/null", "-w", "%{http_code}", "http://172.30.32.1:8772/")
    assert other == "403", other
    passed("The settings page answers only the Supervisor")

    status = status_of(f"{SITE}{BASE}/api/settings", Origin="https://other.example", Sec_Fetch_Site="cross-site")
    assert status == 403, status
    passed("A request from another web site is refused")


def page() -> None:
    with sync_playwright() as play:
        options = {"executable_path": os.environ["CHROME"]} if "CHROME" in os.environ else {}
        browser = play.chromium.launch(args=["--no-sandbox", "--no-proxy-server"], **options)
        tab = browser.new_page(viewport={"width": 1300, "height": 850})
        outside, errors, writes, inputs = [], [], [], []
        tab.on("request", lambda r: r.url.startswith(SITE) and BASE not in r.url and r.url != f"{SITE}/" and outside.append(r.url))
        tab.on("pageerror", lambda e: errors.append(str(e)))
        # the page asks for things that may not exist yet, such as a wallpaper: a 404 from the agent's API is an answer
        tab.on("response", lambda r: r.status >= 400 and not (r.status == 404 and f"{BASE}/api/" in r.url)
               and errors.append(f"{r.status} {r.url}"))
        tab.on("response", lambda r: r.request.method == "PUT" and writes.append((r.status, r.url)))
        tab.goto(f"{SITE}/")
        frame = wait("the settings page opens", lambda: next((f for f in tab.frames if f.url.endswith(f"{BASE}/")), None))
        frame.locator("#save").wait_for(state="attached", timeout=30_000)
        tab.wait_for_timeout(5000)
        if SHOTS:
            tab.screenshot(path=SHOTS / "settings.png")
        for part in ("#phones", "#pages", "#shortcuts", "#rules", "#general"):
            frame.evaluate("part => { location.hash = part }", part)
            tab.wait_for_timeout(1500)
            if SHOTS and part == "#pages":
                tab.screenshot(path=SHOTS / "pages.png")

        before = saved()
        frame.evaluate("[...document.querySelectorAll('input[type=checkbox]')].find(box => box.offsetParent).click()")
        tab.wait_for_timeout(1000)
        frame.locator("#save").first.click(force=True)
        tab.wait_for_timeout(2500)
        assert any(status == 200 and "/api/settings" in url for status, url in writes), f"Not saved: {writes}"
        assert saved() != before, "The settings file did not change"
        assert not outside, f"Requests outside the ingress path: {outside}"
        assert not errors, f"Errors: {errors}"
        browser.close()
    passed("The settings page works inside Home Assistant, and saves")


def restarts() -> None:
    # Wi-Fi on, and a port that does not match nginx: the app puts its own back
    docker("exec", APP, "python3", "-c", "import json,pathlib;p=pathlib.Path('/data/config/PhoneBox/config.json');"
           "c=json.loads(p.read_text());c['port']=8765;c['lan']['enabled']=True;p.write_text(json.dumps(c,indent=2))")
    old = agents()
    agent("/api/restart", "-o", "/dev/null", "--json", "{}")
    wait("the agent restarts", lambda: agents() and agents() != old and info())
    time.sleep(8)
    assert len(agents()) == 1, f"Agents running: {agents()}"
    assert info()["version"] == VERSION
    passed("'Restart to apply' starts one new agent, on the app's port")

    plain = ssl.create_default_context()
    plain.check_hostname, plain.verify_mode = False, ssl.CERT_NONE
    try:
        urllib.request.urlopen("https://127.0.0.1:8766/api/state", timeout=5, context=plain)
        raise AssertionError("The Wi-Fi port answered without a pairing")
    except urllib.error.HTTPError as error:
        assert error.code in (401, 403), error.code
    passed("The Wi-Fi port for the phones is open, and asks for a pairing")

    kept = saved()
    began = time.monotonic()
    docker("stop", "-t", "20", APP)
    code = docker("inspect", APP, "-f", "{{.State.ExitCode}}")
    assert code == "0" and time.monotonic() - began < 18, f"exit code {code}"
    docker("start", APP)
    wait("the app starts again", info)
    assert json.loads(saved())["lan"] == json.loads(kept)["lan"], "Settings lost"
    passed("The app stops cleanly and keeps its settings")


def main() -> None:
    clean()
    try:
        docker("network", "create", "--subnet", "172.30.32.0/23", "--gateway", "172.30.32.1", NETWORK)
        docker("run", "-d", "--name", HOME, "--network", NETWORK, "--ip", "172.30.32.2", "-p", "127.0.0.1:8123:8123",
               "-v", f"{HERE}:/tests:ro", "--entrypoint", "python3", IMAGE, "/tests/fake_home_assistant.py")
        docker("run", "-d", "--name", APP, "--init", "--network", "host", "-v", f"{DATA}:/data",
               "-e", "SUPERVISOR_TOKEN=secret-token", IMAGE)
        basics()
        page()
        restarts()
        print("All tests passed.")
    except BaseException:
        log = subprocess.run(["docker", "logs", "--tail", "60", APP], capture_output=True, text=True)
        print(log.stdout + log.stderr, file=sys.stderr)
        raise
    finally:
        clean()


if __name__ == "__main__":
    main()
