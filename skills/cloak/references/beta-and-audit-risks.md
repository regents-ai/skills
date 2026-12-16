# Beta, Audit, Custody, and Platform Risk Guide

Open this file whenever the user handles real funds, wallets, Native Wallet-Signer clear-signing/Safe/local DeFi/USB HID, bridges, zkAPI deposits, Private Funds (PPv2, `ens_tor`, RAILGUN, Zcash, Aztec `zk.money`, PQAI Ethereum, SEAL Sepolia, Tacit/STARFISH V2, Zama Sepolia), or asks about Regents Cloak's audit posture, beta limitations, or platform security gaps. All `§` references point to `references/full-skill.md`; all `[X##]` markers resolve in `references/bibliography.md`.

## 1. Beta & Audit Status
**For:** all agents, Work/wallet operators

**Understand**
- Regents Cloak is **beta software** and has **not yet undergone an independent third-party security audit** [C1:22; D3:11,30; D4:12,194-195].
- Formal verification (`formal/`) runs during development and CI, not at runtime and not as a substitute for an external audit: live **`0.11.5 (1517)` Mac Stable & Synced Beta (`origin/main == origin/beta @ fb5a6bef4`, built from `f9a5d9605`)** carries **50 Everystate TLA+ models (233 configs)**, 6 OpenShell Z3 containment checks, and 13 Lean 4 `CloakPPv2` theorems (0 `sorryAx`) [C1:22; B2:1-143; B20; B26; B29; B33; B41; B43; B47; B52; B55; B58]. The bundled runtime catalog (`reference/formal-catalog.json`) and `reference/capability-manifest.v1.json` carry explicit build-time-only scope disclaimers [C35:484-501; B47].
- **`implemented` vs. `enforced` honesty (`reference/capability-manifest.v1.json` on `0.11.5-1517`):** Consolidation Roadmap WP1–WP5 & Cycle 5.1 track **11 capabilities** and strictly separate CI-verified enforcement (`statusTier: "enforced"`: `memory_benchmark_live_gate`) from contracts that are built, wired, and unit-tested pending signed release-artifact or desktop-caller behavioral graduation (`statusTier: "implemented"`: `strict_offline_pauses_updates`, `authoritative_policy_hash`, `exact_effect_approval_binding_v3` [`ApprovalBindingV3`], `universal_memory_governor`, `property_matched_route_failover`, `bounded_observation_receipts_v2` [`ObservationBounds`], `tuf_signed_attestation_pin_updates`, `local_server_discovery_read_only`, `model_artifact_clone_reuse`, and `paranoid_local_first_consultation`) [B29; B44; B47; B58]. Never claim an `"implemented"`-tier safeguard is already `"enforced"` beyond what `capability-manifest.v1.json` records.
- Live funded Sepolia and Base Privacy Pools v2 transactions, physical USB Ledger/Trezor hardware wallet verification (Track 2 HID framing in `hardware.rs` is protocol/mock-tested only), RAILGUN mainnet audit, Zcash Phase 4 external cryptographic audit, Aztec mainnet audit, PQAI Ethereum audit, SEAL mainnet audit, and Zama mainnet audit remain pending across all platforms [C1:22; C82:145; C84:23-29; D3:30; D4:121-123,194; B35; B36; B41; B43; B50].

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
- Portable `.cloakvault` v1 backups cover **only** the **9** operating self-custodial EVM wallet kinds (`venice`, `tempo`, `arc`, `surplus`, `opengradient`, `taskmarket`, `poidh`, `arkhai`, `imd`) [C32:22-280; B49]. They do **not** back up:
  - the guest-only LUKS2 **zkAPI** Ethereum wallet (`pay/disk.img`), which has no standalone seed export and must be withdrawn and transferred out before wiping a Mac [D3:25];
  - 12-word EVM shielded seeds (Privacy Pools v2 / RAILGUN) [C32:22-280];
  - 24-word ZIP-32 **Zcash** seeds (which use separate `.cloakzcash` v1 backups, Testnet Beta only with `CLOAK_ZCASH_MAINNET_AUDITED` compile-time locked) [D5:1-122; C43:10];
  - **Aztec Private (`zk.money`)** Keychain DB keys (`sh.regents.cloak.aztec-wallet.<network>`, sandbox/testnet preview UI shipped in `0.11.5` Private while heavy prover binaries `cloak-aztec-helper`/`barretenberg`/`aztec-pxe`/`bb`/`bn254_g1.dat` stay strictly excluded from the slim production DMG via `verify_prod_exclusion.py` and download on demand via `anon_funds_aztec`, with `CLOAK_AZTEC_MAINNET_AUDITED` compile-time locked OFF) [C84:23-29,190-222; B14; B30; B50; B52; B55];
  - open Boundless Tempo MPP payment channels (which must be closed before switching machines) [D3:13-28].
