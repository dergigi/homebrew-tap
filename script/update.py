#!/usr/bin/env python3
"""Update only from a published stable release with matching asset checksums."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import urllib.request

INSTALLERS = {
    "goop": {"arm": "goop-macos-arm64.dmg", "intel": "goop-macos-x64.dmg"},
    "feather-desktop": {"sha256": "Feather-macos-arm64.zip"},
}
FORMULA = "syncthing-observatory"
ROOT = Path(__file__).resolve().parents[1]


def fetch(url):
    headers = {"User-Agent": "dergigi-homebrew-update"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as response:
        return response.read()


def stable_tag(release):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch(r"v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", tag):
        raise ValueError("Expected a published stable SemVer release")
    return tag


def validated_release(token, release, manifest):
    tag = stable_tag(release)
    assets = {a["name"]: a for a in release["assets"]}
    if len(assets) != len(release["assets"]):
        raise ValueError("Duplicate release assets")
    base = f"https://github.com/dergigi/{token}/releases/download/{tag}/"
    checksum_asset = assets["SHA256SUMS"]
    if checksum_asset["browser_download_url"] != base + "SHA256SUMS":
        raise ValueError("Unexpected checksum URL")
    if checksum_asset.get("digest") != "sha256:" + hashlib.sha256(manifest).hexdigest():
        raise ValueError("Checksum manifest does not match GitHub's digest")
    hashes = {}
    for line in manifest.decode().splitlines():
        digest, name = line.split(maxsplit=1)
        name = name.lstrip("*")
        if name in hashes or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError("Invalid or duplicate checksum")
        hashes[name] = digest
    result = {}
    for label, name in INSTALLERS[token].items():
        asset = assets[name]
        if asset["browser_download_url"] != base + name or asset["size"] <= 0:
            raise ValueError("Unexpected installer metadata")
        digest = hashes[name]
        if asset.get("digest") != "sha256:" + digest:
            raise ValueError("Installer checksum does not match GitHub's digest")
        result[label] = digest
    return tag[1:], result


def update_cask(text, version, hashes):
    old = re.search(r'^  version "([0-9.]+)"$', text, re.M).group(1)
    if tuple(map(int, version.split('.'))) < tuple(map(int, old.split('.'))):
        raise ValueError("Refusing to downgrade the cask")
    text, count = re.subn(r'^  version "[0-9.]+"$', f'  version "{version}"', text, flags=re.M)
    if count != 1:
        raise ValueError("Expected one version")
    for label, digest in hashes.items():
        field = "sha256" if label == "sha256" else label + ":"
        pattern = rf'({field}\s+")[0-9a-f]{{64}}(")'
        text, count = re.subn(pattern, rf'\g<1>{digest}\2', text)
        if count != 1:
            raise ValueError(f"Expected one checksum for {label}")
    return text


def update_formula(text, version):
    base = f"https://github.com/dergigi/{FORMULA}/archive/refs/tags/v"
    pattern = rf'^  url "{re.escape(base)}([0-9.]+)\.tar\.gz"\n  sha256 "([a-f0-9]{{64}})"$'
    matches = re.findall(pattern, text, re.M)
    if len(matches) != 1:
        raise ValueError("Expected one Observatory source archive and checksum")
    old, _ = matches[0]
    if version == old:
        return text
    if tuple(map(int, version.split("."))) <= tuple(map(int, old.split("."))):
        raise ValueError("Refusing to downgrade the formula")
    url = f"{base}{version}.tar.gz"
    digest = hashlib.sha256(fetch(url)).hexdigest()
    return re.sub(pattern, f'  url "{url}"\n  sha256 "{digest}"', text, flags=re.M)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("token", choices=[*INSTALLERS, FORMULA])
    token = parser.parse_args().token
    release = json.loads(fetch(f"https://api.github.com/repos/dergigi/{token}/releases/latest"))
    tag = stable_tag(release)
    version = tag[1:]
    if token == FORMULA:
        path = ROOT / "Formula" / f"{token}.rb"
        old = path.read_text()
        new = update_formula(old, version)
    else:
        manifest = fetch(f"https://github.com/dergigi/{token}/releases/download/{tag}/SHA256SUMS")
        version, hashes = validated_release(token, release, manifest)
        path = ROOT / "Casks" / f"{token}.rb"
        old = path.read_text()
        new = update_cask(old, version, hashes)
    if old != new:
        path.write_text(new)
        print(f"Updated {token} to {version}")
    else:
        print(f"{token} {version} is current")


if __name__ == "__main__":
    main()
