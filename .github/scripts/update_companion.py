"""Discover official Companion images and update Home Assistant add-on metadata."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

STABLE = Path("bitfocus-companion")
BETA = Path("bitfocus-companion-beta")
IMAGE = "ghcr.io/bitfocus/companion/companion"
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"
DIGEST = r"sha256:[0-9a-f]{64}"
CONFIG_VERSION = re.compile(r'^version: "([^"\r\n]+)"(?=\r?$)', re.M)
STAGE = re.compile(
    rf'^FROM {re.escape(IMAGE)}:[\w.\-]+(?:@{DIGEST})? AS (aarch64|amd64)_image(?=\r?$)',
    re.M,
)


def read(path):
    return path.read_bytes().decode("utf-8")


def write(path, content):
    path.write_bytes(content.encode("utf-8"))


def replace_one(pattern, replacement, content):
    result, count = re.subn(pattern, replacement, content)
    if count != 1:
        raise ValueError(f"Expected exactly one match for {pattern}; found {count}")
    return result


def config_version(folder):
    match = CONFIG_VERSION.search(read(folder / "config.yaml"))
    if not match:
        raise ValueError(f"No version in {folder}/config.yaml")
    return match.group(1)


def stable_key(version):
    if not re.fullmatch(rf"{VERSION}(?:\.[0-9]+)?", version):
        raise ValueError(f"Unexpected stable add-on version: {version}")
    parts = tuple(map(int, version.split(".")))
    return parts + (0,) * (4 - len(parts))


LEGACY_BETA = re.compile(rf"({VERSION})-beta\.([0-9]+)")
BETA_BUILD = re.compile(rf"({VERSION})[+-]([0-9]+)-(?:main|beta)-[0-9a-f]+")


def beta_key(version):
    # Compare numerically by release and build count, not by Docker tag text.
    match = BETA_BUILD.fullmatch(version) or LEGACY_BETA.fullmatch(version)
    if not match:
        raise ValueError(f"Unexpected beta version: {version}")
    return tuple(map(int, match.group(1).split("."))) + (int(match.group(2)),)


def beta_version(build):
    # Preserve the entire upstream BUILD identifier. Home Assistant uses
    # the add-on version as a Docker tag, whose syntax excludes '+'.
    if not BETA_BUILD.fullmatch(build):
        raise ValueError(f"Unexpected Companion main build: {build!r}")
    return build.replace("+", "-", 1)


def same_beta_images(digests):
    dockerfile = read(BETA / "Dockerfile")
    return all(
        f"@{digest} AS {arch}_image" in dockerfile
        for arch, digest in digests.items()
    )


def beta_update_allowed(version, digests):
    if not BETA.exists():
        return True
    current = config_version(BETA)
    key, current_key = beta_key(version), beta_key(current)
    # Allow a one-time naming migration of exactly the same pinned build.
    return key > current_key or (
        key == current_key
        and LEGACY_BETA.fullmatch(current) is not None
        and same_beta_images(digests)
    )


def platform_digests(index):
    result = {}
    for arch, docker_arch in (("amd64", "amd64"), ("aarch64", "arm64")):
        matches = [
            item["digest"]
            for item in index.get("manifests", [])
            if item.get("platform", {}).get("os") == "linux"
            and item.get("platform", {}).get("architecture") == docker_arch
        ]
        if len(matches) != 1 or not re.fullmatch(DIGEST, matches[0]):
            raise ValueError(f"Expected one linux/{docker_arch} image manifest")
        result[arch] = matches[0]
    return result


def command(*args):
    return subprocess.check_output(args, text=True).strip()


def discover(channel):
    if channel == "stable":
        release = json.loads(command("gh", "api", "repos/bitfocus/companion/releases/latest"))
        tag = release["tag_name"]
        if release["draft"] or release["prerelease"] or not re.fullmatch(rf"v{VERSION}", tag):
            raise ValueError("Latest GitHub release is not a stable Companion version")
        version = tag[1:]
        if stable_key(version) <= stable_key(config_version(STABLE)):
            return None
    else:
        tag = "main"

    ref = f"{IMAGE}:{tag}"
    inspect = subprocess.run(
        ["docker", "buildx", "imagetools", "inspect", "--raw", ref],
        text=True, capture_output=True,
    )
    if inspect.returncode:
        if re.search(r"not found|manifest unknown|404", inspect.stderr, re.I):
            print(f"::notice::{ref} has not been published yet; retrying next run")
            return None
        raise RuntimeError(inspect.stderr)
    try:
        digests = platform_digests(json.loads(inspect.stdout))
    except ValueError as exc:
        print(f"::warning::{ref}: {exc}; retrying next run")
        return None

    if channel == "beta":
        if BETA.exists() and same_beta_images(digests):
            if not LEGACY_BETA.fullmatch(config_version(BETA)):
                return None
        # Read the actual build version from the published amd64 image, not
        # the source branch (its latest commit may not have built yet).
        build = command(
            "docker", "run", "--rm", "--network", "none", "--entrypoint", "cat",
            f"{ref}@{digests['amd64']}", "/app/BUILD",
        )
        version = beta_version(build)
        if not beta_update_allowed(version, digests):
            print("Ignoring an older or already installed beta build")
            return None

    return {"version": version, "tag": tag, **digests}


def apply(channel, version, tag, aarch64, amd64):
    if channel == "stable":
        if not re.fullmatch(VERSION, version) or tag != f"v{version}":
            raise ValueError("Invalid stable release")
        if stable_key(version) <= stable_key(config_version(STABLE)):
            raise ValueError("Refusing to downgrade or reinstall stable")
        folder = STABLE
    else:
        if tag != "main" or not BETA_BUILD.fullmatch(version) or "+" in version:
            raise ValueError("Invalid beta build or tag")
        folder = BETA

    digests = {"aarch64": aarch64, "amd64": amd64}
    if not all(re.fullmatch(DIGEST, d) for d in digests.values()):
        raise ValueError("Invalid image digest")
    if channel == "beta" and not beta_update_allowed(version, digests):
        raise ValueError("Refusing to downgrade or reinstall beta")

    new_beta = channel == "beta" and not folder.exists()
    source = STABLE if new_beta else folder
    config = read(source / "config.yaml")
    dockerfile = read(source / "Dockerfile")
    stages = STAGE.findall(dockerfile)
    if sorted(stages) != ["aarch64", "amd64"]:
        raise ValueError(f"Unexpected Dockerfile base stages: {stages}")
    dockerfile = STAGE.sub(
        lambda m: f"FROM {IMAGE}:{tag}@{digests[m.group(1)]} AS {m.group(1)}_image",
        dockerfile,
    )
    config = replace_one(CONFIG_VERSION, f'version: "{version}"', config)
    if new_beta:
        config = replace_one(
            re.compile(r'^name: "[^"\r\n]+"(?=\r?$)', re.M),
            'name: "Bitfocus Companion (Beta)"', config,
        )
        config = replace_one(
            re.compile(r'^slug: "[^"\r\n]+"(?=\r?$)', re.M),
            'slug: "bitfocus_companion_beta"', config,
        )
        config = replace_one(
            re.compile(r'^description: "[^"\r\n]+"(?=\r?$)', re.M),
            'description: "Bitfocus Companion beta builds for Home Assistant (experimental)"', config,
        )
        # Never start the experimental channel automatically on boot.
        config = replace_one(re.compile(r'^boot: auto(?=\r?$)', re.M), "boot: manual", config)
        folder.mkdir()
        for name in ("run.sh", "icon.png"):
            shutil.copy2(source / name, folder / name)

    previous = "" if new_beta else read(folder / "CHANGELOG.md")
    link = (
        f"https://github.com/bitfocus/companion/releases/tag/{tag}"
        if channel == "stable" else "https://github.com/bitfocus/companion/commits/main/"
    )
    log = f"## {version}\n\n- Updated to the official Companion {channel} image.\n- [Upstream changes]({link})\n\n"
    write(folder / "config.yaml", config)
    write(folder / "Dockerfile", dockerfile)
    write(folder / "CHANGELOG.md", log + previous)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("check", "apply"))
    parser.add_argument("channel", choices=("stable", "beta"))
    parser.add_argument("--version")
    parser.add_argument("--tag")
    parser.add_argument("--aarch64")
    parser.add_argument("--amd64")
    args = parser.parse_args()
    if args.mode == "check":
        candidate = discover(args.channel)
        outputs = {"update": "true", **candidate} if candidate else {"update": "false"}
        print(json.dumps(outputs))
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
            for key, value in outputs.items():
                print(f"{key}={value}", file=stream)
    else:
        apply(args.channel, args.version, args.tag, args.aarch64, args.amd64)


if __name__ == "__main__":
    main()