- **Compile-time mainnet locks (no runtime env-var override) & promoted `0.11.5` Testnet/Devnet Previews:**
  - **RAILGUN (`wallet/engine/src/real_rails.rs`):** restricted to testchain `31337` and Sepolia `11155111` unless compiled with `--features railgun-mainnet-audited` (runtime `CLOAK_SHIELDED_MAINNET_EXECUTE` override removed) [C82:145].
  - **Zcash:** locked to Testnet Beta unless compiled with `CLOAK_ZCASH_MAINNET_AUDITED`; hardened Zcash Tor tunnel teardown stops active tunnels when switching to offline or local-only modes [C43:10; B52].
  - **Aztec Private (`zk.money`, `0.11.5-1517`):** sandbox/testnet preview UI ships in public Stable & Beta Private with on-demand `anon_funds_aztec` runtime pack pipeline and macOS local-only `cloak_aztec_status` Action Graph MCP tool; heavy prover binaries remain excluded from slim `Cloak.app`, and mainnet stays compile-locked OFF via `CLOAK_AZTEC_MAINNET_AUDITED` [C84:23-29; B14; B30; B43; B50; B53; B55].
  - **PQAI Ethereum (`0.11.5-1517`):** promoted to public Stable & Beta Private preview with live `hegota-devnet-0` manifest and offline `EIP-8182` verifier; devnet/prototype only (no mainnet custody or real wallet note execution) [B43; B50; B52; B55].
  - **Tacit / STARFISH V2 (`0.11.5-1517`):** promoted to public Stable & Beta Private preview with zero-key, Tor-only, read-only 4-chain ERC-8810 safety invariants, 3 local-only MCP tools (`cloak_tacit_review`, `cloak_tacit_registry`, `cloak_starfish_verify_archive`), and explicit notice that its offline STARFISH verifier does **not** verify SP1 or Ziren ZK proofs [B10:105-232; B31; B48; B50; B52; B55].
  - **SEAL Phase 3 (`0.11.5-1517`):** promoted to public Stable & Beta Private **Sepolia-only** preview (`CLOAK_SEAL_MAINNET_AUDITED` strictly compile-locked OFF and forbidden in prod bundles by `verify_prod_exclusion.py`), requires a locally SHA-256-verified `seal` binary (never bundled in `Cloak.app`), exposes 3 local-only MCP tools in Rust `cloak-door` (`cloak_seal_registry`, `cloak_seal_validate_address`, `cloak_seal_draft_review`), and **24 recovery words alone do NOT recover off-chain RFQ legs, peer payment memos, or pending outgoing payments** — users must export and verify an encrypted `0600` AES-256-GCM SEAL backup after activity [C95; B35; B48; B50; B52; B55].
  - **Zama v1 (`0.11.5-1517`):** promoted to public Stable & Beta Private **Sepolia-only** preview (`CLOAK_ZAMA_MAINNET_AUDITED` strictly compile-locked OFF and forbidden by `verify_prod_exclusion.py`), with 4 `cloak_zama_*` MCP tools (`propose_payment` requires human approval) and optional `anon_funds_zama` runtime pack [B43; B48; B50; B52; B55].
