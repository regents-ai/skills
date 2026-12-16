#!/usr/bin/env python3
"""Deterministic offline Regents Cloak inference-rail compatibility advisor.

Standard library only. Mirrors §4.1 and §4.2 of references/full-skill.md (verified
against regents-ai/cloak live 0.11.5-1517 Mac Stable & Synced Beta [origin/main == origin/beta @ fb5a6bef4]).

Usage:
    python3 scripts/route_advisor.py --example
    python3 scripts/route_advisor.py --os macos --profile privateCloud --needs-claude --needs-tools
    python3 scripts/route_advisor.py --os macos --profile privateCloud --offline --json
    python3 scripts/route_advisor.py --os macos --profile privateCloud --include-beta --json
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from typing import Any

PROFILE_LEVEL = {"localOnly": 0, "anonCloud": 1, "privateCloud": 2}


@dataclass(frozen=True)
class RailSpec:
    id: str
    name: str
    release_status: str  # "origin_main" | "origin_beta"
    min_profile: str
    os_support: tuple[str, ...]
    serves_claude: bool
    supports_streaming: bool
    rust_incremental_sse: bool
    supports_tools: bool
    supports_vision: bool
    no_cloud_plaintext: bool
    client_verified_tee: bool
    strict_privacy_boundary: bool
    payment_unlinkable: bool
    rewords_locally: bool
    leaks: str
    caveats: str


RAILS: tuple[RailSpec, ...] = (
    RailSpec(
        id="local",
        name="Local ($0 built-in workers or 127.0.0.1 loopback)",
        release_status="origin_main",
        min_profile="localOnly",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=True,
        no_cloud_plaintext=True,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=True,
        rewords_locally=False,
        leaks="Nothing leaves the device for built-in workers (external loopback servers carry externalLoopbackUnverified caveat).",
        caveats="Open-weight models only (Claude aliases map on /v1/messages); vmlx/nano are macOS-only while Windows/Linux use llama-server.",
    ),
    RailSpec(
        id="zkapi",
        name="Anon Inference (zkAPI one-time ZK keys over Tor)",
        release_status="origin_main",
        min_profile="anonCloud",
        os_support=("macos",),
        serves_claude=True,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=True,
        rewords_locally=True,
        leaks="Zero payment/IP linkage (key reuse = 0), but NO E2EE: upstream model host sees locally reworded plaintext; content/timing can still correlate.",
        caveats="macOS ONLY (zkapi_supported_on_platform == false on Windows/Linux). Requires linux_vm pack + cloak start; buffered SSE; ~35-78s turn settlement; 30-day deposit expiry.",
    ),
    RailSpec(
        id="near",
        name="NEAR AI Cloud (Intel TDX + NVIDIA GPU TEE, E2EE v4)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=True,
        client_verified_tee=True,
        strict_privacy_boundary=True,
        payment_unlinkable=False,
        rewords_locally=False,
        leaks="Prompt encrypted to attested enclave (E2EE v4 + PQ TLS), but NEAR API key links account/billing; enable nearTor to hide client IP.",
        caveats="Strict privacy boundary (returns 503 rather than downgrading to non-attested routes); open-weight owned_by == nearai models only; E2EE v4 streaming supported.",
    ),
    RailSpec(
        id="orbio_incognito",
        name="Orbio Incognito (zero-network attested E2EE worker)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=False,
        rust_incremental_sse=False,
        supports_tools=False,
        supports_vision=False,
        no_cloud_plaintext=True,
        client_verified_tee=True,
        strict_privacy_boundary=True,
        payment_unlinkable=False,
        rewords_locally=False,
        leaks="Encrypted to attested enclave (Phala v2 / NEAR v3 / Orbio-Private), but keyCustodyAppraised is false and Orbio OAuth account/billing remain linked.",
        caveats="Single-turn text ONLY: rejects streaming, tools, vision, structured outputs, and multi-role with HTTP 422 capability_unsupported; strict privacy boundary (never fails over); pack auto-downloads on macOS only.",
    ),
    RailSpec(
        id="phala",
        name="Phala Private AI Gateway (Intel TDX gateway + Ed25519 receipt)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=True,
        strict_privacy_boundary=True,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Verified gateway TEE sees locally reworded plaintext; API key links account; proof covers gateway and declared public commit, not model weights.",
        caveats="Strict privacy boundary (never downgrades); contractual ZDR + per-reply Ed25519 receipt (blocks reply if receipt verification fails); buffered SSE.",
    ),
    RailSpec(
        id="tempo",
        name="Boundless + Tempo MPP (USDC.e HTTP 402 over Tor)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=True,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=True,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Serving host sees locally reworded plaintext; single Tempo wallet/channel correlates activity on-chain and at Boundless; no verified contractual ZDR.",
        caveats="Serves real Anthropic Claude models on all 3 OSes; buffered SSE; non-cancellable once accepted; OpenAI /v1/chat/completions requires exact catalog model ID.",
    ),
    RailSpec(
        id="venice",
        name="Venice AI (Base USDC x402 or BYO key, Private/TEE tiers)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=True,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Venice proxy sees locally reworded plaintext; single Base wallet or API key links turns; Venice TEE labels are provider-reported, NOT client-verified.",
        caveats="Open-weight Private/TEE models enforced (halts on tier downgrade); Tor or optional Direct HTTPS.",
    ),
    RailSpec(
        id="surplus",
        name="Surplus (@AskSurplus strict /zdr endpoint)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Gateway and serving host see locally reworded plaintext; Base USDC wallet or API key links turns; contractual ZDR.",
        caveats="surplusRequireZDR defaults to true (strict /zdr/v1/chat/completions; blocks if ZDR cannot be enforced).",
    ),
    RailSpec(
        id="opengradient_private",
        name="OpenGradient Private (chunked OHTTP proxy)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=True,
        payment_unlinkable=False,
        rewords_locally=False,
        leaks="OHTTP hides prompt from relay and IP from proxy, but commercial upstreams (Anthropic/OpenAI/Google/xAI) receive plaintext; verifies RSA-PSS registry sig, not local TDX quote.",
        caveats="Strict privacy boundary (never downgrades); developer API key or CLI-auth session; no local prompt rewording.",
    ),
    RailSpec(
        id="opengradient_verified",
        name="OpenGradient Verified (Base $OPG x402 + pinned TLS)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=True,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Base $OPG wallet is linkable and commercial upstreams receive plaintext from proxy TEE.",
        caveats="Strict privacy boundary (never downgrades); PRIVATE settlement default avoids on-chain prompt hashes.",
    ),
    RailSpec(
        id="orbio_gateway",
        name="Orbio Gateway (standard OAuth cloud gateway)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=True,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Non-attested TLS; Orbio gateway and serving host see locally reworded plaintext; OAuth account-linked.",
        caveats="True incremental SSE in Rust cloak-door; buffered SSE on macOS.",
    ),
    RailSpec(
        id="chutes",
        name="Chutes (SN64 Standard HTTPS)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Standard HTTPS only: serving host and Chutes gateway see plaintext; account-linked API key.",
        caveats="Enabling chutes_e2ee_enabled is blocked (501 chutes_e2ee_not_configured) everywhere; catalog marks windows: false for E2EE.",
    ),
    RailSpec(
        id="prime_inference",
        name="Prime Inference (OpenAI-compat API key)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Non-TEE TLS; Prime (and third-party host on PrimeGateway models) sees plaintext; account-linked.",
        caveats="Cloak-side local spend cap only; conservative 8K/4K fallback on incomplete metadata.",
    ),
    RailSpec(
        id="openrouter",
        name="OpenRouter (API key or loopback PKCE)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=True,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="OpenRouter and serving host see plaintext; classified SafetyRetentionPossible unless Safety Retention is disabled in OpenRouter account.",
        caveats="Cloak forces plugins: [] and strict ZDR provider filter when enabled; suppresses attribution headers outside PrivateCloud.",
    ),
    RailSpec(
        id="engy",
        name="Engy (SN53 certified ZDR default)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Serving host sees plaintext; account-linked; contractual ZDR; TOPLOC proofs are ProofReceivedUnverified.",
        caveats="Returns 503 engy_no_eligible_worker when no worker matches ZDR/region constraints.",
    ),
    RailSpec(
        id="deepinfra",
        name="DeepInfra (OpenAI-compat API key)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Serving host sees plaintext; account-linked; direct models document ZDR with exceptions, but third-party models are not yet filtered by Cloak.",
        caveats="True incremental SSE in Rust cloak-door.",
    ),
    RailSpec(
        id="akashml",
        name="AkashML (managed credits API key)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Serving host sees plaintext; account-linked; NOT ZDR (up to 30-day error-log retention).",
        caveats="True incremental SSE in Rust cloak-door.",
    ),
    RailSpec(
        id="pearl",
        name="Pearl Inference (Global/EU/Custom residency)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=False,
        supports_tools=True,
        supports_vision=True,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=True,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Pearl sees plaintext over HTTPS (opt-in pearl_tor); account-linked sk-prl-infapi-* key; StorePromptsPosture defaults to UnknownUserDeclared.",
        caveats="Live on 0.11.5-1517 (Pearl v2 + Wave C): adds POST /v1/completions, persisted Global/EU/Custom residency & pearl_tor, pre-await concurrency/residency safety, native virtualized scrolling, 422 capability guards, 4 MiB SSE cap, strict dynamic GET /models, zero cross-provider failover; Workspace UI is macOS-only.",
    ),
    RailSpec(
        id="malibu",
        name="Malibu Cloud (https://api.malibu.tech/v1)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Serving hosts see plaintext (non-TEE; all_verified covers weight hashes only); account-linked mp_* Keychain API key.",
        caveats="Live on 0.11.5-1517: privateCloudOnly, default glm-5.3-flash-uncensored, enforces n=1 (400 malibu_unsupported_n); Host Workbench UI is macOS-only.",
    ),
    RailSpec(
        id="antseed",
        name="Antseed (P2P Buyer — local proxy http://127.0.0.1:8377)",
        release_status="origin_main",
        min_profile="privateCloud",
        os_support=("macos", "windows", "linux"),
        serves_claude=False,
        supports_streaming=True,
        rust_incremental_sse=True,
        supports_tools=True,
        supports_vision=False,
        no_cloud_plaintext=False,
        client_verified_tee=False,
        strict_privacy_boundary=False,
        payment_unlinkable=False,
        rewords_locally=True,
        leaks="Antseed sellers see plaintext prompts and are never private; requires PrivateCloud and stops under LocalOnly/AnonCloud/Offline.",
        caveats="Live on 0.11.5-1517 (DoorRoute::Antseed, Cloud catalog id antseed_buyer); pairs with native Antseed Colony worker and 4 cloak_antseed_* MCP tools.",
    ),
)


def evaluate(
    target_os: str,
    profile: str,
    *,
    offline: bool = False,
    include_beta: bool = False,
    needs_claude: bool = False,
    needs_streaming: bool = False,
    needs_incremental_sse: bool = False,
    needs_tools: bool = False,
    needs_vision: bool = False,
    no_account_link: bool = False,
    needs_tee: bool = False,
    no_cloud_plaintext: bool = False,
) -> dict[str, Any]:
    effective_profile = "localOnly" if offline else profile
    prof_rank = PROFILE_LEVEL[effective_profile]
    compatible: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []

    for rail in RAILS:
        if rail.release_status != "origin_main" and not include_beta:
            continue
        reasons: list[str] = []
        if target_os not in rail.os_support:
            if rail.id == "zkapi":
                reasons.append("zkapi_unsupported_on_os (macOS only; zkapi_supported_on_platform == false on Windows/Linux)")
            else:
                reasons.append(f"unsupported_on_{target_os}")
        if offline and rail.id != "local":
            reasons.append("403 offline_session_active (Strict Offline Session collapses effectiveSecurityProfile to localOnly)")
        elif PROFILE_LEVEL[rail.min_profile] > prof_rank:
            reasons.append(f"security_profile_blocked (requires {rail.min_profile}, active {profile})")
        if needs_claude and not rail.serves_claude:
            reasons.append("no_real_claude_models (maps aliases to open-weight models on /v1/messages only)")
        if needs_streaming and not rail.supports_streaming:
            reasons.append("422 capability_unsupported (streaming blocked unconditionally)")
        if needs_incremental_sse and (target_os == "macos" or not rail.rust_incremental_sse):
            reasons.append("buffered_sse_only (macOS always buffers SSE; Rust increments only on compat streaming routes)")
        if needs_tools and not rail.supports_tools:
            reasons.append("422 capability_unsupported (tool calls blocked unconditionally)")
        if needs_vision and not rail.supports_vision:
            reasons.append("vision_not_supported_on_rail")
        if no_account_link and not rail.payment_unlinkable:
            reasons.append("account_or_wallet_linkable")
        if needs_tee and not rail.client_verified_tee:
            reasons.append("no_client_verified_tee_quote")
        if no_cloud_plaintext and not rail.no_cloud_plaintext:
            reasons.append("cloud_host_or_gateway_sees_plaintext")

        if reasons:
            rejected.append({"id": rail.id, "name": rail.name, "reasons": reasons})
        else:
            compatible.append(asdict(rail))

    os_note = (
        "macOS is the most stable and complete build."
        if target_os == "macos"
        else f"{target_os} is a fast-follow beta prerelease; it lags macOS and omits zkAPI, MLX, Aztec helper, and on-demand packs."
    )
    return {
        "os": target_os,
        "security_profile": profile,
        "effective_security_profile": effective_profile,
        "offline_session_enforced": offline,
        "include_beta": include_beta,
        "platform_note": os_note,
        "compatible_count": len(compatible),
        "compatible": compatible,
        "rejected": rejected,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic Regents Cloak inference-rail compatibility advisor (offline, stdlib only)."
    )
    parser.add_argument("--os", dest="target_os", choices=("macos", "windows", "linux"), default="macos")
    parser.add_argument("--profile", choices=("localOnly", "anonCloud", "privateCloud"), default="privateCloud")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Strict Offline Session active (offlineSessionEnforced collapses effectiveSecurityProfile to localOnly)",
    )
    parser.add_argument("--include-beta", action="store_true", help="Include any beta-only experimental rails (pearl, malibu, and antseed are live in 0.11.5)")
    parser.add_argument("--needs-claude", action="store_true", help="Require real Anthropic Claude models")
    parser.add_argument("--needs-streaming", action="store_true", help="Require stream: true support (buffered or incremental)")
    parser.add_argument("--needs-incremental-sse", action="store_true", help="Require unbuffered incremental SSE chunks")
    parser.add_argument("--needs-tools", action="store_true", help="Require tool calling support")
    parser.add_argument("--needs-vision", action="store_true", help="Require multimodal image support")
    parser.add_argument("--no-account-link", action="store_true", help="Forbid reusable API keys, OAuth accounts, or single wallets")
    parser.add_argument("--needs-tee", action="store_true", help="Require client-verified hardware TEE attestation")
    parser.add_argument("--no-cloud-plaintext", action="store_true", help="Forbid any cloud host or gateway seeing plaintext")
    parser.add_argument("--example", action="store_true", help="Run representative scenarios and print results")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if args.example:
        scenarios = [
            ("macOS coding agent needing real Claude + tools (privateCloud)", evaluate("macos", "privateCloud", needs_claude=True, needs_tools=True)),
            ("Linux coding agent wanting unlinkable cloud (anonCloud)", evaluate("linux", "anonCloud", no_account_link=True)),
            ("Windows agent requiring client-verified TEE + tools (privateCloud)", evaluate("windows", "privateCloud", needs_tee=True, needs_tools=True)),
            ("macOS 0.11.5 agent needing vision + tools", evaluate("macos", "privateCloud", include_beta=True, needs_vision=True, needs_tools=True)),
            ("macOS agent under Strict Offline Session (--offline)", evaluate("macos", "privateCloud", offline=True, include_beta=True)),
        ]
        if args.json:
            print(json.dumps([{"scenario": label, "result": res} for label, res in scenarios], indent=2))
        else:
            for label, res in scenarios:
                ids = ", ".join(r["id"] for r in res["compatible"]) or "(none)"
                print(f"- {label}: compatible=[{ids}] ({res['platform_note']})")
        return 0

    result = evaluate(
        args.target_os,
        args.profile,
        offline=args.offline,
        include_beta=args.include_beta,
        needs_claude=args.needs_claude,
        needs_streaming=args.needs_streaming,
        needs_incremental_sse=args.needs_incremental_sse,
        needs_tools=args.needs_tools,
        needs_vision=args.needs_vision,
        no_account_link=args.no_account_link,
        needs_tee=args.needs_tee,
        no_cloud_plaintext=args.no_cloud_plaintext,
    )
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"OS={result['os']} Profile={result['security_profile']} "
            f"(effective={result['effective_security_profile']}, offline={result['offline_session_enforced']}) "
            f"Beta={result['include_beta']} — {result['platform_note']}"
        )
        print(f"Compatible ({result['compatible_count']}):")
        for item in result["compatible"]:
            print(f"  - {item['id']} [{item['release_status']}]: {item['name']}")
            print(f"    Leaks: {item['leaks']}")
            print(f"    Caveats: {item['caveats']}")
        if not result["compatible"]:
            print("  (none — review rejected reasons below)")
            for rej in result["rejected"][:6]:
                print(f"  x {rej['id']}: {'; '.join(rej['reasons'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
