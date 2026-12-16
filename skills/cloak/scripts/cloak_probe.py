#!/usr/bin/env python3
"""Read-only local Regents Cloak environment probe. Standard library only.

Detects host OS, installed `cloak` binary and CLI flavor (macOS Swift 14-cmd on 0.11.5+ / 13-cmd <= 0.11.4 vs.
Windows/Linux Rust 32-cmd baseline / 34-cmd on 0.11.0-1115 / 36-cmd on live 0.11.5-1517
(with `home` + `capabilities`),
control socket/pipe presence, optional localhost Cloak Incognito gateway reachability
(127.0.0.1:<port>), and platform capability posture (verified against live 0.11.5-1517
origin/main == origin/beta @ fb5a6bef4; macOS/Linux tag f9a5d9605; Windows tag 4dff71014). Makes zero mutations, refuses HTTP redirects off loopback, and
never prints secret values.

Usage:
    python3 scripts/cloak_probe.py
    python3 scripts/cloak_probe.py --json
    python3 scripts/cloak_probe.py --port 8742 --api-key-env CLOAK_API_KEY --json
    python3 scripts/cloak_probe.py --no-network --json
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import socket
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

PLATFORM_POSTURE: dict[str, dict[str, Any]] = {
    "macos": {
        "stability": "most_stable_primary",
        "shell": "native SwiftUI/AppKit (Apple Silicon)",
        "note": (
            "macOS is the primary and most stable Cloak build (live synchronized 0.11.5-1517 Stable & Beta, "
            "Homebrew 0.11.5,1517, macOS 26.0+, Sparkle delta updates, Apple notarization, Cloak Agent v1, and all 8 on-demand "
            "runtime pack definitions including anon_funds_aztec, anon_funds_zama, and macOS 26.2+ Seatbelt mlx_serve)."
        ),
        "capabilities": {
            "zkapi_anon_inference": True,
            "sealed_linux_vm": "full (Apple Virtualization.framework, Pack linux_vm)",
            "local_engines": [
                "vmlx-swift (MLX)",
                "mlx_serve (macOS 26.2+ Seatbelt)",
                "nanoattention",
                "Metal llama.cpp + libmtmd",
                "Apple Foundation",
            ],
            "on_demand_runtime_packs": [
                "vmlx",
                "linux_vm",
                "anon_funds_ppv2",
                "anon_funds_zcash",
                "anon_funds_aztec",
                "anon_funds_zama",
                "orbio_incognito",
                "mlx_serve (macOS 26.2+)",
            ],
            "openface_swarm_p2p": "enabled (macOS Seatbelt sandbox-exec)",
            "aztec_stage1a_sandbox": True,
            "auto_updates": "Sparkle 2 (Stable + Beta feeds)",
            "gateway_healthz": False,
            "os_automation": ["AppleScript", "App Intents/Shortcuts", "macOS Services", "cloak:// URLs", "WidgetKit"],
            "work_and_science_ui": [
                "Taskmarket",
                "Bio + Molecule + marimo Notebooks (BioEmu2-MLX)",
                "Yukon Research Workbench",
                "Arkhai SCM Cockpit",
                "Pearl Workspace",
                "IMD Workspace",
                "Malibu Host Workbench",
                "Local Benchmarks (cloak-bench/1)",
                "Darkbloom Earn (macOS 27+)",
                "Antseed",
                "POIDH",
                "Routines",
                "LoRA Train",
            ],
        },
    },
    "windows": {
        "stability": "fast_follow_beta",
        "shell": "shared Rust core + Tauri v2 (WebView2)",
        "note": (
            "Windows 11 (live published windows-0.11.5 with Cloak Agent v1 AppContainer confinement) is a fast-follow prerelease "
            "that can lag macOS and omits zkAPI, MLX, on-demand runtime packs, Aztec helper, Chutes E2EE, and "
            "macOS-only Science/Notebook/Arkhai/Pearl/IMD/Malibu UIs."
        ),
        "capabilities": {
            "zkapi_anon_inference": False,
            "sealed_linux_vm": "partial (Hyper-V HCS requires Win 10/11 >=19041 + VirtualMachinePlatform + Hyper-V Administrators; no zkAPI disk)",
            "local_engines": ["llama-server (CPU + Vulkan + mtmd.dll)"],
            "on_demand_runtime_packs": [],
            "openface_swarm_p2p": "enabled via cloak-win-sandbox AppContainer (spawn_in_appcontainer) when supported; blocked if unsupported",
            "aztec_stage1a_sandbox": False,
            "auto_updates": "Tauri updater (minisigned windows/beta-update.json + .sig + SHA256SUMS.txt; Authenticode .exe signing pending)",
            "gateway_healthz": True,
            "os_automation": ["Windows Hello", "HKCU Run --background", "Named Pipe control"],
            "work_and_science_ui": ["Taskmarket", "Yukon Work tab", "Arkhai quote planner", "Antscan Network (read-only)"],
        },
    },
    "linux": {
        "stability": "fast_follow_beta",
        "shell": "shared Rust core + Tauri v2 (GTK3/WebKitGTK 4.1)",
        "note": (
            "Linux (live published linux-0.11.5 with Cloak Agent v1 & Taskmarket 10x) is a fast-follow prerelease "
            "that can lag macOS and omits Sealed VM launch (cloak start fails UnsupportedHardware), zkAPI, "
            "auto-updates, on-demand runtime packs, Aztec helper, OCR/audio transcription, and macOS-only Work/Science UIs."
        ),
        "capabilities": {
            "zkapi_anon_inference": False,
            "sealed_linux_vm": "unavailable (cloak start fails UnsupportedHardware; Tor starts independently; bubblewrap+Landlock workers)",
            "local_engines": ["llama-server (Vulkan + CPU; CUDA/ROCm in custom builds)"],
            "on_demand_runtime_packs": [],
            "openface_swarm_p2p": "conditional (requires Linux >=6.7 / Landlock ABI v4+ + seccomp-BPF)",
            "aztec_stage1a_sandbox": False,
            "auto_updates": "manual only (packages unsigned; verify SHA256SUMS)",
            "gateway_healthz": True,
            "os_automation": ["cloak service (systemd --user)", "cloak quickbar/wheel (Wayland)", "Polkit + SO_PEERCRED"],
            "work_and_science_ui": ["Taskmarket", "Yukon Work tab", "Arkhai basic quote planner", "Antscan Network (read-only)"],
        },
    },
}


def detect_os() -> str:
    sys_name = platform.system().lower()
    if sys_name == "darwin":
        return "macos"
    if sys_name == "windows":
        return "windows"
    return "linux"


def find_cloak_binary(host_os: str) -> tuple[str | None, list[str]]:
    candidates: list[str] = []
    which_bin = shutil.which("cloak")
    if which_bin:
        candidates.append(which_bin)
    if host_os == "macos":
        for p in (
            "/Applications/Cloak.app/Contents/MacOS/cloak",
            "/usr/local/bin/cloak",
            str(Path.home() / ".local/bin/cloak"),
        ):
            if Path(p).is_file() and p not in candidates:
                candidates.append(p)
    elif host_os == "linux":
        for p in ("/usr/bin/cloak", "/usr/local/bin/cloak", str(Path.home() / ".local/bin/cloak")):
            if Path(p).is_file() and p not in candidates:
                candidates.append(p)
    return (candidates[0] if candidates else None), candidates


def detect_cli_flavor(binary: str | None) -> dict[str, Any]:
    if not binary:
        return {"found": False, "flavor": "not_found", "detected_commands": []}
    try:
        proc = subprocess.run(
            [binary, "--help"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        help_text = (proc.stdout or "") + "\n" + (proc.stderr or "")
    except (OSError, subprocess.SubprocessError) as exc:
        return {"found": True, "path": binary, "flavor": "unreadable", "error": str(exc)}

    has_crypto_status = bool(re.search(r"^\s+crypto-status\b", help_text, re.M))
    has_mcp_bridge = bool(re.search(r"^\s+mcp-bridge\b", help_text, re.M))
    has_serve = bool(re.search(r"^\s+serve\b", help_text, re.M))
    has_pearl = bool(re.search(r"^\s+pearl\b", help_text, re.M))
    has_bench = bool(re.search(r"^\s+bench\b", help_text, re.M))
    has_home = bool(re.search(r"^\s+home\b", help_text, re.M))
    has_capabilities = bool(re.search(r"^\s+capabilities\b", help_text, re.M))
    if has_serve:
        if has_home and has_capabilities:
            flavor = "rust_cloak_cli_36cmd_beta"
        elif has_pearl and has_bench:
            flavor = "rust_cloak_cli_34cmd_main"
        elif has_pearl:
            flavor = "rust_cloak_cli_33cmd_pearl"
        else:
            flavor = "rust_cloak_cli_32cmd"
    elif has_crypto_status:
        flavor = "macos_swift_cli_14cmd" if has_mcp_bridge else "macos_swift_cli_13cmd"
    else:
        flavor = "unknown"

    sample = [
        cmd
        for cmd in (
            "status",
            "start",
            "doctor",
            "scrub",
            "mcp-proxy",
            "mcp-bridge",
            "serve",
            "agents",
            "models",
            "pearl",
            "bench",
            "home",
            "capabilities",
            "siwa",
            "trust",
            "service",
            "crypto-status",
            "verify-release",
            "taskmarket",
            "record",
        )
        if re.search(rf"^\s+{re.escape(cmd)}\b", help_text, re.M)
    ]
    return {"found": True, "path": binary, "flavor": flavor, "detected_commands": sample}


def find_control_channel(host_os: str) -> dict[str, Any]:
    if host_os == "macos":
        sock = Path.home() / "Library/Application Support/Regents Cloak/control/cloak.sock"
        return {"kind": "unix_socket", "path": str(sock), "exists": sock.exists()}
    if host_os == "linux":
        env_override = os.environ.get("CLOAK_CONTROL_SOCKET")
        if env_override:
            sock = Path(env_override)
        else:
            runtime_dir = os.environ.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}"
            sock = Path(runtime_dir) / "regents-cloak/control.sock"
        return {"kind": "unix_socket", "path": str(sock), "exists": sock.exists()}
    return {
        "kind": "windows_named_pipe",
        "pattern": r"\\.\pipe\sh.regents.cloak.control.<USER_SID>",
        "exists": None,
    }


def query_cloak_status(binary: str | None) -> dict[str, Any] | None:
    if not binary:
        return None
    try:
        proc = subprocess.run(
            [binary, "status", "--json"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        raw = (proc.stdout or "").strip()
        if raw.startswith("{"):
            return {"exit_code": proc.returncode, "json": json.loads(raw)}
        return {"exit_code": proc.returncode, "text": raw[:400], "stderr": (proc.stderr or "").strip()[:400]}
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        return {"error": str(exc)}


MAX_RESPONSE_BYTES = 262_144  # 256 KiB cap on loopback gateway responses


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Strict redirect blocker so probes to 127.0.0.1 can never leave loopback."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[override]
        raise urllib.error.HTTPError(
            req.full_url,
            code,
            f"Refused HTTP {code} redirect off loopback",
            headers,
            fp,
        )


def probe_gateway(port: int, api_key_env: str | None) -> dict[str, Any]:
    result: dict[str, Any] = {"host": "127.0.0.1", "port": port, "listening": False}
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=1.5):
            result["listening"] = True
    except OSError:
        return result

    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirectHandler())

    # 1. Try Rust cloak-door /healthz (returns 401 unauth / 404 auth on macOS Swift CloakDoor)
    try:
        req = urllib.request.Request(f"http://127.0.0.1:{port}/healthz", method="GET")
        with opener.open(req, timeout=2.0) as resp:
            body = json.loads(resp.read(MAX_RESPONSE_BYTES).decode("utf-8", errors="replace"))
            result["healthz"] = {"status": resp.status, "body": body}
            result["gateway_flavor"] = "rust_cloak_door"
    except urllib.error.HTTPError as err:
        result["healthz"] = {"status": err.code}
        if 300 <= err.code < 400:
            result["healthz"]["error"] = "redirect_blocked_off_loopback"
        elif err.code in (401, 404):
            result["gateway_flavor"] = "macos_swift_cloak_door_likely"
    except (OSError, json.JSONDecodeError) as exc:
        result["healthz"] = {"error": str(exc)}

    # 2. Optional zero-usage /v1/models check if caller supplied --api-key-env
    if api_key_env:
        token = os.environ.get(api_key_env, "").strip()
        if not token:
            result["models_check"] = {"skipped": f"env var {api_key_env} is empty or unset"}
        else:
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/v1/models",
                method="GET",
                headers={
                    "Authorization": f"Bearer {token}",
                    "X-Cloak-Health-Check": "1",
                },
            )
            try:
                with opener.open(req, timeout=4.0) as resp:
                    payload = json.loads(resp.read(MAX_RESPONSE_BYTES).decode("utf-8", errors="replace"))
                    models = [m.get("id") for m in payload.get("data", []) if isinstance(m, dict) and m.get("id")]
                    result["models_check"] = {
                        "status": resp.status,
                        "model_count": len(models),
                        "sample_models": models[:5],
                        "privacy_mode_header": resp.headers.get("X-Cloak-Privacy-Mode"),
                    }
            except urllib.error.HTTPError as err:
                if 300 <= err.code < 400:
                    result["models_check"] = {"status": err.code, "error": "redirect_blocked_off_loopback"}
                else:
                    err_body = err.read(MAX_RESPONSE_BYTES).decode("utf-8", errors="replace")[:300]
                    result["models_check"] = {"status": err.code, "error_body": err_body}
            except (OSError, json.JSONDecodeError) as exc:
                result["models_check"] = {"error": str(exc)}
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only local Regents Cloak probe (OS, CLI flavor, control channel, gateway)."
    )
    parser.add_argument("--port", type=int, default=8742, help="Cloak Incognito localhost port (default: 8742)")
    parser.add_argument(
        "--api-key-env",
        default=None,
        help="Optional env var holding a cloak-* key for zero-usage GET /v1/models check (never printed)",
    )
    parser.add_argument(
        "--no-network",
        action="store_true",
        help="Skip localhost socket/HTTP probe and cloak status subprocess (offline posture only)",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = parser.parse_args()
    if not (1 <= args.port <= 65535):
        parser.error("--port must be between 1 and 65535")

    host_os = detect_os()
    binary, candidates = find_cloak_binary(host_os)
    posture = PLATFORM_POSTURE[host_os]

    report: dict[str, Any] = {
        "os": host_os,
        "platform_release": platform.platform(),
        "arch": platform.machine(),
        "stability": posture["stability"],
        "platform_note": posture["note"],
        "capabilities": posture["capabilities"],
        "cli": detect_cli_flavor(binary)
        if not args.no_network
        else {"found": binary is not None, "path": binary, "flavor": "skipped_no_network"},
        "cli_candidates": candidates,
        "control_channel": find_control_channel(host_os),
    }

    if not args.no_network:
        report["cloak_status"] = query_cloak_status(binary)
        report["gateway"] = probe_gateway(args.port, args.api_key_env)
    else:
        report["cloak_status"] = {"skipped": "--no-network"}
        report["gateway"] = {"skipped": "--no-network"}

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"OS: {report['os']} ({report['arch']}) — {report['stability']}")
    print(f"Note: {report['platform_note']}")
    print(f"CLI: {report['cli'].get('path') or 'not found'} (flavor: {report['cli'].get('flavor')})")
    ctrl = report["control_channel"]
    print(f"Control channel: {ctrl.get('kind')} -> {ctrl.get('path') or ctrl.get('pattern')} (exists={ctrl.get('exists')})")
    gw = report["gateway"]
    if isinstance(gw, dict) and "listening" in gw:
        print(f"Gateway 127.0.0.1:{args.port}: listening={gw['listening']} flavor={gw.get('gateway_flavor', 'unknown')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
