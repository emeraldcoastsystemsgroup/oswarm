#!/usr/bin/env python3
# CHANGE LOG
# -----------------------------------------------------------------------------
# SEQ | AUTHOR | DESCRIPTION
# -----------------------------------------------------------------------------
# 1 | maintainer@emeraldcoastsystemsgroup.com | Exercise public native-package authoring on the installer-selected image in an owned installation: source capture, confirmation, preview, install, real route, reload and removal. Retain only a nonsecret receipt.
"""Release acceptance using public distribution files and an owned example package."""
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


class Proof:
    def __init__(self):
        self.work = Path(tempfile.mkdtemp(prefix="oswarm-native-package-"))
        self.install = self.work / "server"
        self.catalog = self.work / "catalog"
        self.port = int(os.environ.get("TEST_PORT", "38971"))
        if self.port in (38788, 38798, 8787):
            raise ValueError("choose a dedicated disposable test port")
        self.base = f"http://127.0.0.1:{self.port}"
        self.password = secrets.token_urlsafe(24)
        self.session = ""
        self.output = Path(os.environ.get("OSWARM_PROOF_OUTPUT", "native-package-release.json")).resolve()
        self.receipt = {"scope": "public image and catalog, Linux x64 disposable installation; no model call", "checks": [], "status": "running"}
        self.env = dict(os.environ, OSWARM_DIR=str(self.install), OSWARM_PORT=str(self.port),
                        OSWARM_PROJECT="oswarm-native-docs-" + secrets.token_hex(4),
                        OSWARM_ADMIN_PASSWORD=self.password, OSWARM_NO_BROWSER="1")

    def command(self, *args, cwd=None, timeout=300):
        result = subprocess.run(args, cwd=cwd, env=self.env, text=True, capture_output=True, timeout=timeout)
        if result.returncode:
            safe = (result.stderr + "\n" + result.stdout).replace(self.password, "[fixture password]")
            raise RuntimeError(f"{args[0]} exited {result.returncode}: {safe[-1800:]}")
        return result.stdout.strip()

    def api(self, method, path, data=None, confirmed=False, anonymous=False):
        headers = {"Content-Type": "application/json"}
        if self.session and not anonymous:
            headers["Authorization"] = "Bearer " + self.session
        if confirmed:
            code, issued = self.api("POST", "/confirmations", {})
            assert code == 200, "cannot issue fixture confirmation"
            headers["x-oshal-confirm"] = issued["confirmation"]
        payload = json.dumps(data).encode() if data is not None else None
        request = urllib.request.Request(self.base + path, data=payload, method=method, headers=headers)
        try:
            response = urllib.request.urlopen(request, timeout=70)
        except urllib.error.HTTPError as error:
            response = error
        body = response.read().decode()
        try:
            value = json.loads(body)
        except json.JSONDecodeError:
            value = body
        return response.code, value

    def check(self, name, condition, detail=None):
        self.receipt["checks"].append({"name": name, "passed": bool(condition), **({"detail": detail} if detail else {})})
        self.save()
        if not condition:
            raise AssertionError(name + (": " + str(detail) if detail else ""))
        print("PASS: " + name, flush=True)

    def save(self):
        self.output.parent.mkdir(parents=True, exist_ok=True)
        self.output.write_text(json.dumps(self.receipt, indent=2) + "\n")

    def setup(self):
        self.command("bash", str(ROOT / "install/install.sh"), timeout=900)
        code, signed = self.api("POST", "/sessions", {"username": "admin", "password": self.password})
        self.check("generated test administrator signs in", code == 201)
        self.session = signed["session"]
        code, version = self.api("GET", "/version")
        self.check("installed public server reports its build", code == 200)
        self.receipt["server"] = version
        lock = dict(line.split("=", 1) for line in (ROOT / "install/docker/image-release.env").read_text().splitlines() if "=" in line and not line.startswith("#"))
        self.receipt["image"] = lock["IMAGE"]
        origin = json.loads((self.install / "applications/native-source-origin.json").read_text())
        self.receipt["catalog_commit"] = origin["commit"]

    def prepare_example(self):
        self.catalog.mkdir()
        target = self.catalog / "native-docs-example"
        shutil.copytree(self.install / "applications/hello-oshal", target)
        for path in target.rglob("*"):
            if path.is_file() and path.suffix in (".js", ".cjs", ".mjs", ".yaml", ".yml", ".md", ".json"):
                path.write_text(path.read_text().replace("hello-oshal", "native-docs-example").replace("requiresAuth: false", "requiresAuth: true"))
        self.command("git", "init", "-q", "-b", "main", cwd=self.catalog)
        self.command("git", "remote", "add", "origin", "https://example.test/native-docs/catalog", cwd=self.catalog)
        self.command("git", "add", "native-docs-example", cwd=self.catalog)
        self.command("git", "-c", "user.name=Example Maintainer", "-c", "user.email=maintainer@example.test", "commit", "-qm", "Owned native authoring example", cwd=self.catalog)
        commit = self.command("git", "rev-parse", "HEAD", cwd=self.catalog)
        capture = {"version": 1, "origin": "https://example.test/native-docs/catalog", "reference": "main", "commit": commit, "provenance": "reconstructed-from-origin"}
        (self.catalog / "native-source-origin.json").write_text(json.dumps(capture))
        # The shipped server runs as uid 10001, not the test runner. Expose only
        # this nonsecret example catalog; installation credentials stay private.
        for path in [self.catalog, *self.catalog.rglob("*")]:
            path.chmod(0o755 if path.is_dir() else 0o644)
        override = "services:\n  kernel:\n    volumes:\n      - type: bind\n        source: " + str(self.catalog) + "\n        target: /opt/oshal/private-applications\n        read_only: true\n        bind:\n          create_host_path: false\n"
        (self.install / "compose.docs.yaml").write_text(override)
        self.compose("up", "-d", "kernel")
        import time
        for _ in range(90):
            try:
                if self.api("GET", "/readyz")[0] == 200:
                    return
            except (OSError, urllib.error.URLError):
                pass
            time.sleep(1)
        raise RuntimeError("disposable kernel did not become ready with example catalog")

    def compose(self, *args):
        return self.command("docker", "compose", "-f", "compose.yaml", "-f", "compose.docs.yaml", *args, cwd=self.install)

    def exercise(self):
        code, available = self.api("GET", "/api/swarm/registries/available")
        self.check("captured development source is available", code == 200 and any(s.get("scope") == "private" for s in available.get("sources", [])), {"http_status": code, "source_scopes": [s.get("scope") for s in available.get("sources", [])], "unbound": available.get("unbound", [])})
        source = next(s["source"] for s in available["sources"] if s.get("scope") == "private")
        body = {"id": "docs-example", "source": source, "trusted": True}
        code, _ = self.api("POST", "/api/swarm/registries", body)
        self.check("source trust without confirmation is refused", code in (403, 428))
        code, _ = self.api("POST", "/api/swarm/registries", body, confirmed=True)
        self.check("explicit source confirmation is admitted", code == 200, {"http_status": code})
        code, preview = self.api("GET", "/api/swarm/registries/docs-example/native-preview/native-docs-example")
        self.check("native preview measures the package artifact", code == 200 and bool(preview.get("artifact")), {"http_status": code})
        install = {"registry": "docs-example", "package": "native-docs-example", "expected": preview["artifact"], "consented": preview["radius"]}
        code, _ = self.api("POST", "/api/swarm/registries/native-install", install)
        self.check("package installation without confirmation is refused", code in (403, 428))
        code, result = self.api("POST", "/api/swarm/registries/native-install", install, confirmed=True)
        self.check("previewed native package installs", code == 200 and result.get("status") == "installed", {"http_status": code})
        code, response = self.api("GET", "/api/native-docs-example/ping")
        self.check("real sandboxed route returns the example identity", code == 200 and response.get("app") == "native-docs-example", {"http_status": code})
        code, _ = self.api("GET", "/api/native-docs-example/ping", anonymous=True)
        self.check("example business route refuses an anonymous request", code in (401, 403))
        code, page = self.api("GET", "/api/native-docs-example/app")
        self.check("actual example page is served", code == 200 and isinstance(page, str) and "<!doctype html>" in page.lower())
        code, _ = self.api("POST", "/packages/native-docs-example/reload", {}, confirmed=True)
        self.check("native package reload succeeds", code == 200, {"http_status": code})
        code, response = self.api("GET", "/api/native-docs-example/ping")
        self.check("route still responds after reload", code == 200 and response.get("app") == "native-docs-example")

    def cleanup(self):
        if (self.install / "compose.yaml").exists():
            files = ["-f", "compose.yaml"]
            if (self.install / "compose.docs.yaml").exists():
                files += ["-f", "compose.docs.yaml"]
            self.command("docker", "compose", *files, "down", "--volumes", "--remove-orphans", cwd=self.install)
            remaining = self.command("docker", "ps", "-aq", "--filter", "label=com.docker.compose.project=" + self.env["OSWARM_PROJECT"])
            volumes = self.command("docker", "volume", "ls", "-q", "--filter", "label=com.docker.compose.project=" + self.env["OSWARM_PROJECT"])
            self.check("owned test containers and volumes are removed", not remaining and not volumes)
        shutil.rmtree(self.work)

    def orbit(self):
        if not os.environ.get("ORBIT_PACKAGE_DIR"):
            return
        self.env.update(OSWARM_PROOF_BASE=self.base, OSWARM_PROOF_SESSION=self.session)
        try:
            result = self.command("node", str(ROOT / "scripts/test-orbit-release.cjs"), timeout=70)
            self.receipt["orbit"] = json.loads(result)
        finally:
            self.env.pop("OSWARM_PROOF_SESSION", None)


def main():
    os.umask(0o077)
    proof = Proof()
    try:
        proof.setup()
        proof.prepare_example()
        proof.exercise()
        proof.orbit()
        proof.receipt["status"] = "passed"
    except Exception as error:
        proof.receipt["status"] = "failed"
        proof.receipt["failure"] = str(error).replace(proof.password, "[fixture password]")
        raise
    finally:
        try:
            proof.cleanup()
        except Exception as error:
            proof.receipt["status"] = "failed"
            proof.receipt["cleanup_failure"] = str(error).replace(proof.password, "[fixture password]")
            raise
        finally:
            proof.save()


if __name__ == "__main__":
    main()
