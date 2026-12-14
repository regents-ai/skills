# Beta, Audit, Custody, and Platform Risk Guide

Open this file whenever the user handles real funds, wallets, bridges, zkAPI deposits, Private Funds (PPv2, `ens_tor`, RAILGUN, Zcash, Aztec Stage 1A, Tacit dev-preview), or asks about Regents Cloak's audit posture, beta limitations, or platform security gaps. All `§` references point to `references/full-skill.md`; all `[X##]` markers resolve in `references/bibliography.md`.

## 1. Beta & Audit Status
**For:** all agents, Work/wallet operators

**Understand**
- Regents Cloak is **beta software** and has **not yet undergone an independent third-party security audit** [C1:22; D3:11,30; D4:12,194-195].
- Formal verification (`formal/`) runs during development and CI, not at runtime and not as a substitute for an external audit: live `0.11.0-1115` Mac Beta (`origin/main @ 5655ab48`, Waves #1–#16) carries 46 Everystate TLA+ models (214 configs), 6 OpenShell Z3 containment checks, and 13 Lean 4 `CloakPPv2` theorems (0 `sorryAx`); Section 3 next-beta (`origin/beta @ 4c79328c`, all 17/17 waves merged: 19 providers, 87 live MCP tools, 36 Rust CLI subcommands) expands Everystate to **47 models (219 configs)** adding the POIDH state-machine model [C1:22; B2:1-143; B20; B26; B29]. The bundled runtime catalog (`reference/formal-catalog.json`) and `reference/capability-manifest.v1.json` carry explicit build-time-only scope disclaimers [C35:484-501; B29].
- **`implemented` vs. `enforced` honesty (`reference/capability-manifest.v1.json` on `origin/beta @ 4c79328c`):** Consolidation Roadmap WP1–WP5 explicitly separates capabilities whose enforcement is wired end-to-end (`statusTier: "enforced"`: `strict_offline_pauses_updates`, `memory_benchmark_live_gate`, `local_server_discovery_read_only`, `model_artifact_clone_reuse`) from contracts that are built and unit-tested but pending full desktop/caller cutover (`statusTier: "implemented"`: `authoritative_policy_hash`, `exact_effect_approval_binding_v3` [`ApprovalBindingV3`], `universal_memory_governor` work leases, `property_matched_route_failover`, `bounded_observation_receipts_v2` [`ObservationBounds`], and `tuf_signed_attestation_pin_updates`) [B29]. Never claim an `"implemented"`-tier safeguard is already `"enforced"` in shipped runtime paths.
- Live funded Sepolia and Base Privacy Pools v2 transactions, physical USB Ledger/Trezor hardware wallet signing, RAILGUN mainnet audit, Zcash Phase 4 external cryptographic audit, and Aztec mainnet audit remain pending across all platforms [C1:22; C82:145; C84:23-29; D3:30; D4:121-123,194].

**Rules**
- Always tell the user that Cloak is unaudited beta software before they deposit funds, create a wallet, or enable a paid rail [C1:22; D3:11].
  - Why: users must size balances to beta risk rather than treating Cloak as an audited cold wallet.
- Always advise keeping working balances small (`$5` to `$20`; Cloak's `ChainBalanceSummary.exceeds_beta_guidance` flags balances above `$50`) [D3:11; C31:247].
  - Why: an unpatched bug, lost device, or expired zkAPI deposit can cause permanent loss of funds.
- Never claim that Cloak's TLA+, Z3, or Lean 4 checks prove the shipped binary is bug-free or audited [C1:22; C35:484-491].
  - Why: bounded models verify abstract designs at build time, not compiled native code or third-party dependencies.

## 2. Wallet Custody, Mainnet Locks & Irreversible Loss Traps
**For:** Work/wallet operators, all agents

**Understand**
- All Cloak wallets are self-custodial and sealed strictly to the current device with zero cloud sync (`kSecAttrAccessibleWhenUnlockedThisDeviceOnly` on macOS, Windows DPAPI, Linux Secret Service or explicit passphrase) [D3:13-28; C32:122-170; C41:273-333].
- Wiping the OS, deleting Keychain/keyring entries, or deleting Cloak's application data folder destroys unbacked-up funds permanently [D3:13-28].
- Portable `.cloakvault` backups cover **only** the 6 self-custodial EVM wallet kinds (`venice`, `tempo`, `arc`, `surplus`, `opengradient`, `taskmarket`) [C32:22-280]. They do **not** back up:
  - the guest-only LUKS2 **zkAPI** Ethereum wallet (`pay/disk.img`), which has no standalone seed export and must be withdrawn and transferred out before wiping a Mac [D3:25];
  - 12-word EVM shielded seeds (Privacy Pools v2 / RAILGUN) [C32:22-280];
  - 24-word ZIP-32 **Zcash** seeds (which use separate `.cloakzcash` v1 backups, Testnet Beta only with `CLOAK_ZCASH_MAINNET_AUDITED` compile-time locked) [D5:1-122; C43:10];
  - **Aztec Stage 1A–1C** Keychain DB keys (`sh.regents.cloak.aztec-wallet.<network>`, testnet/sandbox-only with `CLOAK_AZTEC_MAINNET_AUDITED` compile-time locked, dev-gated Stage 1B SwiftUI rail `090548d7` & Stage 1C send/inspect/encrypted backup + `CloakNoRedirectDelegate` `c0db59c3`, and prod-excluded via `verify_prod_exclusion.py`) [C84:23-29,190-222; B14; B30];
  - open Boundless Tempo MPP payment channels (which must be closed before switching machines) [D3:13-28].
- **Compile-time mainnet locks (no runtime env-var override):**
  - **RAILGUN (`wallet/engine/src/real_rails.rs`):** restricted to testchain `31337` and Sepolia `11155111` unless compiled with `--features railgun-mainnet-audited` (runtime `CLOAK_SHIELDED_MAINNET_EXECUTE` override removed) [C82:145].
  - **Zcash:** locked to Testnet Beta unless compiled with `CLOAK_ZCASH_MAINNET_AUDITED` [C43:10].
  - **Aztec Stage 1A–1C:** locked to testnet/sandbox unless compiled with `CLOAK_AZTEC_MAINNET_AUDITED`; Stage 1B/1C SwiftUI Private Funds rail (`090548d7`, `c0db59c3`) is dev-gated and wired into `PrivateFundsLifecycle` [C84:23-29; B14; B30].
  - **Tacit / STARFISH v2 Phase 2B (`origin/beta @ 4c79328c`, Wave #5 `55d2cf38` + Phase 2B `4c79328c`):** strictly compile-time dev-preview (`--features dev-private-funds` / `-DCLOAK_DEV_PRIVATE_FUNDS`); completely absent from production builds with zero runtime env-var unlock, Tor-only live RPC & `AnonCloud` policy gates, and its offline STARFISH verifier explicitly does **not** verify SP1 or Ziren ZK proofs [B10:105-232; B31].
- **Hardware custody & PPv2 honesty:**
  - USB hardware custody (`hardware_policy.rs`, `HW_CUSTODY_MODEL = "hardware_derived_software"`) derives software `0zk` keys via EIP-191 rather than proving Groth16 circuits on-device; Ledger Nano S (EOL) is hard-blocked fail-closed before semver parsing [C83:1-247; D4:121-123].
  - Privacy Pools v2 "Deposit into Private Funds" is two-step: Step 1 (public transfer to staging address) gives **no privacy** until Step 2 (shielding) completes [D3:32]. Deposit and ragequit verifier codehashes are unconditionally verified on sync and ASP-free Ragequit [C80:646-661].
  - Base/L2 Tor ENS (`ens_tor`) resolves via Ethereum Mainnet over Tor (`ens tor_required`) and does **not** yet support ENSIP-10 wildcard or `.base.eth` Basenames; users must verify the recipient controls the resolved `0x` address on the target L2 [C81:276-352].

**Rules**
- Never ask a user to paste a wallet private key, 12-word or 24-word seed phrase, or `.cloakvault` passphrase into chat or an agent tool [C32:22-280].
  - Why: agent transcripts, logs, and cloud model contexts are not valid key-custody boundaries.
- Before advising a machine wipe, OS reinstall, or migration, remind the user to: (1) export a `.cloakvault` backup for EVM wallets, (2) close open Boundless Tempo channels, (3) withdraw and transfer out any zkAPI ETH deposit, and (4) back up shielded EVM or `.cloakzcash` seeds separately (§10.1, §10.2) [D3:13-28].
  - Why: `.cloakvault` omits zkAPI, shielded seeds, and live payment-channel state.

## 3. zkAPI 30-Day Expiry & Operator Pause Risk
**For:** coding agents, Work/wallet operators

**Understand**
- Active zkAPI Ethereum Mainnet deposits expire after **30 days** at the smart-contract layer; after expiry, anyone can call `claimExpired` and the operator can take the remaining deposit [D3:56-68; D6:13,180-196].
- **Protocol asymmetry:** `deposit` and `mutualClose` are gated by `whenNotPaused`, whereas `claimExpired` is **not** — an operator pause can block withdrawal without pausing the 30-day expiry clock [D6:13].
- `ExpiryGuard` schedules reminders at days 20, 25, 28, and 29 (10d, 5d, 2d, and 1d left) and can auto-withdraw 3 days before expiry (day 27), **only while the machine is awake and Cloak is running** with enough wallet ETH for Ethereum Mainnet withdrawal gas [C33:82-91,157-264; D3:66-67].

**Rules**
- Never recommend leaving an unattended zkAPI deposit on a machine that may stay asleep or powered off past day 27 [D3:67; C33:157-264].
  - Why: local `ExpiryGuard` auto-withdraw cannot fire while the host is off or Cloak is closed.
- Always remind users funding zkAPI to leave a small un-deposited ETH gas buffer in their local zkAPI wallet outside the deposit [D3:56-68; C33:157-264].
  - Why: withdrawing before day 30 requires Ethereum Mainnet gas paid from outside the deposited note.

## 4. Known Platform & Cryptographic Security Caveats
**For:** all agents

**Understand**
- **macOS is the most stable and complete build; Windows 11 and Linux lag behind and carry extra beta caveats** (§3.2) [C1:17-22; C3:3-15]:
  - **Binary signing:** macOS releases are Apple Developer ID signed and notarized with Sparkle EdDSA (and optional ML-DSA-65 co-signing); Windows beta `.exe` installers are currently unsigned (the update feed is Minisign Ed25519 signed); **Linux packages are not cryptographically signed** and must be checked against published `SHA256SUMS-linux-*.txt` [C3:14,407; C42:16-18,341-344; C44:308].
  - **Linux headless secret storage:** Linux refuses silent plaintext `.cloak-secret-key` fallback in production unless `CLOAK_ALLOW_PLAINTEXT_KEYFILE=1` is explicitly set; Zcash strictly forbids `LocalKeyFile` and requires Freedesktop Secret Service or a passphrase of at least 12 characters [C41:324-333; C45:37-39,75-79].
  - **Linux AppImage Polkit:** Secrets Broker and biometric-gated actions fail closed on AppImage when `/usr/share/polkit-1/actions/sh.regents.cloak.policy` is absent; prefer `.deb`/`.rpm` [C46:115-158].
  - **Cloud Receipt Bundles (`cloak trust verify`):** `bundleSHA256` is an **unkeyed** SHA-256 digest (`is_cryptographically_signed() == false`), detecting accidental corruption rather than deliberate forgery, and does not offline-verify recorded NEAR signatures [C35:304-314].
  - **Cloak Mesh (`cloak mesh`):** `CloakMeshClient::transport_spki_pin_verified()` currently returns `false` because `reqwest` does not yet enforce a custom TLS SPKI pin during handshake (the pin is sent as an `X-Cloak-Mesh-Pin` header), and without `hmac_secret_hex` requests emit `X-Cloak-Mesh-Auth-Scheme: unauthenticated-marker-no-hmac` [C36:252-263].
  - **Loopback external servers:** Cloak tags discovered external loopback servers (Ollama, LM Studio, `mlx-serve`, etc.) as `externalLoopbackUnverified` because Cloak cannot verify whether plugins or proxies inside those servers forward prompts off-device [C29:209-264,388-397].
  - **marimo notebook sandboxing honesty:** `marimo --sandbox` / `uv` isolates Python packages **only** — it does **not** sandbox host filesystem or network access (`MARIMO_SANDBOX_HONESTY_NOTICE`); Cloak relies on `TrustState`, `NotebookNetworkPolicy::Off`, and forbidden env-var stripping (§9.4) [C86:17-251].
  - **Provider & Work plaintext boundaries:** Local prompt rewriting (`Qwen 3.5 9B`) paraphrases style only and preserves code, paths, identifiers, and numbers verbatim (§6.1); OpenGradient's OHTTP/TEE proxies still forward plaintext to commercial upstreams (Anthropic, OpenAI, Google, xAI); Phala's TDX quote proves the gateway and declared public repo commit, not model weights; Venice TEE quotes are provider-reported, not client-verified; Pearl defaults to `StorePromptsPosture::UnknownUserDeclared`; Malibu `all_verified` covers weight hashes only (non-TEE, serving hosts see plaintext, pre-beta credits only); Antseed sellers see plaintext prompts and are never private; Pirate Face lacks Ed25519 witness attestations unless cross-verified against OpenFace's local snapshot (§4.1, §4.3, §9.3, §9.4) [D1:115; C25:1-43; C24:1-90; D7:336-453; C40:1-78; B4:70-115; B7:42-76; B9:240-286].
