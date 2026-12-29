"""Keeps the app on the latest PhoneBox release. Used by .github/workflows/release.yml; only the standard library.

  update.py plan [--now] [--repackage]   decides whether there is something to publish
  update.py apply --agent V --app V --amd64 SHA --arm64 SHA   writes that version into the repository
"""

import argparse
import json
import os
import re
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

UPSTREAM = "ersinkoc/phonebox"
ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "phonebox" / "config.yaml"
DOCKERFILE = ROOT / "phonebox" / "Dockerfile"
CHANGELOG = ROOT / "phonebox" / "CHANGELOG.md"

# PhoneBox often publishes a fix a few hours after a release: a scheduled run waits this long before taking a new one
WAIT_HOURS = 6
# Versions kept in the changelog that Home Assistant shows
KEEP = 10
VERSION = re.compile(r"\d+\.\d+\.\d+")


def number(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def download(url: str) -> str:
    headers = {"User-Agent": "ha-app-phonebox"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as answer:
        return answer.read().decode()


def current() -> dict[str, str]:
    docker = DOCKERFILE.read_text("utf-8")
    pinned = {name: re.search(rf"^ARG {name}=(\S+)$", docker, re.M)[1]
              for name in ("AGENT_VERSION", "AGENT_SHA256_AMD64", "AGENT_SHA256_ARM64")}
    return {
        "app": re.search(r'^version: "([\d.]+)"$', CONFIG.read_text("utf-8"), re.M)[1],
        "agent": pinned["AGENT_VERSION"],
        "amd64": pinned["AGENT_SHA256_AMD64"],
        "arm64": pinned["AGENT_SHA256_ARM64"],
    }


def next_package(app: str, agent: str) -> str:
    """0.13.5 -> 0.13.5.1 -> 0.13.5.2: the same PhoneBox release, packaged again."""
    return f"{agent}.{int(app[len(agent) + 1:] or 0) + 1}"


def checksums(version: str) -> dict[str, str]:
    text = download(f"https://github.com/{UPSTREAM}/releases/download/v{version}/SHA256SUMS-{version}.txt")
    listed = {name: sha for sha, name in (line.split() for line in text.splitlines() if line.strip())}
    found = {}
    for arch, rid in (("amd64", "linux-x64"), ("arm64", "linux-arm64")):
        sha = listed[f"PhoneBoxAgent-{version}-{rid}.tar.gz"]
        if not re.fullmatch(r"[0-9a-f]{64}", sha):
            raise SystemExit(f"Unexpected checksum for {rid}: {sha!r}")
        found[arch] = sha
    return found


def plan(now: bool, repackage: bool) -> None:
    have = current()
    latest = json.loads(download(f"https://api.github.com/repos/{UPSTREAM}/releases/latest"))
    version = latest["tag_name"].removeprefix("v")
    if not VERSION.fullmatch(version):
        raise SystemExit(f"Unexpected release name: {latest['tag_name']!r}")
    age = (datetime.now(UTC) - datetime.fromisoformat(latest["published_at"])).total_seconds() / 3600
    result = have | {"changed": "false"}
    if number(version) > number(have["agent"]):
        if now or age >= WAIT_HOURS:
            result = {"app": version, "agent": version, "changed": "true"} | checksums(version)
        else:
            print(f"PhoneBox {version} is {age:.1f} hours old: waiting until it is {WAIT_HOURS}.")
    if repackage and result["changed"] == "false":
        result |= {"app": next_package(have["app"], have["agent"]), "changed": "true"}
    print(json.dumps(result, indent=2))
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as file:
            file.writelines(f"{key}={value}\n" for key, value in result.items())


def notes(agent: str) -> str:
    """The section of this version in PhoneBox's own changelog, with its headings one level lower."""
    text = download(f"https://raw.githubusercontent.com/{UPSTREAM}/v{agent}/CHANGELOG.md")
    section = re.search(rf"^## \[?v?{re.escape(agent)}\b[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return re.sub(r"^#", "##", section[1].strip(), flags=re.M) if section else ""


def apply(agent: str, app: str, amd64: str, arm64: str) -> None:
    had = current()
    CONFIG.write_text(re.sub(r'^version: ".*"$', f'version: "{app}"', CONFIG.read_text("utf-8"), flags=re.M), "utf-8")
    docker = DOCKERFILE.read_text("utf-8")
    for name, value in (("AGENT_VERSION", agent), ("AGENT_SHA256_AMD64", amd64), ("AGENT_SHA256_ARM64", arm64)):
        docker = re.sub(rf"^ARG {name}=.*$", f"ARG {name}={value}", docker, flags=re.M)
    DOCKERFILE.write_text(docker, "utf-8")
    if app == had["app"]:
        return
    if agent == had["agent"]:
        body = f"PhoneBox {agent}, packaged again: see the [changes](https://github.com/marcolinux46/ha-app-phonebox/commits/main)."
    else:
        body = f"PhoneBox {agent} ([release](https://github.com/{UPSTREAM}/releases/tag/v{agent})).\n\n{notes(agent)}"
    old = re.split(r"^(?=## )", CHANGELOG.read_text("utf-8"), flags=re.M)
    CHANGELOG.write_text("".join([old[0], f"## {app}\n\n{body.strip()}\n\n", *old[1:KEEP]]).rstrip() + "\n", "utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    planning = commands.add_parser("plan")
    planning.add_argument("--now", action="store_true", help="take a new release without waiting")
    planning.add_argument("--repackage", action="store_true", help="publish again although PhoneBox did not change")
    applying = commands.add_parser("apply")
    for name in ("agent", "app", "amd64", "arm64"):
        applying.add_argument(f"--{name}", required=True)
    options = vars(parser.parse_args())
    {"plan": plan, "apply": apply}[options.pop("command")](**options)


if __name__ == "__main__":
    main()