- **Native Wallet-Signer Phase 2, local DeFi, hardware custody & PPv2 honesty (`0.11.5-1517`):**
  - Native desktop Clear-Signing (`clear_sign.rs`, `safe_vault.rs`, `defi_modules.rs`, macOS `WalletClearSignSheet`/`WalletAllowanceView`, Win/Linux `ClearSignReviewModal.tsx`/`WalletSignerToolsPanel.tsx`) decodes EF ERC-7730 intents with post-review mutation locks (`ClearSignReviewBinding` + high-risk ack), scans ERC-20 allowances over Tor, and supports live EIP-1559 allowance revoke broadcast, live Gnosis Safe v1.4.1 `execTransaction` (`MultiSendCallOnly` / Zodiac Roles / 7-day social recovery), dual-RPC receipt verification with `Url::parse` SSRF hardening, and 4 native local DeFi modules (Morpho Earn & Borrow, Stake ETH Lido/Rocket Pool, CoW Standing Orders, ENS Manager) with **zero `mkcert`, zero `/etc/hosts` edits, zero webview**. Live broadcast defaults to **local testchain + Sepolia**; mainnet (`1`/`42161`/`137`/`8453`) stays disabled unless the user explicitly enables `allow_mainnet` opt-in and confirms Clear-Signing [B36; B37; B40; B41; B42].
  - USB hardware custody (`hardware_policy.rs`, `HW_CUSTODY_MODEL = "hardware_derived_software"`) derives software `0zk` keys via EIP-191 rather than proving Groth16 circuits on-device; Ledger Nano S (EOL) and wireless transports (Bluetooth/NFC) are blocked unconditionally [C83:1-247; D4:121-123; B36]. Track 2 USB HID EIP-1559/EIP-712 framing (Ledger `0x04`/`0x0C`, Trezor `452`/`464`) is verified with protocol unit tests and mock HID vectors only and **has NOT yet been independently verified on real physical Ledger or Trezor devices** [B36; B41].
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
  - **Binary signing:** macOS releases are Apple Developer ID signed and notarized with Sparkle EdDSA (and optional ML-DSA-65 co-signing); Windows `windows-0.11.5` NSIS `.exe` and WiX `.msi` installers ship with Minisign Ed25519 `.sig` updater signatures (`windows/beta-update.json`) and `SHA256SUMS.txt` (Authenticode `.exe` code signing currently pending); **Linux packages are not cryptographically signed** and must be checked against published `SHA256SUMS.txt` [C3:14,407; C42:16-18,341-344; C44:308; B52; B55].
  - **Linux headless secret storage:** Linux refuses silent plaintext `.cloak-secret-key` fallback in production unless `CLOAK_ALLOW_PLAINTEXT_KEYFILE=1` is explicitly set; Zcash strictly forbids `LocalKeyFile` and requires Freedesktop Secret Service or a passphrase of at least 12 characters [C41:324-333; C45:37-39,75-79].
  - **Linux AppImage Polkit:** Secrets Broker and biometric-gated actions block execution on AppImage when `/usr/share/polkit-1/actions/sh.regents.cloak.policy` is absent; prefer `.deb`/`.rpm` [C46:115-158].
  - **Cloud Receipt Bundles (`cloak trust verify`):** `bundleSHA256` is an **unkeyed** SHA-256 digest (`is_cryptographically_signed() == false`), detecting accidental corruption rather than deliberate forgery, and does not offline-verify recorded NEAR signatures [C35:304-314].
  - **Cloak Mesh (`cloak mesh`):** `CloakMeshClient::transport_spki_pin_verified()` currently returns `false` because `reqwest` does not yet enforce a custom TLS SPKI pin during handshake (the pin is sent as an `X-Cloak-Mesh-Pin` header), and without `hmac_secret_hex` requests emit `X-Cloak-Mesh-Auth-Scheme: unauthenticated-marker-no-hmac` [C36:252-263].
  - **Loopback external servers:** Cloak tags discovered external loopback servers (Ollama, LM Studio, `mlx-serve`, etc.) as `externalLoopbackUnverified` because Cloak cannot verify whether plugins or proxies inside those servers forward prompts off-device [C29:209-264,388-397].
  - **marimo notebook sandboxing honesty:** `marimo --sandbox` / `uv` isolates Python packages **only** — it does **not** sandbox host filesystem or network access (`MARIMO_SANDBOX_HONESTY_NOTICE`); Cloak relies on `TrustState`, `NotebookNetworkPolicy::Off`, and forbidden env-var stripping (§9.4) [C86:17-251].
  - **Provider & Work plaintext boundaries:** Local prompt rewriting (`Qwen 3.5 9B`) paraphrases style only and preserves code, paths, identifiers, and numbers verbatim (§6.1); OpenGradient's OHTTP/TEE proxies still forward plaintext to commercial upstreams (Anthropic, OpenAI, Google, xAI); Phala's TDX quote proves the gateway and declared public repo commit, not model weights; Venice TEE quotes are provider-reported, not client-verified; Pearl defaults to `StorePromptsPosture::UnknownUserDeclared`; Malibu `all_verified` covers weight hashes only (non-TEE, serving hosts see plaintext, pre-beta credits only); Antseed sellers see plaintext prompts and are never private; Pirate Face lacks Ed25519 witness attestations unless cross-verified against OpenFace's local snapshot (§4.1, §4.3, §9.3, §9.4) [D1:115; C25:1-43; C24:1-90; D7:336-453; C40:1-78; B4:70-115; B7:42-76; B9:240-286].
