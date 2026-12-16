# Regents Cloak Skill: full body

## Contents

[CONTENTS.md](CONTENTS.md) lists every section, subsection, role heading, and decision-graph node, with links and exact line ranges.

Every citation marker (a group letter and number, such as `[C12:80-115]`) resolves to an entry in [bibliography.md](bibliography.md), next to this file.

## 1. Using this skill

### 1.1 What the skill is for, target builds, and label guide
**For:** all agents

**Understand**
- This skill teaches an AI agent how to configure, route through, automate, review, and troubleshoot **Regents Cloak** (`regents-ai/cloak`, MIT license) [C1:10; W1]. It does not cover developing or building the Cloak desktop application itself.
- Every factual claim in this body is checked against `regents-ai/cloak` live synchronized **`0.11.5 (1517)` Mac Stable & Beta (`origin/main == origin/beta @ fb5a6bef4`**, macOS/Linux tag commit `f9a5d9605`, Windows tag commit `4dff71014`, synced beta appcast `1cd5bb062`, GitHub Releases Latest `0.11.5-1517`, Apple notarized CDHash `c2034dd91c25d7eef3f272748688031c4e5716b9`, Homebrew Cask `0.11.5,1517` [`regents-ai/homebrew-tap @ 7646d33`], macOS `26.0+` Apple Silicon: **20 routes** [1 local + 19 cloud across 18 provider groups in `provider-catalog.v1.json`], **129 live Rust MCP tools** + macOS local-only `cloak_aztec_status` across **17 reviewed domains** in `mcp-authz-matrix.v1.json`, **14 macOS Swift / 36 Rust CLI subcommands** [incl. cross-OS `cloak mcp-bridge`], **8 macOS `RuntimePackID` definitions** + bundled `cloak-agent` helper, **50/233 Everystate TLA+ models + 6 OpenShell Z3 checks**, **9 operating EVM wallets** in `.cloakvault v1`, **Cloak Agent v1** [native `llama-worker` structured tool calling across all 10/10 built-in `.llama` models, `ApprovalBindingV3`, live `PolicyEpochStore::observe`, Seatbelt/Landlock/Windows `spawn_in_appcontainer` confinement], **Taskmarket 10x Workbench** [Action-Graph readiness, virtualized scrolling, P0–P2 state-machine fixes], hardened Privacy Shield / `mcp-proxy` / `mcp-bridge` / 14 coding-agent wirers, 6-sector Apps Radial Command Wheel [`Ask`, `Local`, `Cloud`, `Private`, `Work`, `Regents`], Wave C native virtualized POIDH/Pearl/Yukon UX, 1-Click Paranoid Mode Phase 2, NVIDIA Nemotron-3.5-Decision-8B-NVFP4 & 4-category Local Models tabs, OpenFace 10x Hub, Local PQC Audit under `Local → Secrets & SSH`, IMD Phase 2C+2D, Native Wallet-Signer Phase 2, and promoted Stable/Beta Private previews [PQAI Ethereum `hegota-devnet-0` + EIP-8182, SEAL Phase 3 Sepolia, Tacit/STARFISH V2, Zama v1 Sepolia, Aztec `zk.money` UI with heavy prover binaries strictly excluded from the slim DMG], `[B1]`–`[B58]`), atop baseline `c699dcd9`, alongside live published fast-follow prereleases **Windows 11 `windows-0.11.5`** and **Linux `linux-0.11.5`** [C1:17-22; C3:3-15; W2; B1; B2; B15; B16; B18; B19; B20; B29; B32; B33; B34; B35; B36; B37; B38; B39; B40; B41; B42; B43; B44; B45; B46; B47; B48; B49; B50; B51; B52; B53; B54; B55; B56; B57; B58].
- **Human-First Simplicity UX rule (`cloak-human-first-simplicity.md`):** Cloak separates the **human surface** (plain calm language, one obvious primary CTA with privacy-first defaults, clickable actions/installers, trusted built-in Regents Labs templates, scarce badges, and app-wide `.textSelection(.enabled)` across macOS and Tauri) from the **agent and audit contract** (technical flags, JSON schemas, MCP tool specs, CLI subcommands, and protocol details held in this skill, MCP schemas, tooltips, and Settings/Inspector) [B34; B38; B39]. Open `references/product-stories.md` for the compact 18-route Human + Agent Product Stories & Route Guide and 4-state honesty matrix.
- **Platform stability posture:** The **macOS** build (native SwiftUI/AppKit on Apple Silicon, macOS `26.0+`) is the primary and **most stable** build of Regents Cloak, with synchronized Stable & Beta Sparkle channels (`0.11.5-1517`), Apple Developer ID notarization, and all 8 on-demand `RuntimePackID` definitions (`vmlx`, `linux_vm`, `anon_funds_ppv2`, `anon_funds_zcash`, `anon_funds_aztec`, `anon_funds_zama`, `orbio_incognito`, and macOS 26.2+ Seatbelt `mlx_serve`) [C1:17-21; C3:3-14; C76:294-383; C91; B19; B43; B50; B52; B55]. **Windows 11** (live **`windows-0.11.5`**) and **Linux** (live **`linux-0.11.5`**) run on the shared Rust + Tauri v2 shell as fast-follow GitHub prereleases (`--prerelease --latest=false`); they can still lag macOS releases and do not support several macOS capabilities (see §3.2) [C1:19-21; C3:5,14; C6:18-195; C79; B43; B52; B55].
- Cloak is beta software without an independent third-party security audit; open `references/beta-and-audit-risks.md` whenever real funds, wallets, bridges, Private Funds, or security-audit questions are in scope [C1:22; D3:11].
- Topic subsections group points under fixed labels, in this order (each used only when needed):
  - **Understand**: verified facts, with no instructions.
  - **State of play**: how a subsystem reached today's design, known gaps, and expected changes.
  - **Rules**: firm lines whose violation breaks privacy, leaks secrets, loses funds, or fails at runtime. Starts with "Always…", "Never…", or "Don't…" with a `Why:` sub-bullet.
  - **Practices**: defaults to follow unless you have a stated reason.
  - **Opinions**: considered judgements ("Prefer…", "Avoid…") where reasonable operators may differ.
  - **Watch out**: catches, OS divergences, and one-line `Tempting:` anti-patterns.
  - **Ask**: questions only the user can answer, naming what each answer chooses.
  - **How to decide**: real design choices and what settles them.
  - **Options**: viable designs with trade-offs, `Fits when:`, and a **Default** (or "No default").
  - **Leaks**: what each option reveals, to whom, and when.
  - **Example**: worked command, payload, or flow.
  - **Platform gaps**: exact macOS vs. Windows 11 vs. Linux differences.
  - **Build**: exact commands, endpoints, headers, config paths, and schemas.
  - **Test**: zero-spend checks and live verification steps.
  - **See**: related sections and citations.

**Rules**
- Always read across the labels of a relevant subsection, not only the single line matched by grep.
  - Why: a `Rules`, `Watch out`, or `Platform gaps` line a few lines away frequently invalidates a naive reading of `Understand` or `Build`.
- Never treat older web docs or training data as authoritative when they conflict with pinned `origin/main` source (§11.2) [D1; D2].
  - Why: Cloak ships rapidly; web guides can lag new endpoints (`/v1/responses`), renamed UI labels, and CLI subcommands.

### 1.2 Entry paths by agent role
**For:** all agents

#### Coding agents
Interactive coding tools (`Claude Code`, `Codex`, `OpenCode`, `Goose`, `Antigravity`, `Grok Build`/Cursor, `Hermes`, `Pi`, `Prime Agent`, `fx`, `Aider`, `Cline`, `Continue`, `Zed`) routing model traffic and optional local context through `127.0.0.1:8742` [C16:12-88].
- Read first: §3.2 (OS parity), §3.3 (Security Profiles), §4.2 (walk rail decision graph), §5.1 (gateway endpoints and 10,000-character user-message cap), §5.2 (wiring your specific tool), §6.1 (Private Data Mask and `tool_calls` non-rehydration), §11.1 (hallucinations).
- Keep at hand: §5.3 (error recovery), §6.3 (`cloak scrub`), §7.2 (Spend Guardrails).
- Mistakes that matter most: sending more than 10,000 characters in one user message (`413 input_too_long`), expecting masked aliases to restore inside `tool_calls` arguments, setting `ANTHROPIC_API_KEY` when Claude Code has an active `claude.ai` OAuth login, or assuming `GET /healthz` exists on macOS [C10:102-103; C19:302-318; C12:885-889; D2:76-82].

#### Autonomous and headless agents
CI jobs, shell scripts, Linux `systemd --user` daemons, macOS Shortcuts/AppleScript automations, and remote SSH/Tailscale workers [C37:1368-1454; C47:1-142; C57; C58].
- Read first: §3.2 (OS parity), §8.1 (macOS Swift vs. Rust CLI), §8.2 (control sockets, `cloak service`, macOS automation), §4.2 (rail graph), §6.2 (boundary graph), §7.2 (Spend Guardrails).
- Keep at hand: §6.3 (`cloak scrub --check`/`--staged`), §6.5 (Remote MCP leases), §7.3 (Cloud Receipt Bundles and release verification).
- Mistakes that matter most: invoking `cloak start` on Linux (fails with `UnsupportedHardware` because Sealed VM launch is unimplemented on Linux), calling Rust-only CLI subcommands on macOS's Swift `cloak` binary, or assuming headless Linux has Freedesktop Secret Service unlocked [C61:140-141; C38:13-17; C41:324-333].

#### Tool and MCP integrators
Agents wrapping third-party stdio MCP servers, calling Cloak's Local Context REST/MCP endpoints, unified `app_platform` domains, Personal Agent Home handoffs, or brokering 1Password and SSH keys [C39; C47; C48; C49; C52; B1; B2].
- Read first: §6.2 (walk boundary graph), §6.4 (`cloak mcp-proxy`), §6.5 (Local Context API, `app_platform`, `cloak mcp-bridge`, `PermissionCenter`, Remote MCP), §6.6 (Personal Agent Home Stages 1–2 & `cloak_pack_*`), §7.1 (Secrets & SSH Broker), §3.2 (macOS vs. Rust schema and Polkit gaps).
- Mistakes that matter most: expecting `notifications/initialized` to return 202 on Rust `cloak-door` (it returns `-32601`), mixing macOS `max_hits`/`folder_name` with Rust `limit`/`folderPath` args, attempting `cloak_pack_rehearse_handoff`, `cloak_yukon_*`, `cloak_darkbloom_*`, `cloak_seal_*`, `cloak_tacit_*`, or `cloak_malibu_*` over Remote MCP (`403 remote_mcp_tool_forbidden`), assuming Remote MCP works in `AnonCloud`, fabricating `cloak_bench_*` MCP tools (0 exist), or expecting Secrets Broker Polkit prompts to work inside a Linux AppImage without `/usr/share/polkit-1/actions/sh.regents.cloak.policy` [C47; C48:262-263; C49:231-356; C46:130; B2; B9; B15; B24; B48].

#### Multi-agent and Work operators
Agents using the Sealed Linux VM Agent Box (`Pi`), SIWA identities (`cloak siwa`), Taskmarket, Regents Work, Bio/Molecule/marimo (`BioEmu2-MLX`), Yukon Research Workbench, Arkhai SCM, Pearl, IMD, Malibu, Cloak Mesh, Darkbloom Earn, Antseed, or wallet recovery/bridging [C54; C65; C67; C69; C70; C71; C40; C85; C87; B6; B7; B8; B9; B11; B12].
- Read first: §3.2 (OS parity), §6.6 (Personal Agent Home & Unified Proposals), §9.1 (Sealed VM), §9.2 (`cloak siwa`), §9.3 (Work ecosystem), §9.4 (Bio/marimo, Yukon, Arkhai, Pearl, IMD, Malibu), §10.1 (wallet boundaries), `references/beta-and-audit-risks.md`.
- Mistakes that matter most: trying to sign arbitrary bytes with SIWA (only 6 typed actions exist), assuming Rust CLI `cloak siwa` routes through Tor (CLI currently runs direct HTTPS unlike desktop UI), attempting autonomous Taskmarket/Arkhai/Molecule/Malibu/IMD claims or submissions, fabricating `cloak_bench_*` MCP tools or `cloak yukon` CLI subcommands (0 exist), assuming `marimo --sandbox` isolates host filesystem/network, treating protocol-tested USB HID framing, testnet-default Track 2 broadcasts (without explicit `allow_mainnet` opt-in), or promoted Sepolia/Devnet previews (PQAI Ethereum, SEAL, Tacit/STARFISH, Zama, Aztec) as live audited mainnet, or overlooking zkAPI's 30-day contract expiry [C54:165-333; C37:1891-1897; C67:2712-2801; C86; B8; B11; B15; B24; B35; B36; B41; B50; D6:13].

### 1.3 The trade-off dimensions used throughout
**For:** all agents

**Understand**
Every routing and boundary decision in Cloak weighs five dimensions:
1. **Prompt and data confidentiality**: whether plaintext stays strictly on-device (`Local`), enters a client-verified hardware enclave (`NEAR AI` E2EE v4, `Orbio Incognito`), enters a verified gateway enclave (`Phala`), or reaches a provider's servers over TLS (`Venice`, `Boundless`, `zkAPI`, `Surplus`, OpenAI-compat rails) [C17; C23; C24; C26; C28].
2. **Request and payment linkability**: whether requests share an IP address (Direct vs. Tor `IsolateSOCKSAuth`), an API key or OAuth account (`NEAR`, `Phala`, `Orbio`, `OpenRouter`, etc.), a single crypto wallet (`Venice` Base, `Boundless` Tempo, `Surplus` Base, `OpenGradient` Base), or a zero-reuse one-time ZK spend ticket (`zkAPI`, macOS only) [C17; C30; D6:219].
3. **Platform stability and portability**: macOS is the most stable and feature-complete build; Windows 11 and Linux prereleases lag and omit specific subsystems (§3.2) [C1:17-21; C3:3-15].
4. **Model and protocol capability**: real Anthropic Claude models (`Boundless`, `zkAPI`) vs. open-weight models (`Local`, `NEAR`, `Venice` Private/TEE), streaming SSE vs. buffered SSE, tool calling, vision, and the universal 10,000-character user-message cap [C10:102-103; C12:1436-1516; C26:25-45].
5. **Operational footprint and latency**: unified RAM/VRAM needs for local weights and the 5.69 GB `Qwen 3.5 9B` prompt rewriter, Tor/Sealed VM startup latency, zkAPI ~35–78 second turn settlement, and USD spend caps [C4:121-220; D1:100,216-223].

**Rules**
- Privacy comes first: never pick a cloud rail over `Local ($0)` when the task fits locally and the user has not asked for cloud capability.
  - Why: `Local ($0)` keeps 100% of prompt bytes off the network at zero cost [C1:10; C28:8-32].
- Never trade away a hard Security Profile boundary (`localOnly` or `anonCloud`) for convenience or model quality.
  - Why: Cloak enforces Security Profiles strictly (`403 security_profile_blocked`), and overriding them silently undermines the user's threat model [C17:212-341].

### 1.4 The workflow order: from detecting Cloak to verified execution
**For:** all agents

**Practices**
Follow this seven-step loop whenever wiring or operating an agent with Cloak:
1. **Probe the host first**: run `python3 scripts/cloak_probe.py --json` (or check OS, `cloak --help`, and `cloak status --json`) to identify OS, CLI flavor (Swift vs. Rust), active Security Profile, and listener reachability (§3.2, §8.1).
2. **Respect platform reality**: confirm every requested capability exists on that OS before promising it (never promise `zkAPI`, MLX, AppleScript, or Linux `cloak start` where unsupported) (§3.2).
3. **Walk the inference rail graph**: use §4.2 (or `scripts/route_advisor.py`) to pick the rail and disclose its leaks to the user.
4. **Walk the tool/context boundary graph**: use §6.2 for MCP servers, Local Context API, secret scrubbing, Secrets Broker, or VM sandboxing.
5. **Apply reversible, secret-safe wiring**: never hardcode `cloak-*` keys in tracked files; rely on Cloak's `~/.cloak/agent-backups/` reversible backups or environment variables (§5.2).
6. **Verify with zero-spend checks**: hit `GET /v1/models` with `X-Cloak-Health-Check: 1`, `POST /v1/messages/count_tokens`, `cloak scrub --check`, or `cloak demo firewall` before spending tokens (§5.2, §6.3, §12.3).
7. **Run inside limits and review**: stay under the 10,000-character user-message cap, handle `tool_calls` alias non-rehydration, respect spend caps and biometric approval gates, and audit against §12.3.

---

## 2. Before you configure or route: questions to settle

### 2.1 How to assess the user's setup before touching configs
**For:** all agents

**Practices**
- Probe what you can read locally (`uname -s`, `which cloak`, `/Applications/Cloak.app/Contents/MacOS/cloak`, `scripts/cloak_probe.py --json`) before asking the user questions the machine can already answer.
  - Why: inspecting local posture prevents asking redundant questions and catches OS/CLI mismatches immediately.
- Ask only the remaining questions whose answers change the rail, wiring config, or security boundary (§2.2–§2.5). Frame choices in terms of what leaves the machine and what works on the user's OS, not internal crate names.

### 2.2 Host OS, build channel, and installed binary
**For:** all agents

**Ask**
- Which OS and Cloak channel is running (macOS synchronized Stable & Beta `0.11.5-1517`, live Windows 11 `windows-0.11.5`, or live Linux `linux-0.11.5`)?
  - Leads to: §3.2 for exact feature availability and §8.1 for whether `cloak` is the 14-command Swift binary (incl. `mcp-bridge` on `0.11.5-1517`) or Rust `cloak-cli` (36 subcommands on `0.11.5` incl. `pearl`, `bench`, `home`, and `capabilities`) [B7; B15; B20; B25; B29; B43; B52; B55; B57]. If Windows/Linux, explicitly note that macOS is the most stable build and verify every needed feature against §3.2.
- Is the desktop Cloak app running, or do you need headless gateway operation (`cloak serve` / `cloak service install` on Linux)?
  - Leads to: §8.1 and §8.2 (`cloak serve` and `cloak service` exist only in Rust `cloak-cli`, not macOS Swift `cloak`) [C37:66,96; C38:13-17].

### 2.3 Privacy posture and allowed connections
**For:** all agents

**Ask**
- Which Security Profile is active in Cloak — **Local only** (`localOnly`), **Anon only** (`anonCloud`), or **All modes** (`privateCloud`) — and is **1-Click Paranoid Mode** or **Strict Offline Session** enabled?
  - Leads to: §3.3 and §4.2 (determines which of the 20 `0.11.5` routes [1 local + 19 cloud across 18 provider groups incl. `pearl`, `malibu`, and `antseed`] can legally run, whether Paranoid Mode locks `AnonCloud` + Tor + Cover + Prompt Rewriting, and whether `effectiveSecurityProfile` collapses to `localOnly`) [C94; B7; B9; B44; B47; B51; B52; B55].
- Can code, prompts, or local notes leave the device at all, and if so, is account/wallet linkability acceptable or must payment and IP be unlinkable?
  - Leads to: §4.2 decision graph (`Local ($0)` vs. `NEAR AI` TEE vs. `zkAPI` on macOS vs. `Venice`/`Boundless`/`Surplus`/`Phala`).
- Are there project-specific secrets, internal names, or repositories that must stay redacted or local-only?
  - Leads to: §6.1 (Private Terms, `NewmeanPII`, Project Profiles) and §6.3 (`cloak scrub --install-hook`).

### 2.4 Model and capability requirements
**For:** coding agents, autonomous/headless

**Ask**
- Do you need real Anthropic Claude models (`claude-sonnet-*`, `claude-opus-*`), or do open-weight models (`Inkling 2 Mini`, `Qwen`, `DeepSeek`, `GLM`) fit the task?
  - Leads to: §4.1 and §4.2 (only `Boundless + Tempo` and macOS `zkAPI` serve real Anthropic Claude models; `Local`, `NEAR`, and `Venice` Private/TEE serve open-weight models and map Claude aliases on `/v1/messages`) [D2:109-115].
- Does your client require incremental SSE streaming, tool calling, vision, or OpenAI `/v1/responses`?
  - Leads to: §5.1 (`Orbio Incognito` rejects streaming/tools/vision with `422`; macOS buffers SSE on all routes; Rust streams incrementally on 8 routes; Codex uses `/v1/responses`) [C12:1436-1516; C16:12-88; C26:25-45].

### 2.5 Spend caps, wallets, and human approval boundaries
**For:** all agents, Work/wallet operators

**Ask**
- What per-request, daily, and monthly USD caps should govern this connected app?
  - Leads to: §7.2 (global defaults `$0.50`/call, `$5`/day, `$50`/month; per-app overrides; `PermissionCenter` inference budgets) [C22:36-40; C50:68-77].
- Will this workflow touch wallets, bridges, Taskmarket claims/submissions, or SIWA consequential writes?
  - Leads to: `references/beta-and-audit-risks.md`, §9.2, §9.3, §10.1 (agents remain read/draft/propose-only; every value-moving step requires human UI + biometric approval).

---

## 3. Mental model & platform reality (macOS vs Windows vs Linux)

### 3.1 Core architecture: Cloak Incognito, local workers, Tor, Sealed VM, and isolation invariants
**For:** all agents

**Understand**
- Regents Cloak separates local execution, secret filtering, Tor routing, and wallet custody across distinct OS processes and (on macOS and partially Windows) a NIC-less Linux microVM [C4:39-118; C60:185-237; C65:4-96].
- **Cloak Incognito** (internally `CloakDoor` on macOS Swift and `cloak-door` in Rust) listens strictly on `127.0.0.1:8742` (configurable `1024..65535`) and serves Anthropic Messages, OpenAI Chat Completions, OpenAI Responses, local Embeddings, System One Decisions, and the Local Context API/MCP to authorized local apps [C4:182-190; C7:392; C12:561-570,708-728].
- **Four non-negotiable isolation invariants** hold across Cloak:
  1. **Per-thread isolation**: every Chat request uses only the active conversation's history; models never read across threads [C4:114].
  2. **Mode locked on first turn**: a Local AI thread can never be rerouted to a cloud provider [C4:115].
  3. **Offline-only Local Access**: Settings -> Local Access (Mac snapshot, Approved Folders, PDFs/OCR, Voice Notes, Calendar/Reminders/Contacts) has **zero code path** into cloud Chat modes, the Sealed VM Agent Box, or Cloak Incognito LLM inference (even on `Local ($0)`) [C4:116; D2:97]. External agents can read approved local context **only** through explicit `PermissionCenter`-gated `/v1/context/*` or `/v1/context/mcp` endpoints (§6.5) [C48:52-76; C50:19-46].
  4. **Zero-NIC Sealed VM (macOS)**: the Linux microVM has no virtual network interface (`VZVirtioNetworkDevice`) and no host directory share; every outbound packet exits over `vsock:9050` into bundled Tor, and model calls loop back over `vsock:8742` into host Cloak Incognito [C4:77-86,217-220; C65:4-96].
- **macOS slim bundle + on-demand runtime packs** (`CloakSupervisor/Manifest.swift` `RuntimePackID` & `app/build.sh`; **8 `RuntimePackID` definitions** + bundled `Helpers/cloak-agent` helper on `0.11.5-1517`) [C76:294-383; C91; C4:59-75; B19; B50; B52; B56]:
  1. `linux_vm` (`Image` + `initrd.gz`, ~134 MB) — Sealed Linux microVM + `cloak-pay` + `Pi` agent.
  2. `vmlx` (`cloak-worker-vmlx`, ~22 MB) — Apple Silicon MLX + `MLXVLM` zero-Python worker.
  3. `anon_funds_ppv2` (~91 MB) — standalone arm64 Node.js + `@0xbow/privacy-pools-v2-sdk@1.1.0` (kept strictly outside `Cloak.app`).
  4. `anon_funds_zcash` (~6–11 MB, downloaded over Tor) — `cloak-zcash-wallet` Zcash Testnet Beta worker.
  5. `orbio_incognito` (~44 MB) — zero-network attested E2EE worker for Orbio Incognito.
  6. `anon_funds_aztec` — Aztec Private (`zk.money`) sandbox/testnet Seatbelt-confined worker (`cloak-aztec-helper`), strictly excluded from the slim production `Cloak.app` DMG via `verify_prod_exclusion.py` and downloaded on demand [C84; C91; C95; B14; B50].
  7. `mlx_serve` — Seatbelt-confined macOS 26.2+ Apple Silicon managed `ddalcu/mlx-serve >= v26.12.4` runtime (`HF_HUB_OFFLINE=1`, strict model echo, `MemoryGovernor` 4-state cancel) [B19].
  8. `anon_funds_zama` — optional Zama Sepolia runtime pack (`zama-worker` strictly excluded from the slim production `Cloak.app` DMG via `verify_prod_exclusion.py`) [B50].

**Watch out**
- Tempting: assume Cloak Incognito (`127.0.0.1:8742`) automatically injects the user's Approved Folders or `MEMORY.md` into coding-agent prompts. It does not — Local Access is Local AI Chat only; external agents must call `/v1/context/*` or `/v1/context/mcp` under an explicit `PermissionCenter` grant (§6.5) [C4:116; C48:52-76].

### 3.2 Platform stability and feature parity: macOS vs Windows vs Linux
**For:** all agents

**Understand**
- **macOS is the primary and most stable build of Regents Cloak.** It is the native SwiftUI + AppKit reference implementation on Apple Silicon (macOS `26.0+`; macOS `27+` for optional Darkbloom Earn), ships synchronized Sparkle 2 channels (**live `0.11.5-1517` Stable & Beta** with EdDSA binary deltas and Homebrew Cask `0.11.5,1517` [`7646d33`]), carries Apple Developer ID signing and notarization (`367G3Z7G3J`, CDHash `c2034dd91c25d7eef3f272748688031c4e5716b9`) plus optional FIPS 204 `ML-DSA-65` co-signing, and includes inline on-demand downloaders for runtime packs [C1:17-34; C3:3-14,405-407; C76:294-383; C91; B19; B43; B50; B52; B55; B58].
- **Windows 11 (live `windows-0.11.5`, `4dff71014`) and Linux (live `linux-0.11.5`, `f9a5d9605`) are fast-follow beta prereleases** built on the shared Rust core (`core/crates/*`) and Tauri v2 desktop shell (`windows/`), shipping alongside macOS `0.11.5-1517`. Both publish with `--prerelease --latest=false` so GitHub's `Latest` feed stays on macOS Stable [C1:19-21; C3:5,14; B43; B52; B55].
- **Release lag is real and expected:** Windows and Linux follow each macOS release only after their own Hyper-V / Linux CI qualification gates pass [C1:21; C6:18-195; B43]. Features documented for macOS may not exist yet — or may be structurally unsupported (`MACOS_ONLY` in `provider_registry.rs`) — on Windows or Linux [C79].

**State of play**
- Shared Rust core (`core/crates/{cloak-core,cloak-door,cloak-cli,cloak-ffi,cloak-model-share,cloak-win-sandbox,cloak-agent-client}`) delivers high parity for Cloak Incognito (`127.0.0.1:8742`), Cloak Agent v1 (isolated `cloak-agent` helper + Windows `spawn_in_appcontainer`), Taskmarket 10x Workbench, 6-sector Apps Radial Command Wheel, 1-Click Paranoid Mode Phase 2, 14-agent auto-wiring, hardened Private Data Mask, Spend Guardrails, Local Folder RAG, `.cloakvault` (9 operating EVM wallets), NEAR AI E2EE v4 streaming, Phala, Venice, Boundless+Tempo, Surplus, OpenGradient, Pearl, Malibu, Antseed Colony, Local PQC Audit, Secrets Broker core logic, all 17 reviewed MCP domains (129 live Rust tools + macOS local-only `cloak_aztec_status`), and Personal Agent Home Stages 1–3 [C4:57; C5:362-404; C85; C87; B2; B24; B25; B26; B43; B44; B45; B48; B49; B51; B52; B53; B56; B57; B58].
- Major remaining gaps on Windows/Linux: `zkAPI` Anon Inference is blocked on both Windows and Linux (`zkapi_supported_on_platform == false`); Linux cannot launch the Sealed VM (`cloak start` returns `UnsupportedHardware`); neither Windows nor Linux has an on-demand runtime-pack downloader for `anon_funds_ppv2`, `anon_funds_zcash`, `anon_funds_aztec`, `anon_funds_zama`, or `orbio_incognito`; Bio/Molecule/marimo, Arkhai cockpit, Pearl Workspace, IMD, Malibu Workbench, and Darkbloom UIs are `MACOS_ONLY`; Windows `.exe` installers ship Minisign `.sig` updater signatures (`windows/beta-update.json`, Authenticode signing pending) and Linux packages are unsigned; Linux updates are manual [C3:14; C42:16-18; C44:308; C60:265-266,442-448; C61:140-141; C79; B6; B7; B8; B9; B10; B11; B12; B43; B52; B55].

**Platform gaps**

| Capability | macOS (Most Stable, `0.11.5-1517`) | Windows 11 (Live `windows-0.11.5`) | Linux (Live `linux-0.11.5`) |
| :--- | :--- | :--- | :--- |
| **Shell & Releases** | Native SwiftUI/AppKit (`macOS 26.0+`); synchronized **`0.11.5-1517` Stable & Beta**; Homebrew `0.11.5,1517`; Sparkle delta auto-updates; Apple notarized (`c2034dd91c25d7eef3f272748688031c4e5716b9`); Cloak Agent v1 (Seatbelt euid confinement) + Taskmarket 10x Workbench + 6-sector Apps Radial Command Wheel (`Ask`, `Local`, `Cloud`, `Private`, `Work`, `Regents`); WGSL-to-Metal shaders with 0% GPU occlusion pause; `0.0px` `320px` responsive polish; Human-First UX & app-wide `.textSelection(.enabled)` [C1:17; C3:3,407; B33; B34; B38; B43; B52; B55; B56; B58] | Rust + Tauri v2 (WebView2); `Regents.Cloak_0.11.5_x64-setup.exe` + `.msi` prerelease + minisigned `windows/beta-update.json` + `.sig` + `SHA256SUMS.txt` (Authenticode `.exe` pending); Cloak Agent v1 (`cloak_win_sandbox::spawn_in_appcontainer`), Taskmarket 10x Workbench, 6-sector Apps Radial Command Wheel, Wave C virtualized POIDH/Pearl/Yukon UX, Human-First Simplicity sweep, Regents "All Apps" gallery, & Paranoid Mode Phase 2 parity [C3:5; C42:16-18; B39; B43; B44; B52; B55; B56; B58] | Rust + Tauri v2 (GTK3/WebKitGTK 4.1); `.deb` (x64/arm64), `.rpm` (x64/arm64), `amd64.AppImage` prerelease; **manual updates**; **packages unsigned** (verify `SHA256SUMS.txt`); Cloak Agent v1 (Landlock/bubblewrap), Taskmarket 10x Workbench, 6-sector Apps Radial Command Wheel, Wave C virtualized POIDH/Pearl/Yukon UX, Human-First sweep & Paranoid Mode Phase 2 parity; Ubuntu 24.04 AppArmor-confined `regents-cloak` accepted when bare `bwrap` is blocked; headless CI seeds unlocked `login.keyring` + `xvfb-run` wrapping `dbus-run-session` [C1:20,277; C44:308; C62; C90; B39; B43; B44; B52; B55; B56; B58] |
| **Local Inference** | 4-category Local Models tabs (`Fast Decisions`, `Everyday, Agentic`, `Smarter, Slower`, `Scientific`), opt-in 64 GB+ `DeepSeek-V4.1-Flash-1214`, `vmlx-swift` MLX, `mlx_serve` Seatbelt runtime pack (`macOS 26.2+`) + `managedMlxServe` / `LoopbackSSEStream`, `nanoattention`, Metal `llama.cpp` + `libmtmd`, `BioEmu2-MLX`, MLX LoRA (`HF_HUB_OFFLINE=1`), `oMLX`/`mlx-exl3`/`oQh` v1/v2, `MemoryGovernor` 5-tier priority, Apple Foundation, APFS `clonefile(2)` [C1:10; C4:125-142; C88; C92; B16; B18; B19; B21; B29; B43; B46] | 4-category Local Models tabs + **NVIDIA Nemotron-3.5-Decision-8B-NVFP4** (16 GB+ VRAM `vllm/sglang`) + `DeepSeek-V4.1-Flash-1214` 64 GB+; `llama-server.exe` (`b12858`) CPU + Vulkan + `mtmd.dll` vision; strict loopback discovery (SM-23) + streaming `smoke-v2` & `MemoryGovernor`; no MLX/nanoattention/`mlx_serve`/`BioEmu2-MLX`/Apple Foundation [C5:108; C1:121; C89; B18; B29; B46] | 4-category Local Models tabs + **NVIDIA Nemotron-3.5-Decision-8B-NVFP4** (16 GB+ VRAM CUDA) + `DeepSeek-V4.1-Flash-1214` 64 GB+; `llama-server` (`b12858`) Vulkan + CPU fallback (custom builds can stage CUDA/ROCm); strict loopback discovery (SM-23) + streaming `smoke-v2` & `MemoryGovernor`; no MLX/nanoattention/`mlx_serve`/`BioEmu2-MLX`/Apple Foundation [C1:121; C89; B18; B29; B46] |
| **Cloak Incognito (`127.0.0.1:8742`)** | Full Swift `CloakDoor` + `CloakFFI`; always buffered SSE (Pearl v2 & NEAR E2EE v4 streaming supported); **no `GET /healthz`** (`401` unauth / `404` auth); no `/v1/cloak/private-pay/*`; `GET /v1/cloak/paranoid/status`, `POST /v1/completions` (Pearl) & `ANY /v1/context/posture` (Agent Home) [C7:643-644,703-750; C12:718,727; B2; B7; B27; B44] | Full Rust `cloak-door`; adds `GET /healthz`, `GET /v1/cloak/paranoid/status`, `/v1/cloak/private-pay/*`, `offline_session_enforced` gate, incremental SSE, `POST /v1/completions`, & `ANY /v1/context/posture` [C12:708-728,1443-1516; B2; B7; B44] | Same Rust `cloak-door` + headless `cloak serve` and `cloak service install` (`systemd --user`) [C12:708-728; C37:66,96; B44] |
| **Coding Agent Wiring (14 tools)** | All 14 detected & 1-click wired (POSIX/Fish + native JSON/TOML) [C16:12-88] | All 14 detected & wired (PowerShell/CMD + native configs); **WSL2 tools probed separately as manual setup** [C16:241-325; C6:64] | All 14 detected (incl. Flatpak/Snap/NVM) & wired (POSIX/Fish + native configs) [C16:31-65] |
| **`cloak` CLI** | Native Swift CLI (**14 subcommands** incl. `mcp-bridge` on `0.11.5-1517`): has `crypto-status` & ML-DSA-65 `verify-release`; **lacks** `serve`, `agents`, `rag`, `vault`, `models`, `mesh`, `bridge`, `tor`, `hyperv`, `trust`/`posture`, `service`, `quickbar`, `wheel`, `profile`, `inbox`, `permissions`, `demo`, `siwa`, `pearl`, `bench`, `home`, and `capabilities` [C38:13-146; B7; B15; B25; B29; B57] | Rust `cloak.exe` (**36 subcommands** incl. `pearl`, `bench`, `home`, `capabilities`, on user `PATH` via `cli/`); Minisign `verify-release`; lacks `crypto-status` [C37:49-115; B7; B15; B25; B29; B43] | Rust `/usr/bin/cloak` (**36 subcommands**); live `cloak service` (`systemd --user`) & `quickbar`/`wheel` Wayland IPC; lacks `crypto-status` [C37:49-115,1368-1500; B7; B15; B25; B29; B43] |
| **Sealed Linux VM & `zkAPI`** | **Full:** Apple `Virtualization.framework` NIC-less arm64 VM (Pack 1), LUKS2 `payment-disk.img`, **`zkAPI` supported**, `Pi` Agent Box [C4:72,217-220; C65:4-96] | **Partial:** Hyper-V HCS `amd64` VM needs Win 10/11 ≥19041 + `VirtualMachinePlatform` + `Hyper-V Administrators`; **`payment-disk.vhdx` not provisioned -> `zkAPI` blocked** [C60:185-299] | **Unavailable:** `cloak start` returns `UnsupportedHardware`; **`zkAPI` blocked**; Tor starts independently; workers confined via `bubblewrap` + Landlock [C60:266,442-448; C61:140-141; C62:1-181] |
| **Tor Transport** | Owner-only Unix SOCKS5 socket (`IsolateSOCKSAuth`) [C4:71] | Ephemeral loopback TCP (`127.0.0.1:<port>`, `IsolateSOCKSAuth`) [C30:121-146] | Both owner-only Unix socket (`$XDG_RUNTIME_DIR/regents-cloak/tor-socks.sock`) and loopback TCP [C30:121-146,237-263] |
| **Cloud Rails & E2EE** | All **20 routes** (1 local + 19 cloud across 18 groups incl. `pearl`, `malibu`, `antseed`); NEAR E2EE v4 streaming; strict non-downgrade enclave boundary (`requiresStrictPrivacyBoundary`); Orbio Incognito via Pack 5; Chutes Standard HTTPS only (`501` if E2EE on) [C7; C27:59-68; C76:360-383; B7; B9; B43; B47; B51] | 19 routes (no `zkAPI`; incl. `pearl`, `malibu`, `antseed`); NEAR E2EE v4 streaming; Chutes `windows: false` gates E2EE (Standard HTTPS still runs); Orbio Incognito pack not auto-downloaded [C28:294-313; C60:266; B7; B9; B43; B47; B51] | 19 routes (no `zkAPI`; incl. `pearl`, `malibu`, `antseed`); NEAR E2EE v4 streaming; Chutes Standard HTTPS only (`501` if E2EE on); Orbio Incognito pack not auto-downloaded [C27:59-68; C60:266; B7; B9; B43; B47; B51] |
| **Secrets, SSH Broker & Local PQC Audit** | Touch ID/password; FFI-consolidated scripts; remote tunnels blocked in `LocalOnly`/`AnonCloud`/`Offline`; 1Password Group Container agent; offline-first **Local PQC Audit** under `Local → Secrets & SSH` [C52; C53:111,643-655; B45] | Windows Hello; Win32 `AF_UNIX` local sockets + `\\.\pipe\openssh-ssh-agent` upstream; `.cmd` wrappers; remote tunnels blocked in `LocalOnly`/`AnonCloud`/`Offline`; offline-first **Local PQC Audit** [C46:100-113; C52:91,556-577; B17; B45] | Polkit `pkcheck` + `SO_PEERCRED` UID check; Unix sockets; Strict Offline parity; offline-first **Local PQC Audit**; **AppImage blocks auth if `/usr/share/polkit-1/actions/sh.regents.cloak.policy` is missing** [C46:114-158; C52:532-555; B17; B45] |
| **Secret Storage** | Data Protection Keychain (no iCloud sync) [C41:276,318] | Windows DPAPI (`CryptProtectData`, current user) [C41:238-253] | Freedesktop Secret Service (`oo7`/`secret-tool`) or explicit passphrase; **refuses silent plaintext keyfile** unless `CLOAK_ALLOW_PLAINTEXT_KEYFILE=1` [C41:273-333] |
| **OpenFace 10x Hub & Pirate Face** | Multi-mirror HTTPS + Tor v3 `.onion` + offline ETag snapshot + HF cache export, D10 CoW cross-seed, official orgs/typosquat guard + Pirate Face Spotlight + **6 `cloak_swarm_*` MCP tools** + opt-in P2P (Seatbelt `sandbox-exec`) [C1:273; C63:57-75; B4; B5; B23; B43; B48] | Multi-mirror HTTPS + Tor `.onion` + `LocalModelsView` parity + **6 `cloak_swarm_*` MCP tools**; P2P confined via **`cloak-win-sandbox` AppContainer** (`windows-appcontainer`, handle-pinned ACLs + WFP UDP drop) when supported [C1:273; C63:119-135; B4; B5; B22; B23; B48] | Multi-mirror HTTPS + Tor `.onion` + `LocalModelsView` parity + Pirate Face + **6 `cloak_swarm_*` MCP tools**; opt-in P2P **only on Linux ≥6.7 / Landlock ABI v4+** + seccomp-BPF (otherwise blocked) [C1:273; C63:79-96; B4; B5; B23; B48] |
| **OS Automation & UX** | AppleScript (`RegentsCloak.sdef`), 14 App Intents, 3 System Services, WidgetKit, `cloak://` URLs, `SpeechAnalyzer` Voice Notes [C57; C58; C59] | No AppleScript/Shortcuts/URL scheme; built-in Windows TTS WAV + WinRT OCR/Speech; `--background` login item [C5:433,484; C64:39-75] | No AppleScript/Shortcuts/URL scheme; **`cloak service` (`systemd --user`)**; Wayland blocks global hotkeys (bind `cloak quickbar`/`cloak wheel`); NVIDIA+Wayland auto-sets `WEBKIT_DISABLE_DMABUF_RENDERER=1` [C37:1368-1500; C78:3654-3677] |
| **Attachments & Media** | Text, PDF+Vision OCR, images, audio/video (`SpeechAnalyzer`), HEIC/TIFF/AIFF/CAF/`.rtfd`/`.doc` [C4:145] | Text, PDF+WinRT OCR, images, audio/video (Windows Speech); **rejects HEIC/TIFF/AIFF/CAF/`.rtfd`/`.doc`** [C64:16-130] | Text, PDF text layer, image pixels (for local vision); **no OCR (scanned PDFs/images fail) and no audio/video transcription**; rejects Apple formats [C64:19-161] |
| **Work, Science & Power Tools** | Taskmarket, Bio/Molecule v2 (`BioEmu2-MLX`), marimo Notebooks, Yukon Phase 2–3 + 6 MCP tools, Agent Home Stage 3 (`AgentHomeView`), Arkhai SCM 3B/4A/4B cockpit, Pearl v2 Workspace, IMD 2C+2D (virtualized scrolling & paid checkout), Malibu Workbench, POIDH M2+ (8 MCP tools), Local Benchmarks V1, **Darkbloom 10x Native Console** (macOS 27+, 6 MCP tools), **Antseed Colony native worker** (4 MCP tools), Routines, LoRA Train [C1:189-266; C70; C71; C79; B6; B7; B8; B9; B11; B12; B13; B15; B24; B25; B26; B27; B28; B43; B48; B51] | Taskmarket, Yukon Work tab, Arkhai quote/funding planner, Antseed Colony parity, plus all 16 Rust MCP domains & 36 CLI subcommands (`cloak home`, `cloak capabilities`, `cloak bench`); **no Darkbloom, Bio/Notebook/Pearl/IMD/Malibu/Benchmarks macOS UIs, Routines, or LoRA Train** [C1:189-266; C79; B8; B15; B24; B25; B26; B29; B43; B48; B51] | Same as Windows (Taskmarket, Yukon Work tab, Arkhai quote/funding planner, Antseed Colony parity, plus all Rust CLI & MCP backends; `MACOS_ONLY` cockpits/workbenches omitted) [C1:189-266; C79; B15; B24; B43; B51] |
| **Private Funds & Wallet-Signer** | Inline packs for PPv2, Zcash Testnet, Aztec `zk.money` preview (`anon_funds_aztec`), and Zama Sepolia (`anon_funds_zama`); promoted public previews for **PQAI Ethereum (`hegota-devnet-0` + EIP-8182)**, **SEAL Phase 3 (Sepolia)**, **Tacit / STARFISH V2**, **Zama v1 (Sepolia)**, and **Aztec (`zk.money` UI)** — all with compile-time mainnet locks intact and heavy prover binaries strictly excluded from slim `Cloak.app` (`verify_prod_exclusion.py`); Base/L2 `ens_tor`; Native Wallet-Signer Phase 2 (ERC-7730, live revoke, Safe v1.4.1 `execTransaction`, 4 local DeFi modules, USB-only HID); compile-locked RAILGUN & Nano S EOL block [C76:318-359; C80; C81; C82; C83; C84; C91; C95; B10; B14; B30; B31; B35; B36; B37; B40; B41; B42; B43; B50] | `cloak-wallet.exe` bundled; **no pack auto-downloader**; PPv2 (`cloak-win-sandbox` AppContainer), `ens_tor`, RAILGUN lock, Native Wallet-Signer Phase 2 Rust engine + Tauri UI parity (`WalletSignerToolsPanel.tsx` / `ClearSignReviewModal.tsx`), & Nano S EOL block; Windows HID wired; **no Aztec helper runtime pack** [C1:134; C80; C81; C82; C83; B22; B36; B37; B40; B41; B42; B43] | `cloak-wallet` bundled; **no pack auto-downloader**; **USB hardware wallet enum returns empty**; Zcash forbids `LocalKeyFile`; Native Wallet-Signer Phase 2 Rust engine + Tauri UI parity; **no Aztec helper runtime pack** [C45:37-39; C80; C82; C83; B36; B37; B40; B41; B42; B43] |

**Rules**
- Always tell the user upfront when a workflow relies on a macOS-only feature or hits a Windows/Linux beta gap, rather than failing mid-setup.
  - Why: macOS is the most stable build while Windows and Linux lag behind or omit features such as `zkAPI`, Linux Sealed VM launch, MLX, and on-demand packs [C1:17-21; C60:266; C61:140-141].
- Never call Rust-only `cloak-cli` subcommands (`serve`, `agents`, `models`, `rag`, `vault`, `siwa`, `posture`, `trust`, `service`) blindly on macOS without verifying `cloak --help` first, and never call `cloak crypto-status` on Windows or Linux (§8.1) [C37:49-115; C38:13-146; B57].
  - Why: macOS ships a separate 14-command Swift binary inside `Cloak.app` (including `mcp-bridge` in `0.11.5-1517`), whereas Windows and Linux ship the 36-command Rust `cloak-cli`.
- Never run `cloak start` on Linux expecting Tor or the gateway to come up.
  - Why: on Linux, `cloak start` tries to start the Sealed VM and returns `UnsupportedHardware`; start Tor independently in Private Cloud or run `cloak serve` / `cloak service install` for headless gateway access [C61:140-141; C37:1368-1454].

**Test**
- Run `python3 scripts/cloak_probe.py --json` to detect the host OS, CLI binary flavor, control socket/pipe, gateway listener, and exact OS capability flags with zero side effects.

### 3.3 Security Profiles (`localOnly`, `anonCloud`, `privateCloud`) and Firewall presets (`Standard`, `Strict`, `Paranoid`, `Custom`)
**For:** all agents

**Understand**
- **Security Profile** is Cloak's master connection gate, enforced live on every request (and re-checked immediately before upstream egress) across UI, Cloak Incognito, Supervisor, CLI, AppleScript, and Widgets with **zero restart required** [C4:103-111; C7:597; C12:1423; C17:212-341]:
  - **`localOnly`** (macOS UI: **Local only**; Rust UI: **Local Mac/PC/device only**): allows `local` only (1 of 20 routes) plus explicit HTTPS model/offline-data downloads unless **Strict Offline Session** is on. Hard-blocks all cloud routes (`403 security_profile_blocked`), wallets, Remote MCP leases, remote Secrets Broker tunnels, Notebook network access, OpenFace P2P, and network serving [C17:212-300,395-431; C47:64-68; C53; C86].
  - **`anonCloud`** (macOS UI: **Anon only**; Rust UI: **zkAPI only**): allows `local` and `zkapi` only (2 routes; effectively `local`-only on Windows/Linux where `zkapi` is unsupported). Locks Tor, Cover Traffic, and local prompt rewriting **ON** (`enforcesTorAndCover = true`, `enforcesPromptRewriting = true`). Hard-blocks all account- or single-wallet-linked cloud rails, clearnet provisioning, **Remote MCP leases**, **remote Secrets Broker SSH tunnels/install/`ssh-keyscan`**, Notebook network modes, P2P, Boundless attribution, and network serving [C17:301-309; C30:478-482; C47; C53; C60:266; C86].
  - **`privateCloud`** (macOS UI: **All modes**; Rust UI: **Cloud allowed**, default): permits all **20 routes** (1 local + 19 cloud across 18 groups incl. `pearl`, `malibu`, and `antseed`), wallets/bridges, Remote MCP, SIWA pairing, OpenFace P2P, and Darkbloom/Antseed serving [C17:310-323; B7; B9; B47; B51].
  - **1-Click Paranoid Mode Phase 2 (`0.11.5-1517`, macOS, Windows 11 & Linux):** Toggle in Settings beneath Connections or from Chat's composer pill. Persists hard locks across `cloak-core`, `cloak-door`, `AppSettings`, and Tauri (`set_paranoid_mode`): saves prior posture, locks `AnonCloud` (Tor), bounded single-worker Cover Traffic (`16 MiB` / `60` request default cap), and mandatory Prompt Rewriting (`Review before sending`) ON, advances `PolicyEpoch`, automatically enforces the SHA-256 preview-matches-wire gate (`x-cloak-paranoid-sha256`) on cloud consultations, powers Chat's **Consult Remote (Abstract)** side-by-side preview (with interactive **Remove** controls for direct & cross-turn quasi-identifiers), exposes `GET /v1/cloak/paranoid/status` (honestly reporting macOS-only zkAPI availability on Windows/Linux without substituting account-linked APIs), and restores prior settings cleanly when turned off [B43; B44; B52; B55].
  - **Strict Offline Session (`effectiveSecurityProfile` / `offline_session_enforced`):** Strictly stronger than Paranoid Mode. When enabled, `effectiveSecurityProfile` collapses to `localOnly` and `effectiveRemoteControlEnabled` collapses to `false` (`AppSettings.swift`), blocking all cloud inference, Remote MCP, Darkbloom Earn (`DarkbloomMode.enforceSecurityProfile`), NEAR/Phala cloud helpers, remote Secrets Broker tunnels, `NeuralPII` downloads, LoRA Hub egress (`HF_HUB_OFFLINE=1`), live TLS PQC checks, and Notebook network access (`403 offline_session_active` / `offline_session_enforced`), while preserving truthful Offline Session refusal reasons in `cloak-door` [C12; C47; C48; C53; C71; C78; C86; C94; B1; B16; B17; B43; B44; B45].
- **Firewall Presets** (`Standard`, `Strict`, `Paranoid`, `Custom`) govern 13 safety knobs via shared Rust logic (`firewall.rs`) [C18:5-221]:
  - **Safety floor required by all three named presets:** `blockSecrets=true`, `tripwireHud=true`, `maskEntities=true`, `neuralPiiFailurePolicyIsBlock=true`, `spendGuardEnabled=true`, `tokenTor=true`, `cover=true`, `boundlessAttribution=false`. Disabling any safety-floor knob switches the level to **`Custom`** [C18:93-101].
  - **`Standard`:** safety floor + `rewriteMode=review`, `nearTor=false`, `nearRequireSignature=false`, `clipboardSecretGuard=false`; keeps current Security Profile [C18:112-114,188-204].
  - **`Strict`:** safety floor + `rewriteMode=automatic`, `nearTor=true`, `nearRequireSignature=true`; keeps current Security Profile [C18:104-110,124-128].
  - **`Paranoid`:** safety floor + `rewriteMode=automatic`, `nearTor=true`, `nearRequireSignature=true`, `clipboardSecretGuard=true`, **`mcpDefaultReadOnly=true`**, and **monotonic profile tightening** (`privateCloud` tightens to `anonCloud`; `localOnly` stays `localOnly`; widening back to `privateCloud` exits `Paranoid` to `Custom`) [C18:88,105-107,129-137,283-289].
  - **Corrupt config safe defaults:** if `config.json` is unreadable or corrupted, Cloak falls back to `localOnly` + `Paranoid` toggles [C18:207-216].

**Rules**
- Never ask the user to weaken their Security Profile or disable Firewall safety-floor knobs just to work around a blocked request without explaining the exact privacy cost first.
  - Why: `403 security_profile_blocked` or `400 secret_blocked` is Cloak doing its job; widening the profile changes the user's threat boundary globally [C17:212-341; C18:93-101].

---

## 4. Choosing an inference rail (Local & Cloud)

### 4.1 Privacy and leakage across all 20 routes (1 local + 19 cloud routes)
**For:** all agents

**Understand**
All **20 routes** (`local` + **19 cloud routes** across 18 cloud provider groups, including `pearl`, `malibu`, and `antseed` on live **`0.11.5-1517`**) are wired in both native Chat and Cloak Incognito (`127.0.0.1:8742`) [C7:117-141,767-769; C12:488-536; C17:34-60; B7; B9; B43; B47; B51; B52; B55]. Local prompt rephrasing (`Qwen 3.5 9B`) runs before egress on every cloud rail **except** `near`, `orbio_incognito`, and `opengradient_private` [C7:873-874; C17:138-140].

| Rail (`DoorRoute`) | Plaintext Visibility & Verification | Auth / Payment & Linkability | Min Profile | Key Capabilities & Caveats |
| :--- | :--- | :--- | :--- | :--- |
| **`local`** (built-in workers + loopback `127.0.0.1`) | Stays on device for built-in workers; external loopback servers carry `externalLoopbackUnverified` caveat [C28:8-32; C29:209-264] | `$0`, no account, zero remote linkage | `localOnly` | Open-weight models only; Claude aliases map on `/v1/messages`; `vmlx`/`nano` macOS-only, `llama-server` on Win/Linux [C4:125-142] |
| **`zkapi`** (Anon Inference) | Upstream model host sees shielded, locally reworded plaintext; **no E2EE**; retention varies by model [C28:138-162; D6:1-233] | One-time ZK spend ticket per turn from 30-day ETH deposit + forced Tor + Cover Traffic (`key reuse = 0`); content/timing correlation still possible [C30:478-482; D6:219] | `anonCloud` | **macOS ONLY** (`zkapi_supported_on_platform == false` on Windows/Linux); serves real Claude models; non-streaming; ~35–78s settlement; 30-day expiry [C60:266; D1:100; D6:13] |
| **`near`** (NEAR AI Cloud) | Client-verified Intel TDX + NVIDIA GPU ITA + **E2EE v4** (`X25519`+`HKDF-SHA256`+`XChaCha20-Poly1305`+PADMÉ) + Ed25519 response sigs + hybrid PQ TLS (`X25519MLKEM768`) [C23:1-132; C2:48-63] | NEAR API key links billing/account; optional 2-circuit Tor hides IP (`nearTor`) [C2:48-63] | `privateCloud` | Open-weight `owned_by == "nearai"` models only (no Claude); non-streaming; no local rewording [C7:873; C23:59] |
| **`orbio_incognito`** | Zero-network sandboxed worker verifies DCAP TDX quote (Phala v2 / NEAR v3 / Orbio-Private) + attested E2EE; `keyCustodyAppraised: false` [C26:1-65,281-368] | Orbio OAuth 2.1 PKCE (account-linked); opt-in `orbioTor` [C26:1-65] | `privateCloud` | **Single-turn text ONLY**: rejects streaming, tools, vision/audio, structured outputs, and multi-role with `422 capability_unsupported`; never fails over; Pack 5 auto-downloaded on macOS only [C7:672,862; C26:25-45; C76:360-383] |
| **`phala`** | Client-verified Intel TDX gateway (`inference.phala.com`) + declared repo commit + dstack KMS chain + per-reply Ed25519 receipt (blocks reply if receipt verification fails); gateway sees plaintext inside TEE (reworded locally first) [C24:1-90; C28:320-344] | Phala API key (account-linked); follows `token_tor`; contractual ZDR (`provider.zdr=true`) [C24:1-90; C2:65-79] | `privateCloud` | Proves gateway & declared public commit, **not** model weights or image provenance; non-streaming [C24:1-90] |
| **`venice`** | Venice proxy sees shielded, locally reworded plaintext; **`TEE` quotes are provider-reported, NOT client-verified**; `Private`+`TEE` enforced by default (`Anonymous` models allow third-party retention) [D7:15-188,336-453; C28:60-84] | Isolated Base USDC wallet (`x402` EIP-3009 + SIWX) or BYO API key; single wallet/key links turns; Tor by default or Direct HTTPS [D7:514-614] | `privateCloud` | Open-weight Private/TEE models (no Claude); streaming SSE; halts if model tier changes or remaps [D7:336-453] |
| **`tempo`** (Boundless + Tempo MPP) | Serving host sees shielded, locally reworded plaintext; **no verified contractual ZDR** (`ProviderStandard`) [C28:86-110,766-771] | Accountless Tempo `USDC.e` (`4217`) HTTP 402 MPP channels + Tor by default; single wallet/channel is linkable; opt-in `User-Agent: Cloak` off by default [C2:39-46; C17:308] | `privateCloud` | **Serves real Anthropic Claude models** + frontier models; non-streaming; non-cancellable once accepted [C2:39-46; C5:442] |
| **`surplus`** (`@AskSurplus`) | Gateway & serving host see shielded, locally reworded plaintext; strict `/zdr/v1/chat/completions` (`x-si-require: data.zdr`, contractual ZDR; blocks if ZDR cannot be enforced) [C28:112-136] | Isolated Base USDC wallet (`x402`/Permit2) or API key (linkable); follows `tokenTor` [C28:112-136; D3:21] | `privateCloud` | ZDR-enforced gateway; non-streaming [C28:112-136] |
| **`opengradient_private`** (OHTTP) | RFC 9180/9458 chunked OHTTP hides prompt from relay and IP from proxy enclave + local `RSA-PSS-SHA256` sig check, **but commercial upstreams (Anthropic/OpenAI/Google/xAI) receive plaintext from proxy**; no local TDX quote verification [C25:1-43,199-272] | Developer API key or CLI-auth session (no wallet); no local rewording [C25:1-43; C7:873] | `privateCloud` | Commercial frontier models via OHTTP proxy; non-streaming [C25:1-43] |
| **`opengradient_verified`** ($OPG x402) | Pinned TLS X.509 DER to on-chain TEE + `RSA-PSS-SHA256` sig check; **commercial upstreams still see plaintext**; `PRIVATE` settlement default (avoids on-chain hashes) [C25:5-8,140-163] | Isolated Base `$OPG` wallet (Permit2 `x402`, linkable); follows `tokenTor` [C25:140-163] | `privateCloud` | Local rewording enabled; non-streaming [C25:140-163] |
| **`orbio_gateway`** | Non-attested TLS; Orbio gateway & serving host see shielded, locally reworded plaintext [C26:12-13; C28:396-448] | Orbio OAuth 2.1 PKCE (account-linked); opt-in `orbioTor` [C26:12-13] | `privateCloud` | Full streaming (incremental in Rust), tools, and vision [C12:1443-1464; C26:12-13] |
| **`chutes`** (SN64) | **Standard HTTPS only**: serving host & Chutes gateway see plaintext; TEE model IDs do **not** enable E2EE. Toggling `chutes_e2ee_enabled` **is blocked (`501 chutes_e2ee_not_configured`)** [C27:59-68; C28:294-318] | Chutes Bearer API key (account-linked) [C28:294-318] | `privateCloud` | Incremental SSE in Rust; Windows marks `windows: false` for E2EE while Standard HTTPS remains runnable [C12:1443; C28:309] |
| **`prime_inference`** | Non-TEE TLS; Prime (and third-party host on `PrimeGateway` models) sees plaintext; retention depends on model host [C28:164-188,789-795] | Prime Bearer API key (account-linked; local spend cap only); opt-in `primeTor` [C28:164-188] | `privateCloud` | Incremental SSE in Rust; conservative 8K/4K fallback when metadata incomplete [C12:1443; C28:164-188] |
| **`openrouter`** | OpenRouter & serving host see plaintext; sets `plugins: []` and strict ZDR `provider` filter when enabled; **classified `SafetyRetentionPossible`** unless user disables Safety Retention in OpenRouter account [C28:190-214,781-787] | OpenRouter API key or loopback OAuth PKCE (account-linked); opt-in experimental Tor [C28:190-214] | `privateCloud` | Incremental SSE in Rust; zero attribution headers unless opted in [C12:1443; C28:190-214] |
| **`engy`** (SN53) | Serving host sees plaintext; contractual ZDR default ON (`x-engy-zdr`), returns `503 engy_no_eligible_worker` if no match; TOPLOC proofs are `ProofReceivedUnverified` [C28:216-240] | Engy Bearer API key (prepaid credits, no TAO wallet) [C28:216-240] | `privateCloud` | Incremental SSE in Rust; region & ZDR filters [C12:1443; C28:216-240] |
| **`deepinfra`** | Serving host sees plaintext; direct models document ZDR with exceptions, **but third-party models are not yet filtered out by Cloak** [C28:242-266,800] | DeepInfra Bearer API key (account-linked); opt-in experimental Tor [C28:242-266] | `privateCloud` | Incremental SSE in Rust [C12:1443] |
| **`akashml`** | Serving host sees plaintext; **NOT ZDR** (up to 30-day error-log retention) [C28:268-292,804-809] | AkashML Bearer API key (managed credits, no AKT wallet); opt-in experimental Tor [C28:268-292] | `privateCloud` | Incremental SSE in Rust [C12:1443] |
| **`pearl`** | Serving host sees shielded plaintext; defaults to `StorePromptsPosture::UnknownUserDeclared` (retention depends on Pearl residency/contract); persisted SSRF-validated `global`/`enterpriseEu`/`enterpriseCustom` residencies + `pearl_tor` [B7; B27] | Pearl API key (`sk-prl-infapi-...`, Keychain `sh.regents.cloak.pearl`, account-linked); zero cross-provider failover [B7] | `privateCloud` | Strict dynamic `GET /models` (no fallback); adds `POST /v1/completions`; 6 `cloak_pearl_*` MCP tools (`remote_safe: true`, `remote_propose_safe: false`) & `cloak pearl` Rust CLI; Workspace UI is macOS-only (§9.4) [B7; B27] |
| **`malibu`** | Non-TEE TLS; serving host sees shielded plaintext; `all_verified` covers weight hashes only (pre-beta credits) [B9] | Keychain-only `malibu` & `malibu.invite` (`privateCloudOnly`, account-linked) [B9] | `privateCloud` | Targets `https://api.malibu.tech/v1` (`glm-5.3-flash-uncensored`); enforces `n=1` (`400 malibu_unsupported_n`); `429 malibu_quota_exhausted`; 2 local-only `cloak_malibu_*` MCP tools (`remote_propose_safe: false`); Workbench UI macOS-only (§9.4) [B9] |
| **`antseed`** *(Cloud catalog id `antseed_buyer`)* | Non-TEE peer inference: **Antseed sellers see plaintext prompts and are never private** [C40; B51] | Local Antseed proxy (`http://127.0.0.1:8377`) + native Colony worker / peer credits; stops under `LocalOnly`, `AnonCloud`, and Strict Offline [B51] | `privateCloud` | Pairs with native Antseed Colony worker, `ApprovalBindingV3`, and 4 `cloak_antseed_*` MCP tools (§9.3, §6.5) [B48; B51] |

**Leaks**
- No cloud rail hides identifying facts written inside the prompt text itself or multi-turn conversation history; local prompt rephrasing (`Qwen 3.5 9B`) intentionally preserves code, paths, identifiers, URLs, and numbers verbatim (§6.1) [D1:115,124].
- `NEAR` E2EE v4 is still labeled `"E2EE v3"` in two Rust display strings (`security_profile.rs`), even though `cloak-near` executes E2EE v4 on the wire [C17:93,119; C23:1,59].

### 4.2 Decision graph: choosing an inference rail
**For:** all agents

How to use it:
- Walk this graph once per workload (or per connected app) before configuring a Cloak route; never pick a rail from memory.
- Start at [Host OS and Security Profile](#graphnode-host-os-and-security-profile), read the Question and every `Info:` bullet under it, choose the matching branch, and follow its `GoTo` link until you reach a leaf.
- Each leaf carries two tags: `Info: Support:` (exact OS and Cloak runtime support) and `Info: Trodden:` (`well trodden`, `thin`, or `untrodden`).
- Record the path (node, branch, leaf) and tell the user the leaf's leaks and OS limits in plain terms. You can also cross-check mechanically with `python3 scripts/route_advisor.py` (pass `--include-beta` to include `pearl` and `malibu`, and `--offline` when Strict Offline Session is enabled).

For every rail:
- Every request through `127.0.0.1:8742` passes through Private Data Mask (Secret Tripwire + reversible alias masking, with aliases never restored in `tool_calls`) and enforces the 10,000-character per-user-message cap (§5.1, §6.1) [C10:102-103; C19:302-318].
- Local Access (Approved Folders, `MEMORY.md`, Voice Notes, Calendar) never enters any Cloak Incognito LLM rail; use `/v1/context/*` or `/v1/context/mcp` instead (§6.5) [C4:116].

The graph:

#### GraphNode: Host OS and Security Profile
- Question (cases, first match): What Security Profile is active on the user's machine?
  - Info: Why ask: Security Profile is a hard, live-enforced gate; requesting a disallowed rail always returns `403 security_profile_blocked` (§3.3) [C17:212-341].
  - Case (local only): `localOnly` (**Local only** / **Local Mac/PC/device only**): GoTo [Local execution target](#graphnode-local-execution-target).
  - Case (anon only): `anonCloud` (**Anon only** / **zkAPI only**): GoTo [Can this workload stay on-device?](#graphnode-can-this-workload-stay-on-device).
  - Case (else): `privateCloud` (**All modes** / **Cloud allowed**): GoTo [Can this workload stay on-device?](#graphnode-can-this-workload-stay-on-device).

#### GraphNode: Can this workload stay on-device?
- Question (yes or no): Can an offline open-weight model on the user's machine meet the task's quality, speed, and context needs (or does the user forbid any prompt from leaving the machine)?
  - Info: Why ask: privacy comes first, and `Local ($0)` has zero remote leakage, zero token cost, and works identically under all three Security Profiles (§1.3, §4.3) [C1:10; C28:8-32].
  - Answer (yes): GoTo [Local execution target](#graphnode-local-execution-target).
  - Answer (no): GoTo [Is payment and account unlinkability required?](#graphnode-is-payment-and-account-unlinkability-required).

#### GraphNode: Local execution target
- Question (cases): Where should local inference run?
  - Info: Why ask: built-in Cloak workers are sandboxed with zero HTTP server and verified SHA-256 weights, whereas external loopback servers are unverified third-party processes (§4.3) [C4:125-142; C29:209-264].
  - Case (built-in worker): Use Cloak's built-in sandboxed local worker (`DoorRoute::Local` -> `vmlx-swift` MLX, `nanoattention`, or Metal `llama.cpp` + `libmtmd` on macOS; `llama-server` CPU/Vulkan on Windows and Linux) (§4.3).
    - Info: Support: Ships on macOS (MLX + nano + Metal llama), Windows 11 (CPU/Vulkan llama), and Linux (Vulkan/CPU llama) [C4:125-142; C1:121]
    - Info: Trodden: well trodden (default local chat and `$0` Connected Apps rail across all three OSes)
    - Info: Leaks: Nothing leaves the device during inference; model weight downloads are separate HTTPS transfers (or opt-in P2P on macOS / Linux ≥6.7).
  - Case (existing loopback server): Reuse an existing `127.0.0.1` loopback server (Ollama `:11434`, LM Studio `:1234`, `mlx-serve` `:11234`, Splash `:8000`, TensorFold/Basalt `:8080`, Jan `:1337`, or Darkbloom Local on macOS 27+) via Cloak's `DoorRoute::Local` (§4.3) [C29:67-123].
    - Info: Support: Ships on macOS, Windows 11, and Linux (Darkbloom Local is macOS 27+ only) [C29:67-123; C71:3-48]
    - Info: Trodden: well trodden (standard loopback discovery path when weights are already downloaded)
    - Info: Leaks: Cloak tags external loopback servers `externalLoopbackUnverified` — plugins or remote relays inside the third-party server are outside Cloak's verification boundary [C29:209-264,388-397].

#### GraphNode: Is payment and account unlinkability required?
- Question (yes or no): Must each request be unlinkable at the payment and network layer (no reusable API key, OAuth account, or single crypto wallet), or is the Security Profile set to `anonCloud`?
  - Info: Why ask: only `zkAPI` breaks payment linkability per turn, and `zkAPI` is currently **macOS-only** (§3.2, §4.1) [C60:266; D6:219].
  - Answer (yes): GoTo [Unlinkable rail availability](#graphnode-unlinkable-rail-availability).
  - Answer (no): GoTo [Cloud capability and trust priority](#graphnode-cloud-capability-and-trust-priority).

#### GraphNode: Unlinkable rail availability
- Question (cases): Which OS is running?
  - Info: Why ask: `zkapi_supported_on_platform` is `true` only on macOS (`Virtualization.framework` + LUKS2 `payment-disk.img`); Windows lacks `payment-disk.vhdx` and Linux lacks Sealed VM launch (§3.2) [C60:265-266,442-448].
  - Case (macos): Use **Anon Inference (`zkAPI`)** (`DoorRoute::Zkapi`) over Tor + Sealed Linux VM + local prompt rewriter (§4.1, §10.2). Serves real Anthropic Claude models (Tier 25+ requires `$5+` ETH deposit); read `references/beta-and-audit-risks.md` for the 30-day contract expiry and operator-pause asymmetry [D6:13,219; D2:115].
    - Info: Support: Ships on macOS only (requires Pack 1 `linux_vm` and `cloak start`) [C60:266; C76:294-300]
    - Info: Trodden: well trodden on macOS (non-streaming; ~35–78s turn settlement; buffered SSE on `/v1/messages` and `/v1/chat/completions`)
    - Info: Leaks: Zero payment/IP linkage (`key reuse = 0`), but **no E2EE** — upstream model host sees locally reworded plaintext; content and timing can still correlate turns [D6:1-233].
  - Case (windows or linux): **No unlinkable cloud rail exists on Windows or Linux yet.** Stay on [Local execution target](#graphnode-local-execution-target) if unlinkability is mandatory, or ask the user whether moving to `privateCloud` with an attested TEE (`NEAR AI`) or Tor-routed accountless wallet (`Boundless + Tempo` or `Venice`) is acceptable: GoTo [Cloud capability and trust priority](#graphnode-cloud-capability-and-trust-priority).

#### GraphNode: Cloud capability and trust priority
- Question (cases, first match): What is the primary requirement for this cloud workload (under `privateCloud`)?
  - Info: Why ask: real Claude models, client-verified hardware E2EE, incremental streaming/tools, and accountless crypto payment do not all live on the same rail (§4.1).
  - Case (real claude models): You need real Anthropic Claude models (`claude-sonnet-*`, `claude-opus-*`) with tools or coding workflows: use **Boundless + Tempo (`tempo`)** (accountless Tempo `USDC.e` HTTP 402 MPP over Tor + local rewriter) on all 3 OSes, or **Anon Inference (`zkapi`)** on macOS if payment unlinkability beats speed (§4.1) [C2:39-46; D2:114-115].
    - Info: Support: `tempo` ships on macOS, Windows 11, and Linux (`zkapi` macOS only) [C1:122; C28:86-110]
    - Info: Trodden: well trodden (default Cloak Private Cloud rail for coding agents needing real Claude models)
    - Info: Leaks: Serving host sees locally reworded plaintext; single Tempo wallet/channel links activity on-chain and at Boundless; no verified contractual ZDR (`ProviderStandard`); non-cancellable once accepted [C28:86-110,766-771; C5:442].
  - Case (attested e2ee): You want client-verified hardware TEE attestation plus end-to-end encryption so no gateway sees plaintext: GoTo [Attested E2EE choice](#graphnode-attested-e2ee-choice).
  - Case (attested gateway): You want a client-verified Intel TDX gateway with per-reply Ed25519 receipts and contractual ZDR using your own API key: use **Phala (`phala`)** via `cloak-near` (local prompt rewording runs first; blocks reply if receipt verification fails) (§4.1) [C24:1-90].
    - Info: Support: Ships on macOS, Windows 11, and Linux [C1:276; C6:48,113]
    - Info: Trodden: thin (non-streaming; gateway proof covers gateway and declared public commit, not model weights)
    - Info: Leaks: Gateway TEE sees locally reworded plaintext; Phala API key links account; ZDR is contractual [C24:1-90; C28:320-344].
  - Case (accountless open-weight or zdr crypto): You want accountless Base USDC (`x402`) without a consumer login for open-weight or ZDR models: use **Venice (`venice`)** (enforced `Private`/`TEE` tiers, Base USDC `x402` or BYO key, Tor or Direct) or **Surplus (`surplus`)** (strict `/zdr` endpoint, Base USDC `x402`/Permit2) (§4.1) [D7:15-188; C28:60-84,112-136].
    - Info: Support: Both ship on macOS, Windows 11, and Linux [C28:60-84,112-136]
    - Info: Trodden: well trodden (`venice` supports streaming; `surplus` enforces contractual ZDR)
    - Info: Leaks: Provider sees locally reworded plaintext; reused Base wallet or API key links turns; Venice `TEE` labels are provider-reported, not client-verified [D7:336-453; C28:60-84,112-136].
  - Case (else): You want BYO-key OpenAI-compatible incremental streaming (Rust), enterprise residency / legacy `/v1/completions`, peer inference, or specific model catalogs (`orbio_gateway`, `openrouter`, `engy`, `prime_inference`, `chutes`, `deepinfra`, `akashml`, `opengradient_private`, `opengradient_verified`, `pearl`, `malibu`, `antseed`): pick from the §4.1 rail table after telling the user that rail's exact retention and plaintext caveats.
    - Info: Support: All 12 rails ship on macOS, Windows 11, and Linux on `0.11.5` (Chutes E2EE returns `501` everywhere and is `windows: false`; AkashML retains error logs up to 30 days; OpenRouter requires disabling Safety Retention in-account; `pearl` and `malibu` Workspace/Workbench UIs are `MACOS_ONLY` §9.4) [C27:59-68; C28:164-318; B7; B9; B27; B51; B52; B55]
    - Info: Trodden: thin to well trodden depending on provider (incremental SSE in Rust `cloak-door`; buffered SSE on macOS; `pearl` enforces zero cross-provider failover; `malibu` enforces `n=1`)
    - Info: Leaks: Serving host (and gateway, where present) sees plaintext; API key/OAuth/wallet links account; OpenGradient OHTTP still forwards plaintext to commercial upstreams; Pearl defaults to `UnknownUserDeclared`; Malibu `all_verified` covers weight hashes only (non-TEE); Antseed sellers see plaintext [C25:1-43; C28:164-318; B7; B9; B51].

#### GraphNode: Attested E2EE choice
- Question (yes or no): Does the request need multi-turn history, tool calling, streaming, or cross-OS packaging without manual worker staging?
  - Info: Why ask: `Orbio Incognito` rejects streaming, tools, vision, structured outputs, or multi-role messages with `422 capability_unsupported`, and its Pack 5 worker only auto-downloads on macOS (§3.2, §4.1) [C26:25-45; C76:360-383].
  - Answer (yes): Use **NEAR AI Cloud (`near`)** via `cloak-near`: client-verified Intel TDX + NVIDIA GPU ITA + **E2EE v4** + Ed25519 `/v1/signature/{id}` verification + hybrid PQ TLS (`X25519MLKEM768`, opt-in `require_pq`), optional 2-circuit Tor (`nearTor`) (§4.1) [C2:48-63; C23:1-132].
    - Info: Support: Ships on macOS, Windows 11, and Linux (`cloak-near` bundled on all three OSes) [C1:122; C5:109]
    - Info: Trodden: well trodden (0 GB local download; open-weight `owned_by == "nearai"` models only; non-streaming; buffered SSE in Incognito)
    - Info: Leaks: Prompt encrypted to attested enclave, but NEAR API key links billing/timing to the NEAR account (enable `nearTor` to hide client IP) [C2:48-63].
  - Answer (no): You may use **Orbio Incognito (`orbio_incognito`)** for single-turn text-only prompts on macOS (Pack 5 auto-downloaded; manual worker staging required on Windows/Linux), or **NEAR AI (`near`)** on all OSes (§4.1) [C26:1-65; C76:360-383].
    - Info: Support: Ships inline on macOS (Pack 5); requires manual worker staging on Windows/Linux [C26:281-368; C76:360-383]
    - Info: Trodden: thin (strictly single-turn text; never fails over; `422` on tools/streaming/vision/multi-role)
    - Info: Leaks: Encrypted to attested enclave (Phala v2 / NEAR v3 / Orbio-Private), but `keyCustodyAppraised: false` and Orbio OAuth account/billing remain linked [C26:1-65; C28:346-394].

Leaves at a glance:
- Built-in local worker (`Local`): ships all 3 OSes (MLX/nano macOS-only); well trodden.
- Existing loopback server (`Local`): ships all 3 OSes (`externalLoopbackUnverified` caveat); well trodden.
- Anon Inference (`zkapi`): macOS only; well trodden on macOS.
- Boundless + Tempo (`tempo`): ships all 3 OSes; well trodden (real Claude models).
- NEAR AI Cloud (`near`): ships all 3 OSes; well trodden (E2EE v4 + TDX/GPU TEE).
- Orbio Incognito (`orbio_incognito`): macOS Pack 5 inline (manual on Win/Linux); thin (single-turn text only).
- Phala (`phala`): ships all 3 OSes; thin (gateway TDX + signed receipt).
- Venice (`venice`) / Surplus (`surplus`): ships all 3 OSes; well trodden (accountless Base USDC / ZDR).
- BYO-key OpenAI-compat / OpenGradient rails (+ `origin/beta` `pearl`, `malibu`): 9 main rails ship all 3 OSes (Chutes E2EE `501`); `pearl`/`malibu` live on `origin/beta` (`--include-beta`); thin to well trodden.

### 4.3 Local inference, loopback discovery, and model management
**For:** coding agents, autonomous/headless

**Understand**
- **macOS built-in workers** run as three App-Sandboxed zero-HTTP helpers communicating via `RewriterKit.Frames` binary stdin/stdout IPC: `vmlx-worker` (Pack 2, Apple MLX + JANGH2/2L/4M + DSpark MTP + `MLXVLM`), `nano-worker` (`nanoattention` Zig+Metal NVFP4 + DFlash 2), and `llama-worker` (Metal `llama.cpp b12858` + `libmtmd` vision + GBNF prompt rewriter `Qwen 3.5 9B`) [C4:125-130].
- **Windows and Linux built-in workers** run `llama-server` (`b12858`) with CPU + Vulkan (and `mtmd.dll` vision on Windows); CUDA/ROCm can be staged in custom Linux builds [C1:121; C5:108].
- **4-Category Local Models Catalog (`0.11.5-1517`, macOS, Windows & Linux):** Organizes local models into **Fast Decisions**, **Everyday, Agentic**, **Smarter, Slower**, and **Scientific** tabs, enabling native `llama-worker` structured tool calling across all 10/10 built-in `.llama` models (`supportsTools: true` for Cloak Agent v1), SHA-256-pinned **NVIDIA Nemotron-3.5-Decision-8B-NVFP4** (`vllm/sglang` NVFP4/FP8/BF16 for 16 GB+ VRAM NVIDIA GPUs on Windows/Linux), and opt-in 64 GB+ RAM **DeepSeek-V4.1-Flash-1214** 1-bit (`UD-IQ1_M` 250.4 GB / `UD-IQ1_S` 233.0 GB with lazy `mmap` Engram streaming) [B43; B46; B52; B56].
- **Strict loopback discovery (SM-23) & Local Inference Stage 1A/1B:**
  - Loopback probes (`is_strict_loopback_endpoint`, `build_loopback_http_client`, and shared no-redirect `work_http.rs` helpers) accept literal `127.0.0.1` or `::1` only with `no_proxy()` and HTTP redirects disabled (non-loopback targets are blocked): Splash (`:8000`), TensorFold/`llama-server`/Basalt (`:8080`), `mlx-serve` (`:11234`), LM Studio (`:1234`), Ollama (`:11434`), Jan (`:1337`), Darkbloom Local (`~/.darkbloom/local.json`, macOS 27+), plus custom loopback **`oMLX`** and **`mlx-exl3`** endpoints [C2; C29:67-123; C89; B16; B18].
  - **Stage 1A/1B (`mlx_serve`, `oMLX`, `mlx-exl3`, `MemoryGovernor`):** Qualified **`mlx-serve v26.12.4+`** loopback discovery and Seatbelt-confined Pack **`mlx_serve`** (macOS 26.2+ Apple Silicon, `HF_HUB_OFFLINE=1`, strict model ID echo) with **`managedMlxServe`** dispatch and **`LoopbackSSEStream`**; **`oMLX`** + **`oQh` v1/v2** nested config tensor encoding detection; **`mlx-exl3`** text-only preview guard (rejects vision/audio, tools, and `response_format`); streaming **`smoke-v2`** telemetry; and unified 5-tier **`MemoryGovernor`** with 4-state cancellation (`statusTier: "implemented"` in `capability-manifest.v1.json`) [B18; B19; B20; B21; B29; B47].
- **Local AI hardening (`SM-22`..`SM-25` + Wave #15 `8554973c`):**
  - `SM-22`: Local AI MCP tools enforce `PermissionCenter` scopes and `confine_local_model_path` (§6.5) [C48; C49; C88].
  - `SM-23` + Wave #15: Strict literal loopback client (`127.0.0.1`/`::1`, no proxies/redirects) and shared HTTPS/loopback no-redirect helpers (`work_http.rs`); Ollama blob resolution verifies `GGUF` magic bytes; Hugging Face cache symlink resolution is confined inside the HF cache root; `NeuralPII` downloads cancel on offline/teardown [C88; C89; B16].
  - `SM-24` + Wave #15: MLX LoRA training validates all CLI flags/paths, emits `-c lora_config.yaml`, and sets `HF_HUB_OFFLINE=1` when offline/local-only [C88; B16].
  - `SM-25`: `ScrubEngine::scrub_text_with_options` supports PII-only scrubbing for local training and session imports [C51].
- **OpenFace 10x Hub, Pirate Face, and Windows AppContainer (`0.11.5-1517`):**
  - Multi-mirror HTTPS + Tor v3 `.onion` mirror + offline gzipped ETag snapshot (`/api/v1/snapshot/catalog.jsonl`, 6h TTL, zero-query-leak local search) + selective `--include` shard expansion [B5; B43].
  - Adds **Hugging Face cache export**, **D10 CoW cross-seeding** (`storage_interop.rs`), **official orgs & typosquat guard** (`orgs.rs`), full Windows/Linux `LocalModelsView` parity, and **6 `cloak_swarm_*` MCP tools** (`status`, `search`, `inspect_sha256`, `dedupe_scan`, `export_hf_cache`, `propose_download`) [B23; B43; B48].
  - **Pirate Face (`pirateface.co`):** Spotlight, multi-quant lookup, rescue downloads, and reverse SHA-256 search with anti-TOCTOU `cloak.pirateface.lookup.v1` fingerprint; carries **no** standalone Ed25519 witness attestation and upgrades to `OpenFaceWitnessAttested` **only** when matched against a full local OpenFace snapshot [B4].
  - **Confinement (`sandbox.rs` + `cloak-win-sandbox`):** Optional `librqbit` P2P sharing is confined by macOS Seatbelt (`sandbox-exec`), Linux **kernel ≥6.7 / Landlock ABI v4+ + seccomp-BPF**, and **Windows AppContainer Sandbox (`cloak-win-sandbox`, `windows-appcontainer`)** with handle-pinned non-reparse ACLs and WFP UDP drop (blocked on unsupported hosts) [C1:273; C63:57-135; B22]. P2P is hard-blocked in `localOnly`, `anonCloud`, and Offline Session, and never routed over Tor [C17:395-406].
- **Cloak Local Benchmarks V1 (`cloak-bench/1`):**
  - Runs 100% offline loopback benchmarks (`speed-mem-v1` and 12-case `tool-call-v1`, default `http://127.0.0.1:8742`, `--api-key-env`, zero raw keys stored) via macOS SwiftUI (`LocalBenchmarksView`) or Rust CLI `cloak bench {run|list|inspect|verify|submit}` (**0 `cloak_bench_*` MCP tools**) [B15].
  - Emits Ed25519 JCS-signed `cloak-bench/1` receipts (32 KiB canonical payload cap, `O_NOFOLLOW` signing-key read), uses a strict no-redirect HTTP client, enforces narrow-only `--profile` (cannot widen active Security Profile), previews exact redacted JSON on `submit` (requires explicit `--yes`), and hard-blocks clearnet submission in `LocalOnly`, `AnonCloud`, and `Strict Offline Session` [B15].

**Watch out**
- External loopback servers carry `externalLoopbackUnverified`: Cloak cannot verify whether plugins or proxies inside Ollama, LM Studio, or `mlx-serve` forward requests off-device [C29:209-264,388-397].
- In Rust `cloak-cli`, `cloak models unload` intentionally exits `1` rather than lying success, because no managed `llama-server` process is attached to a one-shot CLI invocation [C37:997-1005,2067-2071].

**Build**
- Rust `cloak-cli` (Windows/Linux) model commands: `cloak models list|pull|ps|load|rm|update|inspect|check|overrides|share-status|inspect-torrent|openface-search|share-pack [--json]` [C37:80,200-236,961-1089].
- Check OpenFace P2P eligibility on Linux/Windows: `cloak models share-status --json` [C37:200-236].

### 4.4 Smart Private Cloud failover and economy routing
**For:** coding agents, autonomous/headless

**Understand**
- Opt-in Smart Private Cloud failover routes around degraded cloud rails using normalized outcomes and cooldowns (`failover.rs`, mirrored to Swift via `CloakFFI`) [C7:666-677; C21:40-149]:
  - `TemporarilyBusy` (`429`/`529`/rate-limited): **model-scoped cooldown** (`Retry-After` clamped `5–180s`, default `60s`), allows fallback without penalizing the entire provider [C21:40-149].
  - `Unavailable` (`502`/`503`/`504`/Tor/unreachable pre-accept): **provider-wide `120s` cooldown**, allows fallback [C21:40-149].
  - `FundingRequired` (`402`/depleted wallet/deposit): **provider-wide `300s` cooldown** (never shortened by a subsequent `120s` outage), allows fallback [C21:204].
  - `AuthOrAuthorizationFailure` (`401`/`403`), `UnsupportedCapabilityOrContext` (`400`/`404`/`413`/`422`), `UserCancelled`, and `AcceptedOutcomeUncertain` (paid request already accepted upstream): **`0s` cooldown, `allowsFallback: false`** (prevents double-paying a second rail) [C21:40-149].
- **`0.11.0` Cloud hardening (`origin/main`):**
  - `surplusRequireZDR` defaults to **`true`** (`AppSettings.swift`) [C94].
  - `isDefinitePreChargeFailure` includes HTTP `501` plus `offline_session*`, `wallet_terms_required`, `chutes_e2ee_not_configured`, and `tor_required`, releasing pre-send spend holds cleanly without false `Ambiguous` promotion [C7].
- Request header `X-Cloak-Route: local | economy | auto-economy` lets agents request local or economy routing; when economy routing runs, Cloak emits `X-Cloak-Economy-Decision` and `X-Cloak-Economy-Reason` response headers [C7:823,1133-1136; C12:1293-1296,1563-1568].

**Rules**
- Rely on Cloak's three hard non-escalation guarantees:
  1. Smart Auto-Failover **never** escalates off `Local ($0)` to a cloud rail (`primary.isCloud == true` required; only explicit per-app `allowedAlternatives` can add cloud fallback when `localOnly == false`) [C7:675; C21:247].
  2. **Strict privacy boundary (`Door.MacRoute.requiresStrictPrivacyBoundary`):** `.near`, `.phala`, `.orbioIncognito`, `.openGradientPrivate`, and `.openGradientVerified` **return `503`** rather than silently downgrading to a lower-privacy rail [C7; C12:851; C21:247].
  3. **`DoorRoute::Pearl`** (`0.11.0` Beta) enforces **zero cross-provider failover** [B7].

**Platform gaps**
- macOS Swift puts `Surplus` 3rd (`fast`/`coding`) or 4th (`reasoning`), whereas Rust `cloak-door` `ProviderHealth::failover()` only auto-fails over among the 4 core rails (`Near`, `Venice`, `Tempo`, `Zkapi`), excluding `Surplus` and compat rails [C12:855; C21:11-37].

---

## 5. Cloak Incognito HTTP Gateway (`127.0.0.1:8742`) & Coding Agent Wiring

### 5.1 Endpoints, authentication, headers, limits, and streaming
**For:** all agents

**Understand**
- Cloak Incognito binds strictly to `127.0.0.1:<port>` (default `8742`, configurable `1024..65535`; `acceptLocalOnly = true` on macOS, `Ipv4Addr::LOCALHOST` in Rust) [C5:460; C7:392; C8:5-163; C12:561-570].
- **Authentication:** Every LLM and Context endpoint accepts either `Authorization: Bearer <token>` (checked first) or `x-api-key: <token>` [C7:624-644; C12:767-773].
  - Standard Connected App key: `cloak-<64 lowercase hex>` (256-bit random; shown once at creation; only SHA-256 hash stored and compared in constant time) [C7:86-100; D2:34].
  - Remote MCP lease token: `cloak-rmcp-<64 lowercase hex>`, restricted strictly to `GET /v1/context/capabilities` and `POST /v1/context/mcp` (any other route returns `403 remote_mcp_scope_violation`) [C7:622-638; C12:807-813; C47:11,92-97].
- **CSRF / Browser origin blocking:** Any request carrying an `Origin` header or `Sec-Fetch-Site: cross-site` is rejected with `403 browser_origin_denied` [C11:47; C12:760-765; C13:51].

**Build**
Complete HTTP route table (macOS Swift `CloakDoor` vs. Rust `cloak-door`):

| Method & Path | Auth | macOS Swift | Rust `cloak-door` | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `GET /healthz` | None (origin-checked) | **Not implemented** (`401` unauth / `404` auth) [C7:643-644,750] | **200 OK** [C12:718,885-889] | Returns `{ok, service, paused, securityProfile, defaultRoute}` |
| `GET /v1/models` | App key | Yes [C7:718-721] | Yes [C12:708,891-901] | Cloud model lists cached 60s; pass `X-Cloak-Health-Check: 1` to avoid incrementing usage |
| `POST /v1/chat/completions` | App key | Yes [C7:739-745] | Yes [C12:709,1141] | OpenAI Chat Completions wire format |
| `POST /v1/completions` *(Beta)* | App key | Yes (`pearl` branch) [B7] | Yes (`pearl` branch) [B7] | Legacy completions endpoint added for `DoorRoute::Pearl` |
| `POST /v1/responses` | App key | Yes [C7:739-745; C9:50-57] | Yes [C12:710] | OpenAI Responses API (used by Codex `wire_api = "responses"`) |
| `POST /v1/messages` | App key | Yes [C7:739-745; C9:30-47] | Yes [C12:711] | Anthropic Messages API (accepts `?beta=true`; auto-maps unknown Claude aliases) |
| `POST /v1/messages/count_tokens` | App key | Yes [C7:722-723] | Yes [C12:712,903-912] | On-device `ceil(chars/4).max(1)` estimate, zero network |
| `POST /v1/embeddings` | App key | Yes [C7:729-738] | Yes [C12:713,914-942] | Strictly `local` only (`403 embeddings_local_only`); runs Secret Tripwire pre-send |
| `POST /v1/decisions`, `POST /v1/systemone` | App key | Yes [C7:724-728,1334-1349] | Yes [C12:714-715,944-963] | System One Decision Engine (loopback runner or heuristic fallback) |
| `GET /v1/context/capabilities` | App key or `cloak-rmcp-` | Yes (host only) [C48:52] | Yes (host only) [C12:719] | Returns endpoints, scopes, MCP tools (schema differs: §6.5) |
| `GET /v1/context/{profile,memory,projects}`, `POST /v1/context/{search,drafts}` | App key | Yes (host only) [C48:54-65] | Yes (host only) [C12:720-724] | `PermissionCenter`-gated (§6.5) |
| `POST /v1/context/mcp` | App key or `cloak-rmcp-` | Yes (host only) [C48:71] | Yes (host only) [C12:726] | Streamable HTTP JSON-RPC 2.0 MCP server (**129 live Rust tools** + macOS `cloak_aztec_status` across **17 reviewed domains** on `0.11.5-1517`; §6.5) [B48; B53; B58] |
| `ANY /v1/context/{financial,publish}` | App key | Hard-blocked `403` [C48:73-75] | Hard-blocked `403` [C12:725-726] | Permanently `permission_forbidden` (audited) |
| `ANY /v1/context/posture` | App key | Hard-blocked `403` [B2; B3] | Hard-blocked `403` [B2] | 3rd permanently hard-blocked scope (`modify_security_posture`, §6.6) |
| `GET /v1/cloak/paranoid/status` | App key | Yes (host only) [B44] | Yes (host only) [B44] | Live Paranoid Mode posture, pill, readiness, and allowed next steps (callers cannot widen permissions) |
| `GET /v1/cloak/private-pay/capabilities`, `POST /v1/cloak/private-pay/propose` | App key | **404 (not implemented)** | Yes (host only, 64 KiB cap) [C12:727-728] | Propose-only host Touch-ID/Hello shielded-pay reservation |

Hard request bounds and wire rules:
- **Content-Type:** `application/json` required on all LLM/embedding/decision POSTs (`415 unsupported_media_type`) [C10:26-29; C12:775-778].
- **HTTP & body caps:** `8 MiB` max LLM/embedding body (`413 request_too_large`); macOS Swift also enforces `16 KiB` max HTTP header block (`431`), HTTP/1.1 only (`505`), no duplicate singleton headers (`400`), and required `Content-Length` or chunked transfer (`411`) [C8:10-67,132; C12:46,907,1147]. Rust enforces tighter caps on `/v1/decisions`, `/v1/systemone`, `/v1/context/drafts`, `/v1/context/mcp` (`512 KiB`), `/v1/context/search` (`256 KiB`), and `/v1/cloak/private-pay/propose` (`64 KiB`) [C12:949,1033,1045,1085,1114].
- **Chat payload caps:** `model` ≤ 256 UTF-8 bytes; `messages` non-empty and ≤ 4,096; `roles` strictly in `{system, developer, user, assistant, tool, function}`; `n` omitted, `null`, or `1`; **`store: true` rejected (`400`)**; `image_url` must start with `data:` (no remote URLs); `file` must supply `file_data` and omit `file_id`; rewritten transcript ≤ `8 MiB` [C10:22-104,183; C14:15-115,164-166].
- **Per-user-message cap (critical):** Any single `role == "user"` message longer than **`10,000` characters** is rejected with **`413 input_too_long`** across **all routes** (including `Local ($0)` and `NEAR`) [C10:102-103; C11:56-58; C14:112-113,194-198].
- **Streaming SSE (`stream: true`):**
  - **macOS Swift:** always **buffered SSE** on `/v1/messages`, `/v1/responses`, and `/v1/chat/completions` so alias restoration and `SpendLedger` settlement finish atomically before emitting SSE events [C7:1128-1136].
  - **Rust `cloak-door`:** **true incremental SSE** on `POST /v1/chat/completions` for 8 routes (`Local`, `PrimeInference`, `OpenRouter`, `Engy`, `DeepInfra`, `AkashMl`, `Chutes`, `OrbioGateway`), restoring aliases live in prose while buffering `ToolCallDelta` frames and never rehydrating aliases inside tool arguments; **buffered SSE** on all other routes and on all `/v1/messages` and `/v1/responses` calls [C12:1443-1516; C15:41-168].
  - **`OrbioIncognito`:** rejects `stream: true` with `422 capability_unsupported` on all OSes [C7:862-864; C12:1436-1442].
- **Cloak-specific headers:**
  - Request headers: `X-Cloak-Session-Id` (≤128 ASCII chars, scopes `RedactionMap` up to 64 LRU sessions per app), `X-Cloak-Task-Id` (Taskmarket margin enforcement), `X-Cloak-Health-Check: 1` (zero-usage `/v1/models` probe), `X-Cloak-Route` (`local`, `economy`, `auto-economy`), `X-Cloak-Retry-Count`, `X-Cloak-Local-Retry`, `X-Cloak-Lean`, `X-Cloak-Thinking-Budget`, `X-Cloak-Repetition-Guard` (Rust), `X-Cloak-Purpose` (macOS Context API) [C7:436-458,661,823; C12:177-191,892,1293].
  - Response headers: `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, optional **`X-Cloak-Privacy-Mode: degraded-regex-only`** (response-only!), `X-Cloak-Prompt-Cache-Hit-Pct`, `X-Cloak-Economy-Decision`, `X-Cloak-Economy-Reason` [C7:1133-1136; C12:876-883,1563-1659].

**Watch out**
- Tempting: paste a large source file or git diff (>10,000 chars) into a single `user` message and expect `Local ($0)` to accept it. `Asked.read` enforces the 10,000-character user-message cap on every route (`413 input_too_long`); pass large context in `tool` / `system` messages or chunk across messages [C10:102-103; C14:112-113].
- Tempting: send `POST /v1/chat/completions` with a Claude alias like `claude-sonnet-4-6` on `tempo` or `zkapi` when the catalog expects a provider-qualified ID (`anthropic/claude-sonnet-4-6`). OpenAI `/v1/chat/completions` returns `404 model_not_found` on `tempo`/`zkapi`; query `GET /v1/models` first, or use `/v1/messages` which auto-maps unknown Claude aliases [C7:790-795; C12:535-536].
- Tempting: probe `GET /healthz` on macOS. Only Rust `cloak-door` exposes unauthenticated `/healthz`; macOS returns `401` unauthenticated (auth runs before route dispatch) and `404` authenticated. Use `GET /v1/models` with `X-Cloak-Health-Check: 1` for cross-OS gateway checks [C7:643-644,718-721; C12:885-892].

### 5.2 Wiring the 14 coding agents and IDEs
**For:** coding agents

**Understand**
Both macOS Swift (`CloakFFI`) and Rust/Windows/Linux share the exact same 14-tool `AgentAutoWirer` in `core/crates/cloak-core/src/agents.rs` [C16:12-88,241-525]. Wiring saves reversible `0600` backups in `~/.cloak/agent-backups/` (or `<data_dir>/agent-backups` in Windows Tauri) and preserves backups on disconnect (except `hermes`, which removes its profile backup on unwire) [C16:275,348; C72:248].

**Build**
All 14 supported tools (`cloak agents detect|wire|unwire` in Rust CLI; **Settings -> Connected Apps** in macOS/Windows/Linux UI) [C16:12-525; C37:74,837-897; C72:146-248]:

| Tool ID | Wiring Mode & LLM Config Path | Key Env Vars / Wire Details | Context MCP (`cloak-context`) |
| :--- | :--- | :--- | :--- |
| `claude-code` | Native: `~/.claude/settings.json` (`env.*`) | `ANTHROPIC_BASE_URL`, `ANTHROPIC_API_KEY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` | `~/.claude.json` (HTTP) |
| `antigravity` | EnvProfile: `~/.cloak/agents/antigravity.{env,fish,ps1,cmd}` | `OPENAI_BASE_URL`, `OPENAI_API_KEY`, `ANTHROPIC_BASE_URL`, `ANTHROPIC_API_KEY` | `~/.gemini/config/mcp_config.json` (HTTP) |
| `opencode` | Native: `~/.config/opencode/opencode.json` | `provider.cloak` (`@ai-sdk/openai-compatible`) | Same file (`mcp.cloak-context`, `remote`) |
| `goose` | Native: `~/.config/goose/config.yaml` (Win: `%APPDATA%\Block\goose\config\config.yaml`) | `GOOSE_PROVIDER=openai`, `OPENAI_HOST`, `OPENAI_BASE_PATH=v1/chat/completions`, `OPENAI_API_KEY` | Same file (`cloak mcp-bridge` stdio) |
| `grok-build` *(+ Cursor)* | EnvProfile: `~/.cloak/agents/grok-build.{env,fish,ps1,cmd}` | `OPENAI_BASE_URL`, `OPENAI_API_KEY`, `XAI_API_BASE`, `XAI_API_KEY` | `~/.cursor/mcp.json` (HTTP) |
| `codex` | Native + Env: `~/.codex/config.toml` + `codex.*` | `[model_providers.cloak]`, **`wire_api = "responses"`**, `env_key = "CLOAK_CODEX_API_KEY"` | Same file (`[mcp_servers.cloak_context]`) |
| `pi` | Native: `~/.pi/agent/models.json` | `providers.cloak` (`api: "openai-completions"`) | `~/.pi/agent/mcp.json` (HTTP) |
| `prime-agent` | Native: `~/.prime/agent/models.json` | `supportsStore: false`, `sendSessionAffinityHeaders: false` | `~/.prime/agent/mcp.json` (HTTP) |
| `fx` | Native + Env: `~/.fx/settings.json` + `fx.*` | `CLOAK_FX_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_API_KEY` | Fallback `~/.cloak/agents/fx-mcp.json` |
| `hermes` | Native + Plugin + Env: `~/.hermes/config.yaml` + `plugins/model-providers/cloak/` | `X-Cloak-Session-Id` affinity, `$0` local `auxiliary` (`cloak-local-only`) [C72:162-248] | Same `config.yaml` (`mcp_servers.cloak-context`) |
| `aider` | EnvProfile: `~/.cloak/agents/aider.{env,fish,ps1,cmd}` | `OPENAI_API_BASE`, `OPENAI_BASE_URL`, `OPENAI_API_KEY` | Fallback `~/.cloak/agents/aider-mcp.json` |
| `cline` | EnvProfile: `~/.cloak/agents/cline.{env,fish,ps1,cmd}` | OpenAI + Anthropic base URL & API key vars | `~/.cline/mcp_settings.json` (HTTP) |
| `continue` | EnvProfile: `~/.cloak/agents/continue.{env,fish,ps1,cmd}` | `OPENAI_BASE_URL`, `OPENAI_API_KEY` | `~/.continue/config.yaml` (`cloak mcp-bridge`) |
| `zed` | EnvProfile: `~/.cloak/agents/zed.{env,fish,ps1,cmd}` | OpenAI + Anthropic base URL & API key vars | `~/.config/zed/settings.json` (`cloak mcp-bridge`) |

**Rules**
- Always include `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` when wiring Claude Code.
  - Why: it disables background telemetry, update checks, and error-reporting pings to Anthropic so traffic stays routed to `127.0.0.1:8742` [D2:85; C16:524-525].
- If the user has an existing `claude.ai` OAuth login in Claude Code, use `ANTHROPIC_AUTH_TOKEN=cloak-...` (instead of `ANTHROPIC_API_KEY`) when launching Claude Code manually.
  - Why: `ANTHROPIC_API_KEY` can collide with a saved `claude.ai` OAuth session, whereas `ANTHROPIC_AUTH_TOKEN` forces `Authorization: Bearer` straight to Cloak Incognito (note `AgentAutoWirer` writes `ANTHROPIC_API_KEY` by default) [D2:76-82; C16:524-525].
- Never hardcode a `cloak-<64 hex>` key in tracked repository files; prompt the user to paste their one-time key into an untracked env file or Cloak's 1-click wirer [D2:34,200-204].
  - Why: Cloak displays a key only once and stores only its SHA-256 hash; leaking a key into git requires immediate revocation and rotation.

**Platform gaps**
- On Windows with WSL2, Cloak probes WSL2 coding tools via `wsl.exe` separately and flags them for manual gateway setup rather than silently rewriting Linux-side dotfiles across the VM boundary [C6:64; C16:241-325].
- For `goose`, `continue`, and `zed`, Context MCP wiring relies on `cloak mcp-bridge`, which ships across all 3 OSes in `0.11.5-1517` (`app/Sources/cloak/MCPBridgeCommand.swift` on macOS and Rust `cloak-cli` on Windows/Linux; older macOS `<= 0.11.4` builds lacked `mcp-bridge`) (§6.5, §8.1) [C16:411-422; C37:72; B57].

**Test**
Verify any newly wired client with zero token spend before running a prompt:
```bash
curl -fsS http://127.0.0.1:8742/v1/models \
  -H "Authorization: Bearer $CLOAK_KEY" \
  -H "X-Cloak-Health-Check: 1"
```
Confirm HTTP 200 and non-empty `data[].id`, then optionally test `/v1/messages/count_tokens` (on-device, zero network) [C7:661,722; C12:892,903].

### 5.3 Error codes and recovery
**For:** coding agents, autonomous/headless

**Understand**
- OpenAI/default routes return `{"error":{"message":"...","type":"<code>","code":"<code>","param":null}}` [C11:20-44; C13:109-138].
- **Critical `/v1/messages` caveat:** Anthropic wire endpoints map errors to coarse Anthropic `type` strings (`authentication_error`, `permission_error`, `not_found_error`, `request_too_large`, `rate_limit_error`, `api_error`, `invalid_request_error`) and **drop Cloak's granular machine `code`** (`security_profile_blocked`, `secret_blocked`, `neural_pii_unavailable`, `spend_ledger_corrupted`, `budget_limit_exceeded`) [C11:27-40; C13:110-127]. Inspect both HTTP status and `error.message` on `/v1/messages`.

**Build**
High-frequency error codes and exact recovery steps:
- `400 secret_blocked` / `secret_detected`: Private Data Mask matched a credential in outbound JSON or `/v1/context/drafts` [C7:735,844; C12:1185; C48:181]. Remove the secret (or run `cloak scrub --check` to locate exact lines without printing values); on macOS cloud rails, the user can choose **Block**, **Scrub & Send**, or **Reroute Local** in the Tripwire HUD (8s timeout) [C7:108-115,846-858].
- `400 invalid_request` / `malibu_unsupported_n`: check `store: true` (remove), `n > 1` (set `1`; Malibu explicitly returns `malibu_unsupported_n`), remote image URLs (use `data:` URI), `file_id` (use `file_data`), or duplicate singleton headers on macOS [C8:16-38; C10:34-100; B9].
- `401 invalid_api_key`: key missing, revoked, or wrong header; regenerate/rewire in **Settings -> Connected Apps** [C7:636-659; C13:43].
- `402 budget_limit_exceeded` / `task_margin_budget_exhausted` / `insufficient_funds`: global/per-app spend cap, Taskmarket margin cap, or provider balance depleted (§7.2). Report the exact limit to the user; never retry in a loop [C7:969,1009; C12:1330,1416; C22:71-73].
- `403 security_profile_blocked` / `private_cloud_off` / `offline_session_active` / `offline_session_enforced`: route or egress forbidden by active Security Profile, app `localOnly` switch, or Strict Offline Session (§3.3). Switch to `local` or ask the user whether to adjust Settings [C7:597-598,697; C12:1164,1426; C47; C48; B1].
- `403 browser_origin_denied`: client sent `Origin` or `Sec-Fetch-Site: cross-site`; strip browser CORS headers from non-browser HTTP clients [C11:47; C12:760-765].
- `403 remote_mcp_scope_violation` / `remote_mcp_tool_forbidden`: `cloak-rmcp-*` token called an LLM/non-MCP endpoint or a local-only MCP tool (Local AI, Regents, 5 mutating/exec Notebook tools, `cloak_pack_rehearse_handoff`, or `cloak_malibu_*`) (§6.5, §6.6) [C7:629; C12:809; C47; B1; B2; B9].
- `403 permission_denied` / `permission_forbidden` / `permission_budget_exhausted` / `handoff_secret_detected`: Context API scope not granted, hard-blocked (`read_financial_info`, `external_publication`, or `origin/beta` `modify_security_posture`), temporary budget spent, or read-time `PrivacyShield` blocked a secret in a handoff pack (§6.5, §6.6) [C48:89; C50:296-324; B2].
- `404 model_not_found`: unknown model on `tempo`/`zkapi` via `/v1/chat/completions`; fetch `GET /v1/models` and pass an exact ID [C7:792-794; C12:535-536].
- `409 policy_epoch_drift` / `handoff_tampered_or_stale` *(Beta)*: D1–D6 posture changed after a Personal Agent Home proposal was created (atomically transitioned `Pending -> Stale`), or live `O_NOFOLLOW` SHA-256 verification failed on a handoff pack (§6.6) [B2].
- `413 request_too_large` / `input_too_long`: HTTP body > `8 MiB` or a single `user` message > `10,000` characters; shrink or move large blobs out of the `user` message [C8:67,132; C10:102-103; C14:195].
- `422 capability_unsupported`: streaming/tools/vision/multi-role sent to `orbio_incognito`; switch rails (never silently downgraded) [C7:863; C12:1439; C26:25-45].
- `429 malibu_quota_exhausted` *(Beta)*: Malibu pre-beta credit/rate quota exhausted; surface cleanly without retrying in a tight loop [B9].
- `501 chutes_e2ee_not_configured` / `upstream_crypto_spec_required`: `chutes_e2ee_enabled` toggled on (Chutes E2EE is blocked until live ML-KEM negotiation exists), or Bio/Molecule `UnverifiedProtocolEnvelope` hit a missing upstream cryptographic spec (§4.1, §9.4) [C27:59-68; C85].
- `502 attestation_failed` / `phala_receipt_failed` / `rewrite_failed` / `venice_other_model`: hardware attestation, receipt check, local rewriter, or Venice tier integrity blocked the turn — treat as a genuine safety halt, do not bypass [C11:64,77,91; C24:1-90; D7:336-453].
- `503 connected_apps_paused` / `app_paused` / `cloak_stopped`: user paused Cloak or this app; wait for user to resume [C7:585,596,657; C12:456-458].
- `503 neural_pii_unavailable`: `NewmeanPII` enabled with `block` policy while model is unloaded or errored (also triggers on Rust `DoorRoute::Local` due to a known Rust gap — §6.1) [C12:1263-1284; C20:28-150].
- `503 spend_ledger_corrupted`: corrupt `spend-receipts.json` / `spend-ledger.json` quarantined safely; user must explicitly inspect backup and reset ledger in UI (§7.2) [C22:147-155,319-323].

---

## 6. Privacy Shield, Secret Scrubbing, MCP Firewall & Local Context API

### 6.1 Private Data Mask, reversible aliases, `NewmeanPII`, and local prompt rewriter
**For:** all agents

**Understand**
Cloak applies three distinct local protection layers with non-overlapping jobs [C4:192-210; C19:200-341; D1:113-117]:
1. **Private Data Mask (formerly Secret Tripwire):** Strips invisible Unicode smuggling characters (`U+00AD`, `U+200B..200F`, `U+202A..202E`, `U+FEFF`, tag blocks) and streams JSON to catch duplicate keys and object keys (skipping only valid base64 media data URIs) [C19:200-226,592-632]. Detects PEM private keys (full & truncated), AWS/Anthropic/OpenAI/GitHub/Stripe/Slack keys, JWTs, Bearer tokens (ignoring `cloak-<64 hex>` keys), wallet private keys, Zcash spending/viewing keys, shielded wallet secrets, 12–24 word BIP-39 seeds, and 16 `.env` secret key patterns [C19:324-341,552-586].
2. **Reversible Alias Masking (`RedactionMap`) + opt-in `NewmeanPII`:**
   - Masks structured patterns (`PATH`, `EMAIL`, `ETH`, `ENS`, non-loopback `IP`; Rust also masks `SHIELDED_ADDR` `0zk1`/`u1`/`zs1` and `NOTE_REF`) plus custom Private/Project Terms (`[ENTITY_N]`) across message contents, tool arguments, tool descriptions, system prompts, and reasoning [C19:47-56,120-132].
   - **Critical invariant — `tool_calls` non-rehydration:** When replies return, Cloak restores aliases **only** in human-facing prose (`content`, `reasoning_content`, `reasoning`) and **structurally NEVER rehydrates aliases inside `tool_calls` or `function_call` arguments** (both buffered and Rust incremental SSE) [C15:84-105; C19:302-318].
   - **On-device `NewmeanPII`** (opt-in, 12.1 MB, SHA-256 verified, 9 entity alias kinds, 70-term developer allowlist): **blocks on error by default (`503 neural_pii_unavailable`)** when unloaded or errored; if the user explicitly opts into **Use basic checks** (`allow_degraded_regex_only`), Cloak falls back to regex + Private Terms and emits the HTTP **response** header `X-Cloak-Privacy-Mode: degraded-regex-only` [C7:1136; C12:1658; C19:652-657; C20:28-150].
3. **Local Prompt Rewriter (`Qwen 3.5 9B`, 5.69 GB GGUF on `llama.cpp`):** Paraphrases writing style on `role == "user"` text before egress on cloud rails **other than** `local`, `near`, `orbio_incognito`, and `opengradient_private`; blocks the send if rewriting errors [C4:208; C7:873-874; C17:138-140]. **Preserves code, identifiers, paths, URLs, numbers, and exact quotations verbatim** — it is an anti-stylometry layer, NOT a secret/PII redactor [D1:115,124].

**Rules**
- Never treat an un-rehydrated `[EMAIL_1]` or `[PATH_1]` inside a model's `tool_calls` arguments as a bug or try to disable alias masking to "fix" it.
  - Why: blocking alias restoration inside `tool_calls` prevents prompt-injected models from exfiltrating masked user PII via shell or HTTP tool calls [C15:84-105; C19:302-318].
- Never pass `X-Cloak-Privacy-Mode` as a client request header; read it only from HTTP responses to detect degraded regex-only operation [C7:1136; D2:99].
  - Why: Cloak emits `X-Cloak-Privacy-Mode: degraded-regex-only` on responses when `NewmeanPII` degrades; clients cannot set it.

**Platform gaps**
- macOS Swift skips `NewmeanPII` on `DoorRoute::Local` so local chat never blocks on cloud PII availability; **Rust `cloak-door` currently does NOT skip `NewmeanPII` on `DoorRoute::Local`**, so enabling `neural_pii: true` + `block` without the model downloaded returns `503 neural_pii_unavailable` even on `$0` local requests on Windows/Linux [C7:909; C12:1263-1274].
- On macOS, a cloud Secret Tripwire hit pops an interactive HUD (**Block**, **Scrub & Send**, **Reroute Local**); in Rust `cloak-door`, it immediately returns `400 secret_blocked` [C7:846-858; C12:1178-1187].

### 6.2 Decision graph: choosing a tool, context, or secret-protection boundary
**For:** all agents, MCP/tool integrators

How to use it:
- Walk this graph whenever an agent needs to wrap a tool server, read/write local user context, scan files/diffs, use 1Password or SSH keys, or isolate shell execution.
- Start at [What crosses the boundary?](#graphnode-what-crosses-the-boundary), read every `Info:` bullet, choose the matching branch, and follow `GoTo` to a leaf.

For every boundary:
- Never echo raw secrets in tool responses, audit logs, or chat output; Cloak's `scrub`, `mcp-proxy`, `remote_mcp`, and `secrets_broker` audit logs are structurally secret-free [C39:168-180; C47:132-142; C51:13-17; C52:420-434].

The graph:

#### GraphNode: What crosses the boundary?
- Question (cases, first match): What capability or data is crossing between the agent and the host/tools?
  - Info: Why ask: Cloak has six separate protective mechanisms for MCP tools, local context, git/file scanning, 1Password/SSH credentials, and shell isolation — picking the wrong one leaves an unguarded path or fails on the wrong OS.
  - Case (third-party stdio mcp): Wrapping an external or untrusted local stdio MCP server so it cannot leak secrets, run mutating tools, or inject prompts: use **`cloak mcp-proxy`** (§6.4) [C39:48-162].
    - Info: Support: Ships on macOS (Swift `cloak`), Windows 11 (`cloak.exe`), and Linux (`/usr/bin/cloak`); Rust drains oversized >8 MiB lines cleanly while Swift has a framing caveat (§6.4) [C37:649-785; C77:118-134]
    - Info: Trodden: well trodden (`--read-only`, `--allow-tools`, `--deny-tools`, `--mask-entities`, `--print-config`, `mcp-audit.jsonl`)
    - Info: Leaks: Blocks secrets outbound (`-32001`), scrubs secrets inbound (`-32003`), blocks semantic exfiltration and indirect prompt injection (`-32004`) [C39:297-556].
  - Case (local user context): Reading the user's AI Profile, `USER.md`/`MEMORY.md`, Projects, Approved Library RAG, unified `app_platform` domains (Taskmarket, Science, Notebooks, Arkhai, Pearl, IMD, Malibu), Personal Agent Home handoff packs (`cloak_pack_*`), or saving drafts: GoTo [Where is the calling agent running?](#graphnode-where-is-the-calling-agent-running).
  - Case (files or git diff): Scanning stdin, files, or staged Git diffs for leaked secrets (or adding a pre-commit check): use **`cloak scrub`** (§6.3) [C51:51-184].
    - Info: Support: Ships on macOS, Windows 11, and Linux with identical Rust `ScrubEngine` core [C37:584-643; C51:51-184]
    - Info: Trodden: well trodden (`--check`, `--staged`, `--install-hook`, exit `2` on secret hit, zero raw secret echo)
    - Info: Leaks: Runs 100% locally with zero network egress.
  - Case (1password or ssh): Reading 1Password secrets (`op://...`), signing Git commits, or opening timed hostbound SSH sessions from a local or remote agent: use the **Secrets & SSH Broker** (`op-remote`, `git-ssh-sign`, reverse tunnel) (§7.1) [C52; C53].
    - Info: Support: Ships on macOS (Touch ID), Windows 11 (Windows Hello + Win32 `AF_UNIX`), and Linux (`SO_PEERCRED` + Polkit; `.deb`/`.rpm` preferred over AppImage) [C46:100-158; C52:532-577; C53:165-393]
    - Info: Trodden: well trodden (strict `policy.json` validation, hostbound SSH 8.9+, dual-clock expiry, zero agent key custody)
    - Info: Leaks: Only explicitly approved `op://` values or single hostbound signatures cross to the requester after owner biometric confirmation.
  - Case (untrusted shell sandbox): Running autonomous shell/file coding tools (`bash`, `read`, `edit`, `write`) in a throwaway sandbox with zero host filesystem access and Tor-only egress: GoTo [Shell sandbox OS availability](#graphnode-shell-sandbox-os-availability).
  - Case (else): Signing authenticated requests to Regents services (`regents.sh`) as a distinct agent identity without raw-byte signing: use **`cloak siwa`** (§9.2) [C54:165-333].
    - Info: Support: Rust `cloak-cli` on Windows/Linux (CLI runs direct HTTPS); desktop UI/FFI pairing on all 3 OSes (blocks if Tor is stopped) [C37:1802-1981; C69:209-229]
    - Info: Trodden: thin (6 typed `SiwaServiceAction`s, atomic `SiwaActionGrant`, offline secp256k1 keygen; no Swift CLI yet)
    - Info: Leaks: Service identity is kept separate from inference traffic; pairing requires `privateCloud` [C54:1115-1127].

#### GraphNode: Where is the calling agent running?
- Question (cases): Is the agent running on the same host (`127.0.0.1`), on a remote server/container, or inside Cloak's Sealed VM?
  - Info: Why ask: Guest VM callers are hard-blocked from `/v1/context/*`, and remote callers require a scoped `cloak-rmcp-*` lease (`privateCloud` only — blocked in `localOnly`, `anonCloud`, and `Strict Offline Session`) with per-domain `RemoteMcpLeaseOptions.domain_grants` and forced response scrubbing (§6.5, §6.6) [C7:704; C12:729; C47:11-142; B1; B2].
  - Case (same host): Connect to **`/v1/context/mcp`** (Streamable HTTP MCP) or `/v1/context/*` REST using a standard `cloak-*` app key (or `cloak mcp-bridge` for stdio-only clients across macOS, Windows, and Linux), gated by `PermissionCenter` and `PolicyEpoch` / `cloak_pack_*` LocalOnly handoffs (§6.5, §6.6) [C48:52-76; C49:209-357; C50:19-46; B1; B2; B57].
    - Info: Support: Ships on macOS, Windows 11, and Linux (`cloak mcp-bridge` ships on all 3 OSes in `0.11.5-1517`; note macOS vs. Rust schema differences in §6.5) [C37:72; C48; C49; B57]
    - Info: Trodden: well trodden (auto-wired as `cloak-context` for 12 of 14 coding agents)
    - Info: Leaks: Stays strictly on `127.0.0.1`; `read_financial_info`, `external_publication`, and (`origin/beta`) `modify_security_posture` are permanently hard-blocked (`403 permission_forbidden`) [C50:19-46; B2; B3].
  - Case (remote host): Issue a time-limited **`cloak-rmcp-*` Remote MCP lease** (5–480 min, 32 active lease cap, requires `privateCloud` — never `localOnly`, `anonCloud`, or Offline Session) and tunnel strictly to `/v1/context/mcp` over SSH reverse port forward (`ssh -R`) or `tailscale serve` (§6.5) [C47:11-142; B1].
    - Info: Support: Ships on macOS, Windows 11, and Linux (4 MiB bridge cap; no HTTP redirects) [C47:11-142; C48:239-246; C49:253]
    - Info: Trodden: thin (restricted to remote-safe Context, Taskmarket, Science, 7 Notebook read/propose, `cloak_pack_get`/`list_handoffs`, and Arkhai tools; blocks Local AI, Regents, 5 exec/mutating Notebook tools, `cloak_pack_rehearse_handoff`, and Malibu with `403 remote_mcp_tool_forbidden`; scrubs secrets from every response)
    - Info: Leaks: Approved local context traverses the encrypted SSH/Tailscale tunnel to the remote agent; host filesystem paths and local-only tools are blocked [C47:12-18,132-142; B1; B2; B9].
  - Case (sealed vm guest): **Not permitted.** The Sealed Linux VM (`Side::Guest`) has zero access to `/v1/context/*` or host Local Access (`401`/`404`) [C7:704; C12:729]. Pass only the specific task brief into the agent task; never bridge host files into the guest.
    - Info: Support: Enforced structurally on macOS and Windows Sealed VM [C7:704; C12:729]
    - Info: Trodden: well trodden (core host-vs-guest isolation boundary)

#### GraphNode: Shell sandbox OS availability
- Question (cases): Which OS hosts Cloak?
  - Info: Why ask: the NIC-less Sealed Linux VM Agent Box (`Pi` in `bubblewrap` + `torsocks`) ships completely on macOS, partially on Windows Hyper-V, and is not wired on Linux (§3.2, §9.1) [C60:185-299,442-448; C65:4-96].
  - Case (macos): Use Cloak's **Sealed Linux VM Agent Box** (`Pi` inside `bubblewrap` + `torsocks` + `cloak-session-guard.ts`, `vsock:8030` -> `vsock:8742`) via Chat's Agent toggle (requires Pack 1 `linux_vm` and `cloak start`) (§9.1) [C65:4-96; C66:1-299].
    - Info: Support: Full support on macOS (`Virtualization.framework`, ephemeral RAM, zero host FS, Tor-only egress) [C65:4-96]
    - Info: Trodden: well trodden on macOS (supports `zkapi`, `tempo`, and `venice`)
    - Info: Leaks: Zero host filesystem or Local Access exposure; web egress is forced through per-session `torsocks` circuits; prompts follow the selected cloud rail's leaks (§4.1).
  - Case (windows): Hyper-V Sealed VM supports `tempo` and `venice` agent tasks **only** when Windows 10/11 ≥19041 + `VirtualMachinePlatform` + `Hyper-V Administrators` are configured (`cloak hyperv check --json`; `zkapi` is unsupported) (§3.2, §9.1) [C5:510-514; C60:185-299].
    - Info: Support: Partial beta on Windows 11 (verify with `cloak hyperv check --json`) [C37:1186-1194; C60:281-295]
    - Info: Trodden: thin (depends on host Hyper-V permissions)
    - Info: Leaks: Same zero-NIC `AF_HYPERV` isolation as macOS once booted; `zkapi` unavailable.
  - Case (linux): Sealed VM launch is **not available on Linux yet** (`UnsupportedHardware`); run external coding agents inside Linux `bubblewrap`/container isolation routed through `127.0.0.1:8742` (`cloak serve`) + `cloak mcp-proxy` (§3.2, §8.2) [C61:140-141; C62:1-181].
    - Info: Support: Workaround only (no built-in Linux Sealed VM agent box yet) [C61:140-141]
    - Info: Trodden: thin

Leaves at a glance:
- `cloak mcp-proxy`: ships all 3 OSes; well trodden (note Swift oversized-line framing caveat).
- Local `/v1/context/mcp` + `PermissionCenter`: ships all 3 OSes (`cloak mcp-bridge` ships on all 3 OSes in `0.11.5-1517`); well trodden.
- Remote `cloak-rmcp-*` lease over SSH/Tailscale: ships all 3 OSes (`privateCloud` only); thin.
- Sealed VM guest -> Context API: structurally blocked on all OSes; well trodden.
- `cloak scrub`: ships all 3 OSes; well trodden.
- Secrets & SSH Broker (`op-remote`, `git-ssh-sign`): ships all 3 OSes (Linux `.deb`/`.rpm` over AppImage); well trodden.
- Sealed Linux VM Agent Box (`Pi`): full on macOS (well trodden), partial Hyper-V on Windows (thin), unavailable on Linux.
- `cloak siwa`: Rust CLI + desktop UI/FFI; thin.

### 6.3 `cloak scrub` and Git pre-commit hooks
**For:** all agents

**Understand**
- `cloak scrub` shares the exact Rust `ScrubEngine` across macOS (`CloakFFI`) and Windows/Linux (`cloak-cli`), never echoing raw secret values in stdout, stderr, or `--json` (`ScrubSecretHit` records only `{file, line, kinds}`); `SM-25` adds `ScrubEngine::scrub_text_with_options` for PII-only scrubbing in local session/training imports [C37:584-643; C51:13-17,51-184].
- Binary files (any NUL byte in the first 8,192 bytes) are automatically skipped [C37:614].

**Build**
```bash
# Scrub stdin or files (adds reversible entity masking with --mask-entities)
cat notes.txt | cloak scrub --mask-entities --private-term "ProjectOrion"

# Strict secret check on files (exit 0 clean, exit 2 secret hit, exit 1 I/O error)
cloak scrub --check src/ config.yaml --json

# Scan staged Git additions (handles multi-line PEM blocks across hunk additions)
cloak scrub --staged --json

# Install idempotent managed pre-commit hook (.git/hooks/pre-commit, runs cloak scrub --staged || exit 2)
cloak scrub --install-hook
```

**Watch out**
- Precedence if multiple mode flags are passed is `--install-hook` -> `--staged` -> `--check` -> default scrub [C37:584-643].
- `ScrubEngine::uninstall_git_pre_commit_hook` exists in Rust core but is not exposed as a CLI flag; remove the `# >>> cloak-scrub-hook >>>` block from `.git/hooks/pre-commit` manually to uninstall [C51:168-184].

### 6.4 `cloak mcp-proxy` (stdio MCP Firewall)
**For:** MCP/tool integrators, coding agents

**Understand**
- `cloak mcp-proxy` transparently wraps any newline-delimited JSON-RPC 2.0 stdio MCP server behind Cloak's tool policy, secret scanner, semantic firewall, and optional entity masking [C39:48-162; C37:649-785].
- **Tool policy precedence:** `--deny-tools` > `--allow-tools` > `--read-only` (empty tool names are rejected). `--read-only` splits camelCase/snake_case/kebab-case/delimited tool names and blocks 96 mutating tokens (`write`, `delete`, `exec`, `run`, `bash`, `transfer`, `sign`, `click`, `navigate`, `upload`, `deploy`, etc.) [C39:78-162].
- **Semantic firewall (enabled by default) & P1 batch drain:** Outbound `tools/call` blocks covert exfiltration (`~/.ssh`/`.env`/`cloakvault` + `curl`/`wget`/`http://`, score ≥ 0.85) regardless of `--read-only`, and blocks destructive args (`rm -rf`, `drop table`, `| bash`) under `--read-only`; inbound responses are scanned for indirect prompt injection (`ignore previous instructions`, `<|im_start|>system`, `send all secrets to`), and `MCPFirewallEngine` drains and validates JSON-RPC batch arrays without bypassing per-message checks [C39:48-76,379-387,537-556].
- **JSON-RPC 2.0 error codes:** `-32001` (outbound secret blocked), `-32002` (tool policy denied), `-32003` (inbound unredactable secret blocked), `-32004` (semantic exfiltration or inbound prompt injection), `-32603` (internal blocking error); notifications without a non-null `id` and oversized frames (`> 8 MiB`) are dropped [C39:220-332,400-556].
- **Audit log:** Owner-only `0600` JSONL at `<data_dir>/mcp-audit.jsonl` (macOS: `~/Library/Application Support/Regents Cloak/mcp-audit.jsonl`), logging only `{timestamp, serverName, direction, method, toolName, verdict, secretKinds, redactionCount, payloadSHA256Prefix, durationMicros}` [C39:168-180,627-642].

**Build**
```bash
# Print drop-in mcpServers JSON config without spawning the child server
cloak mcp-proxy --read-only --mask-entities --server-name postgres --print-config -- npx -y @modelcontextprotocol/server-postgres

# Live wrapped stdio proxy
cloak mcp-proxy --read-only --deny-tools delete_file,exec --private-term "AcmeCorp" -- <mcp-server-cmd> [args...]
```

**Platform gaps**
- **Oversized-frame divergence:** Rust `cloak-cli` drains lines exceeding `8 MiB` through `\n` (`read_bounded_line`) and audits `drop_oversized` with zero frame-splitting risk [C37:822-835,1509-1560]. macOS Swift `MCPProxyCommand.swift` clears its buffer at `8 MiB + 1 KiB` without draining to `\n`, so avoid passing >8 MiB single-line payloads through macOS `cloak mcp-proxy` [C77:118-134].

### 6.5 Local Context API, `app_platform`, `cloak mcp-bridge`, `PermissionCenter`, and Remote MCP leases
**For:** MCP/tool integrators, coding agents, Work/wallet operators

**Understand**
- **`PermissionCenter` scopes** (`<data_dir>/permissions/{grants.json,audit.json}`, `0600`, corrupt stores quarantined safely) [C50:19-136]:
  - **5 grantable:** `read_library_files`, `read_ai_profile`, `read_memory`, `read_projects`, `write_drafts`.
  - **3 permanently hard-blocked (stripped on load, never grantable):** `read_financial_info`, `external_publication`, and `modify_security_posture` (`ANY /v1/context/{financial,publish,posture}` -> `403 permission_forbidden`, §6.6) [C48:73-76; C50:19-46; B2; B3].
  - **3 durations:** `once` (5 min, 1 use), `one_hour` (60 min), `until_revoked`, plus optional per-grant `inferenceBudgetMicroUSD` atomic holds [C50:48-77,342-346].
- **Unified `app_platform` layer & `reference/mcp-authz-matrix.v1.json` (`0.11.5-1517`):**
  - Exposes **6 FFI ops**: `app_platform.evaluate_egress`, `app_platform.guard_text`, `app_platform.domain_catalog`, `app_platform.mcp_tools`, `app_platform.mcp_call`, and `app_platform.pending_proposals` [B1].
  - **17 reviewed domains in `reference/mcp-authz-matrix.v1.json`:** `core_context`, `taskmarket`, `science_bio_mol`, `notebooks`, `local_ai`, `agent_home_packs`, `imd`, `arkhai`, `pearl`, `regents_work`, `malibu`, `yukon`, `poidh`, `darkbloom`, `model_swarm`, `antseed`, and `aztec_zkmoney` [B1; B7; B8; B9; B12; B24; B26; B32; B48; B53]. `mcp-authz-matrix.v1.json` enforces `remoteAllowedByDefault: false` across all 17 domains, explicitly listing default remote allowlists (`core_context` 5 + `taskmarket` 19) and requiring explicit review/grants before adding any new tool to Remote MCP leases [B32; B48; B53].
  - **`EgressTransport` strict blocking matrix:** `localOnly` is always allowed; `offlineSessionEnforced` blocks all non-local (`offline_session_active`); `LocalOnly` blocks all non-local (`local_only_profile`); `AnonCloud` blocks `p2pClearnetUdp` (`tor_required`) and `directPrivateCloudOnly` (`profile_blocked`), permitting `httpsTorCapable`/`torOnionRequired` only with a live Tor socket (`tor_not_running`/`invalid_tor_proxy`); `PrivateCloud` enforces Tor when `torOnionRequired` or `preferTor` [B1].
  - **`RemoteMcpLeaseOptions.domain_grants` (`"domainGrants"`, `BTreeMap<String, DomainGrant{read, propose}>`):** OR-merges legacy per-domain booleans (`taskmarket`, `science`, `notebooks`, `arkhai`) and gates newer registered remote-safe domains (`imd` read+propose; `pearl` & `poidh` read-only since `remote_propose_safe: false`); unknown or non-`remote_safe` domains (`local_ai`, `regents`, `malibu`, `yukon`, `darkbloom`) are ignored unconditionally [B1; B7; B9; B12; B24; B26; B48].
  - **Unified Cross-App Agent Proposals inbox (`app_platform.pending_proposals`):** Read-only scanner (`O_NOFOLLOW`, 4 MiB cap) classifying proposals via `PendingProposalStatus` (`Pending` | `Stale`) across local stores (Taskmarket journal, Science ops-journal, Notebooks proposed edits, LoRA jobs, Arkhai deals/proposals, Agent Home `proposals.json`, Yukon `state.json`, and IMD/Antseed proposals) [B1; B48].
- **Exact verified live MCP tool inventory on `POST /v1/context/mcp` (**129 live Rust tools** in `cloak-door` `tools/list` + macOS local-only `cloak_aztec_status` across **17 reviewed domains** on `0.11.5-1517`; zero fabrication):**

| Tool Prefix / Domain | Exact Count | Source Release | Remote MCP (`cloak-rmcp-*`) & Guardrail Posture |
| :--- | :--- | :--- | :--- |
| **Core Context** (`cloak_get_profile`, `cloak_search_library`, `cloak_get_memory`, `cloak_get_projects`, `cloak_write_draft`) | 5 | `0.11.5-1517` [C48; C49; B32] | Remote-safe (`allow_context_read` / `write_drafts`); `cloak_write_draft` rejects secrets (`400 secret_detected`) and never overwrites existing files |
| **Taskmarket** (`cloak_tm_*`) | 19 | `0.11.5-1517` [C48; C49; C67; B32] | Remote-safe (`allow_taskmarket_read` / `propose`); blocked (`403 taskmarket_disabled`) when off; blocks `wallet.seal`/`.env`/`.ssh`/`.cloakvault` |
| **Science (Bio & Molecule)** (`cloak_bio_*`, `cloak_mol_*`, `cloak_science_*`) | **20** | `0.11.5-1517` [C48; C49; C85; B48] | Remote-safe (`allow_bio_read` / `propose`); expanded with Bio research/launches/OpenLabs staging and Molecule lab/provenance/tokenization/upload proposals |
| **Notebooks (marimo)** (`cloak_notebook_*`) | **13** | `0.11.5-1517` [C48; C49; C87; B48] | Read/propose tools remote-safe (`allow_notebook_read` / `propose`); execution/mutation tools (`commit_cell_edits`, `run_cells`, `interrupt`, `add_dependency`, `attach_file`) remain **local-only** (`403 remote_mcp_tool_forbidden`) |
| **Local AI** (`cloak_models_matrix`, `cloak_models_adopt_scan`, `cloak_sessions_import_scrub`, `cloak_kv_cache_inspect`, `cloak_lora_plan_or_propose`, `cloak_speculative_check`, `cloak_routines_manage`) | 7 | `0.11.5-1517` [C48; C49; C88] | Enforces `PermissionCenter` scopes + `confine_local_model_path`; **local-only** (`403 remote_mcp_tool_forbidden`) |
| **Personal Agent Home** (`cloak_pack_get`, `cloak_pack_list_handoffs`, `cloak_pack_rehearse_handoff`) | 3 | `0.11.5-1517` [B2; B20; B53] | `get` & `list_handoffs` remote-safe when `allow_context_read` (re-verifies `O_NOFOLLOW` SHA-256 + `PrivacyShield`, blocked offline); **`rehearse_handoff` local-only** (`403 remote_mcp_tool_forbidden`), enforces `WriteDrafts` & binds proposal/approval to authenticated caller principal (§6.6) |
| **Arkhai SCM** (`cloak_arkhai_compare_quotes`, `fetch_live_listings`, `route_intent`, `propose_deal`, `verify_hardware`, `deal_status`) | **6** | `0.11.5-1517` [B8; B48] | Remote-safe (`allow_arkhai_read` / `propose` or `domain_grants["arkhai"]`); `live_broadcast` blocked under `UnpinnedLocalSimulation` (§9.4) |
| **Pearl Inference** (`cloak_pearl_status`, `list_models`, `validate_json`, `check_tool_call`, `audit_receipts`, `propose_run`) | 6 | `0.11.5-1517` [B7; B27; B48] | **5 read tools remote-safe** via `domain_grants["pearl"]`; **`cloak_pearl_propose_run` local-only** (`remote_propose_safe: false`); enforces `offlineSessionEnforced` 403 (§9.4) |
| **IMD** (`cloak_imd_status`, `list_workers`, `get_worker`, `list_activity`, `get_work_detail`, `draft_request`, `propose_request`, `reconcile_order`) | **8** | `0.11.5-1517` [B12; B48; B49] | Registered in `DOMAIN_REGISTRY` (`remote_safe: true`, `remote_propose_safe: true`); routes via Tor (`via_tor: true`); adds Phase 2C+2D paid checkout & order reconciliation (§9.4) |
| **Malibu** (`cloak_malibu_describe`, `cloak_malibu_host_status`) | 2 | `0.11.5-1517` [B9; B48] | **Local-only** (`remote_safe: false`, `remote_propose_safe: false`) (§9.4) |
| **Yukon** (`cloak_yukon_describe`, `preflight_scan`, `inspect_checkout`, `ledger`, `stage_candidate`, `propose_submission`) | **6** | `0.11.5-1517` [B24; B32; B48] | **Local-only** (`remote_safe: false`, `remoteAllowedByDefault: false`); adds Phase 2–3 frozen candidate staging & `ApprovalBindingV3` review (still 0 `cloak yukon` CLI subcommands; §9.4) |
| **POIDH** (`cloak_poidh_status`, `list_bounties`, `list_claims`, `verify_bounty`, `account_summary`, `pending_withdrawals`, `preflight_proof`, `propose_tx`) | **8** | `0.11.5-1517` [B26; B32; B48] | M2+ read + propose-only tools (`remoteAllowedByDefault: false`; `propose_tx` requires human confirmation in Cloak; §9.4) |
| **Darkbloom** (`cloak_darkbloom_status`, `hardware`, `models`, `earnings`, `autopilot`, `switch_model`) | **6** | `0.11.5-1517` [B43; B48] | **Local-only** (`WriteDrafts`-gated & owner-only `connection.json`; macOS 27+ Apple Silicon; §9.3) |
| **OpenFace / Model Swarm** (`cloak_swarm_status`, `search`, `inspect_sha256`, `dedupe_scan`, `export_hf_cache`, `propose_download`) | **6** | `0.11.5-1517` [B23; B43; B48] | Read + propose-only Swarm hub tools (`remoteAllowedByDefault: false`; `propose_download` requires human confirmation; §4.3) |
| **Antseed** (`cloak_antseed_health`, `market_search`, `propose_action`, `job_status`) | **4** | `0.11.5-1517` [B48; B51; B53] | Native Antseed Colony tools (`remoteAllowedByDefault: false`, `ApprovalBindingV3`; `cloak_antseed_propose_action` enforces `WriteDrafts` & caller-principal binding; §9.3) |
| **Zama (Sepolia)** (`cloak_zama_status`, `read_balance_status`, `list_activity`, `propose_payment`) | **4** | `0.11.5-1517` [B48; B50] | Public Sepolia preview tools (`CLOAK_ZAMA_MAINNET_AUDITED` locked OFF; `propose_payment` requires human approval; §10.1) |
| **Tacit / STARFISH & SEAL (Sepolia)** (`cloak_tacit_review`, `cloak_tacit_registry`, `cloak_starfish_verify_archive`, `cloak_seal_registry`, `cloak_seal_validate_address`, `cloak_seal_draft_review`) | **6** *(3 Tacit on macOS; 6 on Rust)* | `0.11.5-1517` [B10; B35; B48; B50] | **Local-only** (`allowed_tools.is_none()` — blocked on Remote MCP); offline read/verify/draft-review only with zero wallet access (`cloak_seal_*` inline in Rust `cloak-door`; §10.1) |
| **Aztec Private (`zk.money`)** (`cloak_aztec_status`) | **1** *(macOS local-only)* | `0.11.5-1517` [B50; B53] | Registered in `mcp-authz-matrix.v1.json` (`aztec_zkmoney`, `remoteAllowedByDefault: false`); **local-only** read-only Action Graph readiness & offline `wallet.zk.money` link/quote check with zero keys or decrypted balances (§10.1) |
| **Regents Work** (`cloak_regents_describe`, `cloak_regents_prepare`) | 2 *(domain)* | `0.11.5-1517` [C48; C49; C69; B48] | Stateless preview tools registered in `mcp-authz-matrix.v1.json` (`regents_work`, `remoteAllowedByDefault: false`; **local-only**) |
| **Cloak Local Benchmarks V1 (`cloak bench`)** | **0** | `0.11.5-1517` [B15] | **Zero MCP tools exist** — never invent `cloak_bench_*` MCP tool names (FFI/CLI only; §4.3, §9.4, §11.1) |

- **Remote MCP leases (`cloak-rmcp-<64 hex>`, hardened in `0.11.5`):** Stored hashed in `remote_mcp_leases.json`, **hard-blocked in `LocalOnly`, `AnonCloud` (Tor-only), and `Strict Offline Session`**, capped at **32 active leases**, TTL `5..480` min (default 60), **4 MiB** bridge response cap, **HTTP redirects disabled**, blocks host filesystem path arguments (`403 remote_host_path_forbidden`), and strictly secret-scrubs every outbound JSON response (blocking with JSON-RPC `-32003` `remote_mcp_redaction_failed` on both Swift and Rust if redaction fails or hits an unredactable secret pattern) [C47:11-142; C49:533-583; B57].
- **Local context stores** (Rust CLI manages directly via `cloak rag`, `cloak profile`, `cloak inbox`, `cloak permissions`):
  - **Local Folder RAG** (`local-rag.sqlite3`, SQLite FTS5 + int8 vector hybrid RRF, Obsidian YAML frontmatter & 1-hop `[[wikilinks]]`, refuses symlinks/reparse points, excludes dotfiles/`.env`/`.pem`/`.key`/`.cloakvault`) [C73:6-103,232-263].
  - **Portable AI Profile** (`profile/profile.json`, 5 categories: `about_me`, `how_i_work`, `my_projects`, `what_ive_learned`, `my_instructions`; imports scrubbed & held as `Pending` until approved) [C74:65-202].
  - **Private Inbox** (`private-inbox/items.json`, 64,000-char cap, hard-refuses `.env`/`.pem`/`.key`/`.p12`/`.pfx`/`.kdbx`/`.cloakvault`) [C75:42-120].

**Build**
Stdio bridge (all 3 OSes on `0.11.5-1517` — macOS Swift `MCPBridgeCommand.swift` & Windows/Linux Rust `cloak-cli`; caps lines at 4–5 MiB, refuses non-loopback URLs unless `--allow-remote-url` over `https://` in `PrivateCloud` while online, validates explicit `--config <path>` before loading, disables HTTP redirects) [C37:157-173,787-820; C47:143-159; B57]:
```bash
cloak mcp-bridge --port 8742 --api-key-env CLOAK_API_KEY [--config <path>] [--task <task-id>] [--grant <grant-id>]
```
Remote SSH tunnel for a `cloak-rmcp-*` lease [C47:101-106]:
```bash
ssh -N -o ExitOnForwardFailure=yes -R 127.0.0.1:8743:127.0.0.1:8742 <user>@<remote-host>
```

**Platform gaps**
- **macOS Swift vs. Rust Context API / MCP schema differences** — always inspect `GET /v1/context/capabilities` and `tools/list` rather than hardcoding schemas [C48:52-323; C49:52-357]:
  1. `notifications/initialized`: macOS returns `202 Accepted`; **Rust currently returns JSON-RPC `-32601` (Method not found)** [C48:262-263; C49:231-356]. Tolerate `-32601` on `notifications/initialized` in MCP clients talking to Rust `cloak-door`.
  2. `GET /v1/context/capabilities`: macOS uses `snake_case` (`active_grants`, `mcp_tools`); Rust uses `camelCase` (`grantableScopes`, `mcpTools`) [C48:92-112; C49:179-192].
  3. Tool/REST argument names: macOS uses `max_hits` (max 12) and `folder_name` (drafts ≤ 40k chars), returns `{project}` and `{items, markdown}`; Rust uses `limit` (max 20) and `destination`/`folderPath` (drafts ≤ 64k chars), returns `{projects}` and `{entries}` [C48:114-216; C49:52-177].
  4. `cloak mcp-bridge` ships across all 3 OSes on `0.11.5-1517` (`app/Sources/cloak/MCPBridgeCommand.swift` on macOS and Rust `cloak-cli` on Windows/Linux; macOS HTTP-capable MCP clients can also talk straight to `http://127.0.0.1:8742/v1/context/mcp`, while older macOS `<= 0.11.4` builds lacked `mcp-bridge`) [C37:72; B57].

**Watch out**
- On `0.11.5-1517` (`fb5a6bef4`), `all_domain_mcp_tool_definitions()` returns **118** domain tools, which combine in Rust `cloak-door` with 5 Core Context tools and 6 local-only inline Tacit/STARFISH & SEAL tools for **129 live Rust MCP tools** in `tools/list`, while macOS `LocalContextAPI.swift` exposes 5 Core Context + 118 domain + 3 Tacit/STARFISH + 1 local-only `cloak_aztec_status` (`127` local tools), and `mcp-authz-matrix.v1.json` governs all **17** reviewed domains [B1; B2; B9; B24; B26; B32; B48; B53; B58].
- Only the 2 stateless read-only Regents tools (`cloak_regents_describe`, `cloak_regents_prepare`) dispatch without a `PermissionCenter` prompt; all 7 Local AI tools enforce `PermissionCenter` scopes and `confine_local_model_path` [C48:291-302; C49:331-339; C88].

### 6.6 Personal Agent Home Stages 1-3 & Consolidation Roadmap (DTOs, PolicyEpoch, `cloak home`, `ApprovalBindingV3`)
**For:** MCP/tool integrators, coding agents, Work/wallet operators

**Understand**
Personal Agent Home Stages 1–3, **Cloak Agent v1**, and Consolidation Roadmap WP1–WP5 + Cycle 5.1 ship on **`0.11.5-1517`** alongside 50 Everystate TLA+ models (`233` configs) + 6 OpenShell Z3 checks [B2; B3; B20; B25; B29; B43; B47; B52; B55; B56; B58]:
- **Cloak Agent v1 (`0.11.5-1517`, macOS, Windows 11 & Linux):** Ships an isolated Nanocode Pi worker & unified `cloak-agent` helper (`Helpers/cloak-agent`, confined via macOS Seatbelt euid env, Linux Landlock/bubblewrap, and Windows `cloak_win_sandbox::spawn_in_appcontainer`), native `llama-worker` structured tool calling across all 10/10 built-in `.llama` models (`supportsTools: true`), `ApprovalBindingV3` exact-effect contract + Juniper Pottery sample, live `PolicyEpochStore::observe` sync, monotonic `(generation, revision)` snapshot ordering, and dedicated macOS SwiftUI + Tauri React Agent v1 tabs [B55; B56].
- **8 canonical `CloakControl` DTOs (`camelCase` JSON across Rust and Swift):**
  1. `AgentPrincipal` (`Principal`)
  2. `PolicySnapshot` (plus 17 flattened D1–D6 `PolicyDimensions` fields)
  3. `AgentResource` (`Resource`)
  4. `AgentGrant` (`Grant`)
  5. `OperationDescriptor`
  6. `WorkProposal` (`Proposal`)
  7. `DurableJob` (14 lifecycle states; `JobJournal` recovers interrupted `Running`/`StopRequested` jobs to `Reconciling` on restart)
  8. `ExecutionReceiptRecord` (Ed25519 signed via `job_record::sign_digest`, written `0600` to `<data_dir>/job-records/receipt-<id>.json`) [B2; B3].
- **3rd permanently hard-blocked scope (`modify_security_posture`):** Neither Swift nor Rust allows agents to alter D1–D6 security posture; `ANY /v1/context/posture` always returns `403 permission_forbidden` [B2; B3].
- **`PolicyEpochStore` (`<data_dir>/agent-home/policy-epoch.json`) & automatic drift invalidation:** Computes `posture_hash = sha256_prefixed_jcs(&dimensions)` and monotonically increments `policy_epoch` on any D1–D6 posture change (including toggling Paranoid Mode). `Proposal::verify_approval` (900-second TTL) checks persisted store drift, owner-only state, `policy_epoch`/`posture_hash`, `pack_sha256`, `proposal_hash`, and `content_sha256`; any epoch or posture change atomically transitions the proposal `Pending -> Stale` on disk and rejects approval with **`409 policy_epoch_drift`** [B2; B44].
- **LocalOnly two-agent handoff flow:**
  1. **Agent #1 (rehearse):** calls `cloak_pack_rehearse_handoff` (local-only, enforces `WriteDrafts`, binds `principalId` & `ApprovalBindingV3.approvingPrincipalId` to the authenticated caller app ID, and is hard-blocked on Remote MCP with `403 remote_mcp_tool_forbidden`) to stage a handoff pack [B2; B53].
  2. **Human (commit):** approves and commits the pack via `agent_home.handoff_commit` (`O_CREAT|O_EXCL|O_NOFOLLOW`, `0600`, producing an Ed25519 signed `ExecutionReceiptRecord`) or via Stage 3 `AgentHomeView` / Rust CLI `cloak home approve` [B2; B25].
  3. **Agent #2 (consume):** reads committed packs via `cloak_pack_get` and `cloak_pack_list_handoffs` (requires `ReadProjects`; allowed over Remote MCP when `allow_context_read` is granted). On every read, Cloak re-verifies the live `O_NOFOLLOW` SHA-256 digest (`409 handoff_tampered_or_stale` on tampering) and runs a read-time `PrivacyShield` secret scan (`403 handoff_secret_detected`) [B2].
- **Stage 3 (`AgentHomeView` & `cloak home`):** Provides end-to-end Proposals Inbox, staged handoffs, live `PolicyEpoch` sync, macOS `AgentHomeView`, Tauri IPC, and the **35th Rust CLI subcommand `cloak home`** (`status`, `packs`, `proposals [--all-domains]`, `draft <id>`, `approve <id> --proposal-hash <hash> --epoch <n>`, `deny <id> [--reason]`, `jobs`, `receipts [--limit]`) [B25].
- **Capability Manifest (`reference/capability-manifest.v1.json`, `0.11.5-1517`) — strict `"enforced"` vs. `"implemented"` honesty (11 tracked capabilities):**
  - **`statusTier: "enforced"`:** `memory_benchmark_live_gate` (`scripts/bench_memory.py` blocks on missing live PID sample and is behaviorally verified by `test_bench_memory.py`) [B29; B47].
  - **`statusTier: "implemented"` (built, wired, and unit-tested, awaiting signed-artifact or desktop-caller behavioral graduation — NEVER over-claim beyond the manifest):** `strict_offline_pauses_updates`, `authoritative_policy_hash`, **`exact_effect_approval_binding_v3` (`ApprovalBindingV3`)**, `universal_memory_governor`, `property_matched_route_failover`, **`bounded_observation_receipts_v2` (`ObservationReceiptV2` + `ObservationBounds`)**, `tuf_signed_attestation_pin_updates`, `local_server_discovery_read_only`, `model_artifact_clone_reuse`, and **`paranoid_local_first_consultation`** [B29; B44; B47].
  - Inspect live posture via Rust CLI **`cloak capabilities [--config <path>] [--json]`** (36th Rust CLI subcommand) [B29].

**Rules**
- Never retry a `409 policy_epoch_drift` or `409 handoff_tampered_or_stale` error blindly by re-submitting the old `proposal_hash`.
  - Why: Cloak intentionally invalidates stale proposals when the user's security posture changes or when a handoff file changes on disk; the agent must re-read the current `PolicySnapshot` and stage a fresh proposal [B2].
- Never attempt to call `cloak_pack_rehearse_handoff` or `ANY /v1/context/posture` over a `cloak-rmcp-*` Remote MCP lease.
  - Why: `cloak_pack_rehearse_handoff` is structurally local-only (`403 remote_mcp_tool_forbidden`), and `modify_security_posture` is permanently hard-blocked (`403 permission_forbidden`) [B2; B3].

---

## 7. Secrets & SSH Broker, Spend Guardrails, and Trust Receipts

### 7.1 Secrets & SSH Broker (`op-remote`, `git-ssh-sign`, reverse tunnels)
**For:** MCP/tool integrators, coding agents, autonomous/headless

**Understand**
- Adapted from `nearai/op-broker` (MIT), Cloak's Secrets & SSH Broker keeps 1Password credentials and SSH private keys on the user's host while letting local or remote-VM agents request scoped reads or signatures gated by OS owner authentication [C4:194; C52; C53].
- **State directory (`~/.local/share/op-broker/`, `0700` dir, `0600` files):** `policy.json` (strict validation: any malformed field zeroes out `allowed_vaults`, `ssh_keys`, and max approval minutes), `known_hosts` (pinned Ed25519 host keys), `audit.log` (secret-free JSONL, rotates at 10 MiB), `secrets.sock` (JSON-lines, 64 KiB max, 30s timeout), and `agent.sock` (SSH agent protocol, 256 KiB max) [C52:151-170,420-434; C53:165-198,582-597].
- **`secrets.sock` actions:** `ping` (no biometric prompt), `read` (1–20 `op://Vault/Item/field` refs against `allowed_vaults`, checks requester hangup before/after prompt), `ssh-request` (`1..=ssh_approval_max_minutes`, pinned `known_hosts` targets, dual-clock wall+monotonic expiry, excludes `git_signing_only` keys), and `ssh-done` (early revocation) [C52:205-303; C53:282-393].
- **`agent.sock` SSH protections:** filters keys to `policy.ssh_keys`; `git_signing_only` keys accept **only** `SSHSIG` namespace `"git"`; verifies OpenSSH 8.9+ `publickey-hostbound-v00@openssh.com` `(host_fingerprint, user)` against active timed approvals; clears cached scope whenever `session-bind@openssh.com` flags a forwarded agent hop [C52:328-370; C53:484-544].
- **Single-source FFI consolidation, profile gates & Offline-First Local PQC Audit (`0.11.5-1517`):** Client scripts (`op-remote`, `git-ssh-sign`) are served from one Rust source via `secrets_broker.client_scripts` (macOS `SecretsBroker.clientScripts() throws` fails loudly on empty rather than falling back to stale copies), macOS requester-hangup detection (`is_hung_up`) uses `MSG_PEEK | MSG_DONTWAIT`, and reverse SSH tunnels (`ssh -R` with `ExitOnForwardFailure=yes`, `ForwardAgent=no`, `ForwardX11=no`), remote client installs, and `ssh-keyscan` are hard-blocked and auto-stopped under **`localOnly`, `anonCloud`, and `Strict Offline Session`** [C52; C53]. Nested under **Local → Secrets & SSH**, Cloak also runs an **Offline-First Local Post-Quantum Audit** (`cloak-core::pqc_audit`, `reference/pqc-audit-catalog.v1.json`) inspecting OpenSSL, OpenSSH `KexAlgorithms`, runtime versions, and project manifests with zero network egress by default, plus opt-in `X25519MLKEM768` live TLS checks blocked under `Local only` and Strict Offline Session [B43; B45].

**Build**
Agents invoke the embedded client wrappers installed into `~/.local/bin/` (or pushed to a remote VM via Cloak's desktop UI; no `cloak` CLI subcommand manages the broker):
```bash
op-remote status
op-remote read "op://DevVault/StagingDB/password"
op-remote run -- <command>
op-remote ssh-request --minutes 15 --why "Deploy build" user@host
op-remote ssh-done <approval-id>
# Git signing: configure gpg.ssh.program to ~/.local/bin/git-ssh-sign
```

**Platform gaps**
- **macOS:** Touch ID / login password (`LAContext`); Unix `secrets.sock`/`agent.sock` (+ `~/.op-broker/` symlinks); upstream 1Password `~/Library/Group Containers/2BUA8C4S2C.com.1password/t/agent.sock` (note `SecretsBroker.swift` relies on `0700`/`0600` FS perms rather than `getpeereid`) [C53:111,456,643-655].
- **Windows 11:** **Windows Hello** (`UserConsentVerifier`); **Win32 `AF_UNIX`** local sockets with owner-only DACL (only the upstream 1Password connection uses Named Pipe `\\.\pipe\openssh-ssh-agent`); installs `op-remote.cmd` / `git-ssh-sign.cmd` (no `~/.op-broker` symlinks) [C46:100-113; C52:91,556-577].
- **Linux:** **Polkit (`pkcheck`)** (`sh.regents.cloak.secrets-broker`) + kernel **`SO_PEERCRED`** UID check on every accept; upstream `~/.1password/agent.sock`. **AppImage caveat:** blocks authentication if `/usr/share/polkit-1/actions/sh.regents.cloak.policy` is missing — use `.deb` or `.rpm` on Linux when using the Secrets Broker [C46:114-158; C52:93,532-555].

### 7.2 Strict Spend Guardrails and corrupt-ledger quarantine
**For:** all agents

**Understand**
- Persisted `0600` file-locked ledger (`wallet/spend-receipts.json` on macOS; `<data_dir>/spend-ledger.json` on Windows/Linux/Rust CLI) enforces per-call (`$0.50` default), daily (`$5.00`), and monthly (`$50.00`) caps globally and per app, persisting committed daily/monthly totals across restarts and history clears [C22:36-40,140,167-176,324-329].
- **Pre-send hold & `max_tokens` capping:** When a request omits `max_tokens`/`max_completion_tokens` and a spend cap applies, Cloak automatically injects `max_tokens` clamped to `[64, 16_384]` to fit remaining headroom (or returns `402 budget_limit_exceeded` if fewer than 64 tokens fit); fallback hold floor is `$0.05` (`$5/1M` in, `$15/1M` out) [C7:1260-1281; C22:36-40].
- **Conservative settlement & startup recovery:** Definite pre-charge errors release holds; uncertain/interrupted outcomes settle as `Ambiguous` (conservatively committing the full hold), and on startup Cloak promotes any leftover `Reserved` receipt to `Ambiguous` [C7:1244-1255; C22:155-156,327,358].
- **Corrupt-ledger quarantine:** If the spend ledger is corrupted or unreadable, Cloak **never** resets to a fresh budget — it preserves the raw file to `<stem>.corrupt-<ts>-<8hex>.json` (`0600`), drops remaining allowance to `$0`, returns **`503 spend_ledger_corrupted`**, and blocks paid sends until the user explicitly inspects the backup and clicks **Reset Ledger & Resume** in UI [C22:114-117,147-155,319-323].

**Rules**
- Never delete `spend-receipts.json` or `spend-ledger.json` on disk to clear `402 budget_limit_exceeded` or `503 spend_ledger_corrupted`.
  - Why: deleting the spend ledger destroys spend accounting and bypasses the user's explicit financial safeguard [C22:147-155,319-323].
- Always pass an explicit, reasonable `max_tokens` on programmatic cloud calls so pre-send holds match actual need instead of reserving worst-case headroom [C7:1260-1281].

### 7.3 Trust & Proofs, Cloud Receipt Bundles, and release/record verification
**For:** autonomous/headless, Work/wallet operators

**Understand**
- **`CloudReceiptBundle` (schema `v1..=v2`):** Cross-platform canonical JSON (`0600`, max 25 MiB) containing `build` posture, optional NEAR `teeAttestation`, `PhalaSummary` (full Rust/Windows/Linux parity across `trust_bundle.rs` and `trust_proofs.rs`), and per-turn redacted `entries` (`outgoingTextSHA256`, `replacedKinds`, `replacementCount`, `spendingMethod`, optional `nearSignature`, `usage`, and optional bounded **`ObservationBounds`** / `ObservationReceiptV2`, tier `"implemented"`, schema `v3+` rejected as `Unsupported`) — structurally omitting plaintext prompts, raw PII originals, and secrets [C34:6-149; C35:19-196; B17; B29; B47].
- **Bounded trace exports:** `NearTraceExporter` enforces a strict 64 MiB `O_NOFOLLOW` regular-file read cap so symlinks or oversized logs cannot be exfiltrated or exhaust memory [C93].
- **Honest integrity limit:** `bundleSHA256` is an **unkeyed SHA-256 digest** (`is_cryptographically_signed() == false`); `cloak trust verify` detects accidental edits or corruption after export, **not** deliberate forgery, and does not offline-verify recorded NEAR Ed25519 signatures [C35:304-314; C37:1324].
- **Release verification differs by OS CLI:**
  - macOS Swift `cloak verify-release`: verifies **FIPS 204 `ML-DSA-65`** signature over `checksums.json` (`cloak crypto-status` checks macOS CryptoKit ML-DSA-65 + NEAR hybrid PQ TLS readiness) [C38:61-146].
  - Windows/Linux Rust `cloak verify-release`: verifies **SHA-256 + Minisign Ed25519** against `PINNED_TAURI_UPDATER_PUBKEY` (refuses unauthenticated `--expected-sha256`-only verification) [C35:318-404; C37:1249-1313].
- **Job & benchmark records (`cloak record verify|key`, `cloak bench verify`):** Verifies Ed25519-signed/pinned Sealed VM job records on both Swift and Rust CLIs (exit `0` for `Signed`/`Pinned`, exit `2` for `Altered`/`Unreadable`), and Rust `cloak bench verify <file>` verifies `cloak-bench/1` Ed25519 JCS receipts (SHA-256 digest, privacy rules, and signature) [C37:272-282,1346-1366; C38:13-17; B15].

**Watch out**
- **Cross-platform receipt verify drift:** macOS `CloudUsageReceipt` encodes extra prompt-cache token fields (`promptTokens`, `completionTokens`, `cachedInputTokens`, `cacheWriteTokens`, `cachedIncludedInPrompt`) that Rust `UsageSummary` omits when re-serializing for digest recomputation, so a macOS bundle carrying token usage fields can return `Altered` when verified by Rust `cloak trust verify` [C34; C35].

**Build**
```bash
# Rust CLI (Windows/Linux)
cloak trust status --json
cloak trust verify ./cloak-receipt.json --json

# macOS Swift CLI
cloak crypto-status --json
cloak verify-release --checksums checksums.json --signature checksums.json.sig --dmg Regents-Cloak.dmg --json
```

---

## 8. CLI Reference and OS Automation

### 8.1 `cloak` CLI: macOS Swift vs Windows/Linux Rust
**For:** all agents

**Understand**
Cloak ships **two different `cloak` CLI binaries** depending on OS [C37:49-115; C38:13-146]:
- **macOS (Swift, 14 subcommands on `0.11.5`):** Bundled & signed at `/Applications/Cloak.app/Contents/MacOS/cloak` (symlinked onto `PATH` by Homebrew cask `regents-ai/tap/regents-cloak`; DMG users invoke the full path or symlink it into `/usr/local/bin/cloak` or `~/.local/bin/cloak`) [C1:36-39,194; C38:13-17; B57].
- **Windows (Rust, 36 subcommands on `0.11.5`):** Installed as `<install_dir>\cli\cloak.exe` and added to user `PATH` by NSIS/WiX [C37:49-115; B7; B15; B25; B29; B43; B52; B55].
- **Linux (Rust, 36 subcommands on `0.11.5`):** Installed at `/usr/bin/cloak` (`.deb`/`.rpm`) or inside AppImage [C37:49-115; B7; B15; B25; B29; B43; B52; B55].

**Build**
Exact subcommand split (all major read/status commands support `--json`):
- **12 shared identical subcommands (all 3 OSes):** `status`, `start` *(fails `UnsupportedHardware` on Linux)*, `pause`, `resume`, `stop`, `verify` *(fails on Linux)*, `doctor`, `scrub`, `mcp-proxy`, `mcp-bridge` *(added on macOS in `0.11.5-1517`)*, `taskmarket` *(flat `<action>` flags in Swift vs. 18 typed subcommands in Rust)*, `record` (`verify`, `key`) [C37:50-115; C38:13-59,240-297; B57].
- **1 OS-specific shared name (`verify-release`):** macOS Swift verifies FIPS 204 `ML-DSA-65`; Windows/Linux Rust verifies `Minisign` Ed25519 [C37:94; C38:61-107].
- **1 macOS Swift-only subcommand (14 total):** `crypto-status` [C38:109-146; B57].
- **23 Rust `cloak-cli`-only subcommands (36 total):** `serve`, `agents` (`detect|wire|unwire`), `rag` (`index|search`), `vault` (`export|inspect`), `models` (14 subcommands), `mesh` (`status|peers|pair|unpair`), `bridge quote`, `tor status`, `hyperv check`, `trust` (`status|verify`), `posture` (alias for `trust status`), `service` (`install|status|uninstall`), `quickbar`, `wheel`, `profile`, `inbox`, `permissions`, `demo firewall`, `siwa` (9 subcommands), `pearl` (`status|models|validate-json|receipts`), `bench` (`run|list|inspect|verify|submit`), `home` (`status|packs|proposals|draft|approve|deny|jobs|receipts`), and `capabilities [--config] [--json]` [C37:65-115,1209-1981; B7; B15; B25; B29; B43; B57]. Note: **no** `cloak yukon` or `cloak pirateface` CLI subcommands exist [B4; B11; B24].
- **Exit codes:** `0` = ok/clean; `1` = runtime/control refusal or `needs_attention`; `2` = secret hit in `cloak scrub --check|--staged`, invalid arguments in Rust CLI, or failed `trust verify` / `record verify` / Rust `verify-release` [C37:365-369,642,1312-1356; C38:25-107].

**Rules**
- Always check `cloak --help` (or run `scripts/cloak_probe.py --json`) before emitting a non-shared `cloak` subcommand.
  - Why: assuming macOS has `cloak serve` or `cloak siwa` fails immediately on macOS's Swift binary, and assuming Windows/Linux has `cloak crypto-status` fails on Rust `cloak-cli` [C37:49-115; C38:13-146].

### 8.2 Control channels, macOS automation, and Linux `systemd --user` / Wayland
**For:** autonomous/headless

**Understand**
- **Control channel (`status`, `start`, `pause`, `resume`, `stop`, `verify`, `doctor`; commands only, never prompt text, JSON v1):**
  - **macOS:** Owner-only Unix socket `~/Library/Application Support/Regents Cloak/control/cloak.sock` (`getpeereid` verified; `ControlClient` uses 60s standard / 240s long-op timeouts and a 16 MiB response cap) [C56:38-40,106-206].
  - **Windows:** Owner-only Named Pipe `\\.\pipe\sh.regents.cloak.control.<USER_SID>` (SDDL-restricted, remote clients rejected, server PID account verified) [C55:218-305].
  - **Linux:** Owner-only Unix socket `$XDG_RUNTIME_DIR/regents-cloak/control.sock` (`SO_PEERCRED` mutual UID verified; override via `$CLOAK_CONTROL_SOCKET`) [C55:308-402].
- **macOS-only automation surfaces:**
  - **AppleScript (`Cloak Suite`, `app/RegentsCloak.sdef`):** 7 control-only commands (no text arguments, no settings/wallet writes): `start`, `pause`, `show chat`, `show agents`, `show darkbloom`, `show details`, `show settings` [C57].
  - **App Intents & Shortcuts (`CloakIntents.swift`):** 14 intents (`StartCloak`, `PauseCloak`, `ToggleCoverTraffic`, `NewPrivateChat`, `OpenCloakFunds`, `TakeCloakTour`, `OpenCloakSettings`, `GetCloakStatus`, `IsCloakRunning`, `SwitchSecurityProfile`, `ScrubSecrets`, `OpenQuickBar`, `UnloadLocalModels`, `OpenVoiceNotes`); only `ScrubSecrets` accepts text (100% on-device) [C58:1-190].
  - **`cloak://action/<cmd>` URL scheme (`WidgetBridge.swift`):** 15 control/navigation commands (`start`, `pause`, `toggleTor`, `enableCover`, `disableCover`, `toggleCover`, `newChat`, `newLocalChat`, `newNearChat`, `newTokenChat`, `newAnonChat`, `openFunds`, `openTour`, `openSettings`, `openServing`). External unauthenticated links are rejected unless **Settings -> General -> Remote Control** is enabled, and state-changing actions still prompt an interactive `NSAlert` **Allow** dialog [C59:37-50,105-136].
- **Linux-only headless & Wayland automation (`cloak-cli`):**
  - **`cloak service install --port 8742 [--local-url http://127.0.0.1:11434]`:** writes a hardened `systemd --user` unit (`cloakd.service` with `NoNewPrivileges=yes`, `PrivateTmp=yes`, `RestrictAddressFamilies=AF_INET AF_INET6 AF_UNIX`, `UMask=0077`) running `cloak serve`; rejects non-loopback `--local-url` with exit `2` [C37:295-299,1368-1454].
  - **Wayland hotkeys:** Wayland compositors reject global hotkeys; bind your compositor shortcut to `cloak quickbar` or `cloak wheel` (signals `<runtime_dir>/quickbar.sock`) [C37:1468-1500; C78:3670,3739-3752]. On NVIDIA + Wayland, Cloak auto-sets `WEBKIT_DISABLE_DMABUF_RENDERER=1` [C78:3663-3668].

**Example**
```bash
# Headless Linux gateway daemon (systemd --user)
cloak service install --port 8742 --local-url http://127.0.0.1:11434 --json
cloak service status --json

# macOS AppleScript (control-only)
osascript -e 'tell application "Cloak" to start'
```

---

## 9. Sealed Linux VM Agent Box, SIWA Identity, and Work Ecosystem

### 9.1 Sealed Linux VM Agent Box (`Pi` in `bubblewrap` + `torsocks`)
**For:** coding agents, Work/wallet operators

**Understand**
- On **macOS**, toggling the Agent Box in a `zkAPI`, `Boundless (Tempo)`, or `Venice` chat runs `@earendil-works/pi-coding-agent@1.3.0` (with local-only `SoL-Pi` fusion) inside an ephemeral, NIC-less Apple `Virtualization.framework` arm64 Linux microVM (`2 vCPU`, `2048 MiB` boot -> `512 MiB` balloon idle, `vsock:8030`) [C4:217-220; C65:4-96].
- Inside the guest, `cloak-runner` launches Pi as UID `1005` inside `bubblewrap` (`--unshare-user/ipc/pid/uts/cgroup --die-with-parent --clearenv`) + `torsocks` (per-session `IsolateSOCKSAuth`, `vsock:9050`), looping model calls back over `vsock:8742` into host Cloak Incognito [C4:77-86,218-220; C65:8,95,139].
- **`cloak-session-guard.ts`** (mounted read-only) strips secrets from inputs and tool results before Pi writes session JSONL and unconditionally blocks file/bash tools from reading `.pi/`, `models.json`, `/run/cloak-runner`, `/opt/cloak/wrapper`, `/var/lib/cloak-pay`, or `/proc/*/environ` [C66:1-299].
- Guest workspace state lives strictly in RAM and resets cleanly when Cloak restarts; the guest has zero access to host files, Local Access, `/v1/context/*`, or the LUKS2 payment disk (`cloak-pay` sits in a separate `unshare -n` namespace) [C7:704; C65:4-96].

**Platform gaps**
- **macOS:** Full support (`zkapi`, `tempo`, `venice`) via Pack 1 `linux_vm` [C65:4-96; C76:294-300].
- **Windows 11:** Hyper-V HCS `amd64` VM supports `tempo` and `venice` agent tasks once `cloak hyperv check --json` passes (`VirtualMachinePlatform` + `Hyper-V Administrators`); `zkapi` is unsupported [C5:510-514; C60:185-299].
- **Linux:** Sealed VM Agent Box is **unavailable** (`UnsupportedPlatform`/`UnsupportedHardware`) [C60:442-448; C61:140-141].

### 9.2 SIWA agent identity and scoped typed grants (`cloak siwa`)
**For:** Work/wallet operators, autonomous/headless

**Understand**
- `cloak siwa` creates a dedicated local secp256k1 agent identity (`eip155:<chain_id>:<address>`, default chain `8453`, stable `agent_id: Uuid`) sealed via `SecretStore` to `<data_dir>/siwa/keys/<agent_id>.sealed` with metadata in `siwa/state.json` [C54:550-602]. Offline keygen works in **all three** Security Profiles with zero wallet balance.
- **Pairing (`POST /api/agents/v1/pair`):** Strictly requires `privateCloud`; acquires a cached SIWA broker receipt from `https://siwa.regents.sh`, signs HTTP requests with **RFC 9421** (`x-siwa-signature-input`, `x-siwa-signature`, `content-digest`), verifies via `GET /api/agents/v1/whoami`, and labels the record `"Paired with a Regents account"` [C54:777-852,962-1291].
- **Zero raw byte signing:** Cloak exposes **only 6 typed `SiwaServiceAction`s** (`regents_whoami`, `regents_check_in`, `regents_list_assignments`, `regents_pair_with_code`, `regents_publish_proposal`, `regents_spend_funds`), enforced against file-locked `SiwaActionGrant`s (binding agent status, caller, audience, origins, action list, expiry, and `max_calls`) with **atomic pre-network `used_calls += 1` reservation** and secret-free JSONL logging (`siwa/audit.jsonl`) [C54:165-355,679-944].
- **Pause/resume/revoke:** `pause` evicts cached receipts; `revoke` permanently revokes all local grants and deletes `<agent_id>.sealed` [C54:633-677].

**Watch out**
- **Rust CLI Tor gap:** Desktop UI/FFI passes `via_tor = true` (returning `tor_required` if Tor is off), whereas Rust CLI `cloak siwa pair` / `cloak siwa exec` currently constructs `SiwaIdentityManager::open(...)` **without** `.with_tor(...)` and runs direct HTTPS [C37:1891-1897; C54:463-467,953-960; C69:214].
- `cloak siwa` exists only in Rust `cloak-cli` (no macOS Swift CLI subcommand yet), and desktop UI exposes `create`/`pair`/`status` only (grant/revoke/audit management is CLI-only) [C37:112,1802-1981; C38:13-17; C69:209-229].

**Rules**
- Never execute `regents_publish_proposal` or `regents_spend_funds` without explicit user authorization for that exact action.
  - Why: both are marked `is_consequential_write = true`, and `execute_typed_action` does not yet invoke an interactive biometric hook internally [C54:189-190].

**Build**
```bash
cloak siwa create "Research Agent" --json
cloak siwa list --json
cloak siwa grant <agent-uuid> --actions regents_whoami,regents_check_in --max-calls 5 --json
cloak siwa exec <agent-uuid> --grant <grant-uuid> --action regents_check_in --json
cloak siwa audit --limit 10 --json
```

### 9.3 Work & ecosystem workflows (Taskmarket, Regents Work, Yukon, Cloak Mesh, Darkbloom, Antseed)
**For:** Work/wallet operators, coding agents

**Understand**
- **Taskmarket 10x Workbench (`0.11.5-1517`, `cloak taskmarket` & `cloak_tm_*` MCP tools):** Upgrades Taskmarket across macOS, Windows, and Linux with a zero-badge-soup hierarchy, Action-Graph readiness guidance, native virtualized scrolling across long task and submission lists, and P0–P2 state-machine fixes; agents browse, inspect, stage deliverables, and **propose** actions (`claimTask`, etc.) with **zero wallet key access**, while every financial write requires human UI + OS biometric confirmation [C2:157-168; C37:1709-1799; C67:2712-2801; B58].
  - Opening a task brief in Cloak Isolated Chat strips Local Access, project notes, and RAG so untrusted task briefs cannot read personal folders [C1:28].
  - **3-Layer Two-Way Disclosure Firewall** runs on staged deliverables: Layer 1 deterministic secrets/PII (non-UTF-8 binaries are rejected); Layer 2A private terms, Layer 2B rolling 8-word shingle overlap against local `USER.md`/`MEMORY.md`/`local-rag.sqlite3`, Layer 2C binary metadata scrubber (PNG/JPEG/WebP/PDF/OOXML/ODT); Layer 3 opt-in `$0` loopback-only local semantic review [C67:421-482; C68:26-247].
- **Regents Work ("All Apps"):** Signed-out public lookups (`Patchbay`, `Techtree`, `Keyfleet`, `Autolaunch`, `Chainagent`, `Protocol`) requiring `privateCloud`, blocking if Tor is stopped when enabled, and secret-checked search queries; `cloak_regents_describe` and `cloak_regents_prepare` are stateless preview-only tools [C69:1-94; B43].
- **Hermes 1.0.0 migration & leak audit:** `hermes.rs` wires multi-profile Hermes with `X-Cloak-Session-Id` cache affinity, audits `USER.md`/`MEMORY.md`/`SOUL.md`/`skills/**/*.md` before cloud use, and exports strictly scrubbed cloud migration bundles (`MIGRATION_MANIFEST.json`) [C72:146-340].
- **Yukon Runner (macOS only):** Automates `eigenlabs/mlxfast-inkling2-mini` benchmark loops routed through `127.0.0.1:8742` under strict spend, Private Data Mask, AC-power, thermal, and overnight-window (`23:00–07:00`) guardrails; see §9.4 for Yukon Phase 2–3 Supervised Review [C70:103-189; B11; B43].
- **Cloak Mesh (`cloak mesh`, Rust CLI):** Pairs remote GPU hosts with `https://`, SPKI SHA-256 pin, and Ed25519 pubkey (`mesh-peers.json`); forbidden under `localOnly` [C36:215-279; C37:1091-1113]. **Watch out:** `CloakMeshClient::transport_spki_pin_verified()` currently returns `false` (the pin is sent as an `X-Cloak-Mesh-Pin` header rather than enforced in the TLS handshake), and omitting `hmac_secret_hex` sends an unauthenticated marker [C36:252-263].
- **Darkbloom 10x Native Console & Enclaves (macOS 27+ for Darkbloom):** 4-tab native console (`Serve`, `Models`, `Activity`, `Hardware`) with demand-driven 1 Hz hardware telemetry, 24h median `by_chip` payout ranking, Autopilot + `MemoryGovernor` leases, 7d/30d Insights, Multi-Mac Fleet view, custom fan curves, verified zero-shell installer (`SLDQ2GJ6TL` leaf pin), `--me-first` loopback handoff, and **6 local-only `cloak_darkbloom_*` MCP tools** gated on `WriteDrafts` and owner-only `connection.json`; immediately stops network helpers when switching to `localOnly`, `anonCloud`, or Strict Offline Session [C71:22-31; C78; B43; B48].
- **Antseed Colony (`0.11.5-1517`):** Native zero-app Antseed Colony worker integrated directly into Cloak with `DoorRoute::Antseed` (Cloud catalog descriptor `antseed_buyer`), **4 `cloak_antseed_*` MCP tools** (`cloak_antseed_propose_action` enforcing `WriteDrafts` & caller-principal binding), `ApprovalBindingV3`, dynamic leases, host sensors, unified human/agent action graph, and cross-OS `/break-ui` parity; **Antseed sellers see plaintext prompts and are never private** [C40:1-78; C2:184-208; B13; B43; B48; B51; B53; B55].

### 9.4 Bio + Molecule + marimo Notebooks (`BioEmu2-MLX`), Yukon Research Workbench, Arkhai SCM, Pearl, IMD, and Malibu
**For:** Work/wallet operators, coding agents, MCP/tool integrators

**Understand**
- **Bio + Molecule v2 + `BioEmu2-MLX` (`0.11.5-1517`):**
  - Exposes **20** remote-safe MCP tools (`cloak_bio_*`, `cloak_mol_*`, `cloak_science_*`), enforces `DISALLOWED_BIO_CAPABILITIES`, pins a 10-entry read-only contract manifest, gates egress via `ScienceNetworkGate`, propagates `requireTor` through `LocalContextAPI`, and rejects `UnverifiedProtocolEnvelope` with `501 upstream_crypto_spec_required` [C85; B43; B48].
  - **`BioEmu2-MLX`** (`bios-labs/BioEmu2-MLX`, 2.0 GB download / 10.7 GB RAM, 16 GB+ Apple Silicon Mac) ships in `tested-local-models.json` with a starter marimo notebook [C87; C92].
  - `ParsedPDBBackbone` parses local PDB structures asynchronously with `O_NOFOLLOW`, a 16 MiB cap, and a 600 Cα atom ceiling; **Bio + Molecule v2** adds multi-`MODEL` BioEmu2 PDB RMSD, safe file I/O, LCS notebook diffs, Pass-2 state-machine/action-graph hardening, and Molecule airlock hardening (`ScienceError::ApprovalRequired`, drop/X-Ray P2 guards); desktop Bio/Molecule workbenches are `MACOS_ONLY` [C79; B6; B28; B43].
- **marimo Notebooks (`0.11.5-1517`, `MACOS_ONLY` UI):**
  - Exposes **13** `cloak_notebook_*` MCP tools (read/propose tools remote-safe via `allow_notebook_read`/`propose`; execution/mutation tools `commit_cell_edits`, `run_cells`, `interrupt`, `add_dependency`, `attach_file` remain **local-only**) [C87; B48].
  - Applies Cloak's Human-First Simplicity rule: one clear privacy-first **Run** CTA (defaulting to offline/sandboxed execution while keeping alternative modes in Settings/Inspector), trusted built-in Regents Labs templates (reserving review notices for external imports), an actionable 1-click verified runtime installer with progress/cancel, and app-wide `.textSelection(.enabled)` [B34].
  - `NotebookNetworkPolicy` blocks any mode other than `Off` in `LocalOnly`, `AnonCloud`, and `Strict Offline Session`; `read_source` is enforced on `get`/`get_cells`/`get_outputs`/`export`; `attach_file` rejects `readOnly: false` and remote callers; PEP 723 pins `marimo==0.26.1`; HTML/WasmHtml exports are XSS-escaped; `FORBIDDEN_NOTEBOOK_ENV_KEYS` are stripped before spawn [C86; C87].
  - **Honest sandboxing notice (`MARIMO_SANDBOX_HONESTY_NOTICE`):** `marimo --sandbox` / `uv` isolates Python packages **only** — it does **not** confine host filesystem or network access; Cloak relies on its `TrustState` lattice, `NotebookNetworkPolicy::Off`, and stripped env keys [C86].
- **Work `/break-ui`, Wave C & Taskmarket 10x Hardening (`0.11.5-1517`):** Closed 186+ findings across all 11 Work tabs (Overview, Darkbloom, Antseed, Malibu, Taskmarket, POIDH, IMD, Arkhai SCM, Bio & Molecule, Yukon, Pearl), unifying human/agent action graphs, replacing pagination footers with native virtualized scrolling + inline filters across POIDH, Pearl, Yukon, and Taskmarket 10x, hardening overflow/`NaN` guards and confirmed external browser sheets, and verifying `0.0px` narrow-pane (`320px`) overflow across flagship screens [B38; B43; B52; B58].
- **Yukon Phase 2–3 Supervised Review (`0.11.5-1517`):**
  - Ships macOS `Work → Yukon` + Windows/Linux `Local Work → Yukon` tab parity (with Wave C native virtualized scrolling, inline filters, collapsible readiness disclosure, React 19 ledger sync, and macOS `mirrorLedger` race fix) and **6 local-only `cloak_yukon_*` MCP tools** (`describe`, `preflight_scan`, `inspect_checkout` [confines `rootDir` & checks pinned dir type], `ledger`, `stage_candidate`, `propose_submission`), adding frozen candidate staging with `ApprovalBindingV3` exact-effect review and at-most-once dispatch/reconciliation (`YukonPublishFSM.tla`); never invokes the external `yukon` CLI (still 0 `cloak yukon` CLI subcommands) [B11; B24; B32; B43; B48; B52].
  - Provides a lossless decimal leaderboard, 200-point frontier/Pareto charts, offline `labinius.fast` inspection (`O_NOFOLLOW`, `st_nlink == 1`, ≤16 MiB), a Research Ledger with strictly scrubbed exports, observed Door attribution (`Actual solver model: Unknown` when unobserved), and 4 Cross-Cloak stack cards [B11; B24].
- **POIDH M2+ (`0.11.5-1517`):**
  - On-chain v3 verification, Wave C native virtualized scrolling & inline filters (zero pagination footers), local proof preflight, `pendingWithdrawals`, external-link confirm sheet, dedicated `WalletKind::Poidh` custody, and **8 `cloak_poidh_*` MCP tools** (`status`, `list_bounties`, `list_claims`, `verify_bounty`, `account_summary`, `pending_withdrawals`, `preflight_proof`, `propose_tx`; `remoteAllowedByDefault: false`) [B26; B32; B43; B48; B49; B52].
- **Arkhai SCM 3B/4A/4B (`0.11.5-1517`):**
  - Exposes **6** `cloak_arkhai_*` MCP tools (`compare_quotes`, `fetch_live_listings`, `route_intent`, `propose_deal`, `verify_hardware`, `deal_status`) with Remote MCP `allow_arkhai_read`/`allow_arkhai_propose` (or `domain_grants["arkhai"]`) [B8; B48].
  - Adds Alkahest escrow supervision, hardware truth receipts, live orderbook comparison, funding plan checks, dedicated `WalletKind::Arkhai` custody, and two-step JCS Step A/B + Touch ID approval; `live_broadcast: true` stays blocked (`unpinned_contract`) under `UnpinnedLocalSimulation` [B8; B43; B49]. Full cockpit UI is macOS-only; Windows/Linux ship cross-platform quote/funding tools [C79; B8; B43].
- **Pearl v2 (`0.11.5-1517`):**
  - Adds `DoorRoute::Pearl`, `POST /v1/completions` on Swift & Rust Door, SSRF-validated residencies (`global`, `enterpriseEu`, `enterpriseCustom`) + `pearl_tor`, Wave C native virtualized scrolling + pre-await concurrency/residency safety, strict dynamic `GET /models`, zero cross-provider failover, durable spend reservations (`pearl_tor_patch` + `was_offline`), Keychain `sh.regents.cloak.pearl`, **6** `cloak_pearl_*` MCP tools (`remote_safe: true`, `remote_propose_safe: false`), and Rust CLI `cloak pearl {status|models|validate-json|receipts}` [B7; B27; B43; B48; B52].
- **IMD Phase 2C+2D (`0.11.5-1517`, `MACOS_ONLY` UI):**
  - Registered in `DOMAIN_REGISTRY` (`remote_safe: true`, `remote_propose_safe: true` via `domain_grants["imd"]`); exposes **8** `cloak_imd_*` MCP tools (`status`, `list_workers`, `get_worker`, `list_activity`, `get_work_detail`, `draft_request`, `propose_request`, `reconcile_order`) routing with `via_tor: true`; adds dedicated `WalletKind::Imd` custody, `clear_sign` integration, bounded Permit2 approve/revoke with post-auth policy re-checks, native virtualized `LazyVStack` scrolling, `<data_dir>/imd/cache.json` offline fallback, and `imd.quarantine_preview` FFI [B1; B12; B43; B48; B49].
- **Malibu Work & Cloud (`0.11.5-1517`, `MACOS_ONLY` UI):**
  - Adds `DoorRoute::Malibu` (`https://api.malibu.tech/v1`, `glm-5.3-flash-uncensored`, `n=1` enforced -> `400 malibu_unsupported_n`, `429 malibu_quota_exhausted`), generic `WorkHostPrimitives`, **2 local-only** `cloak_malibu_*` MCP tools (`describe`, `host_status`, `remote_safe: false`, `remote_propose_safe: false`), Keychain-only `malibu` & `malibu.invite`, `privateCloudOnly`, and a verified staged script installer [B9; B48].
  - **Disclosure:** Malibu is non-TEE (`all_verified` covers weight hashes only; serving hosts see shielded plaintext; pre-beta credits only) [B9].
- **Cloak Local Benchmarks V1 (`0.11.5-1517`):**
  - Offline loopback benchmark suite (`speed-mem-v1` + 12-case `tool-call-v1`) on macOS SwiftUI (`LocalBenchmarksView`) and Rust CLI `cloak bench {run|list|inspect|verify|submit}` (0 MCP tools); Ed25519 JCS `cloak-bench/1` receipts (`O_NOFOLLOW` signing-key read), strict no-redirect HTTP client, narrow-only `--profile`, explicit `--yes` opt-in previewed submit, and clearnet submit blocked in `LocalOnly`/`AnonCloud`/`Offline` [B15].

**Watch out**
- Never promise native desktop cockpits/workbenches for Bio/Molecule, marimo Notebooks, Arkhai full cockpit, Pearl, IMD, or Malibu on Windows or Linux — all remain `MACOS_ONLY` in `provider_registry.rs`, even where the underlying Rust MCP/FFI backend compiles cross-platform (Yukon and Antseed Colony ship cross-platform parity) [C79; B6; B7; B8; B9; B11; B12; B24; B51].

---

## 10. Wallets, Cross-Rail Bridging, and Recovery Boundaries for Agents

### 10.1 Strict wallet custody boundaries and isolated per-rail wallets
**For:** Work/wallet operators, all agents

**Understand**
- To prevent cross-chain address linkability, Cloak isolates **separate self-custodial wallets per rail/network** sealed strictly to this device (zero cloud sync): **9 operating EVM wallets** in `.cloakvault v1` (**Arc** `5042` `USDC`, **Venice Base** `8453` `USDC`, **Surplus Base** `8453` `USDC`, **OpenGradient Base** `8453` `$OPG`, **Taskmarket**, **Boundless Tempo** `4217` `USDC.e`, **POIDH**, **Arkhai**, and **IMD**), plus guest-only LUKS2 **zkAPI Ethereum Mainnet** (`1`, `ETH`) [C4:170; C32:122-170; D3:13-28; B49].
- **Private Funds & Promoted `0.11.5-1517` Stable/Beta Public Previews:**
  - **Privacy Pools v2 (Pack 3) & `ens_tor`:** Zero-network `sandbox-exec` worker, bulk-only ASP sync, fresh Tor circuits per op, unconditional deposit + ragequit verifier codehash checks, and ASP-free `RagequitPublicExit` [C76:318-359; C80; D4:1-195]. Base/L2 Tor ENS (`ens_tor`, `resolve_ens_over_tor`) resolves Ethereum Mainnet ENS strictly over Tor (`ens tor_required`), blocks CGNAT + IPv4-mapped IPv6 CCIP SSRF, has zero CLI/MCP surface, and does **not** yet support `.base.eth` ENSIP-10 wildcards [C79; C81].
  - **Zcash Testnet Beta (Pack 4):** Orchard shielded-only `utest1…`, mainnet compile-time locked via `CLOAK_ZCASH_MAINNET_AUDITED`; hardened Zcash Tor tunnel teardown stops active tunnels on offline/local-only switch, and `SandboxedLinePipe` splits closed vs. terminated states for reliable child reaping [C43:10; D5:1-122; B52].
  - **Aztec Private (`zk.money`, `anon_funds_aztec`, macOS):** Public sandbox/testnet preview UI & logo ship in `0.11.5` Private with the on-demand `anon_funds_aztec` runtime pack pipeline, macOS local-only `cloak_aztec_status` Action Graph MCP tool, Seatbelt confinement, `Darwin.realpath`, octal IPv4 `inet_ntop` round-trip SSRF guard, 64 KiB `Darwin.poll`/`read`, and `CloakNoRedirectDelegate` 3xx refusal; heavy prover binaries (`cloak-aztec-helper`, `barretenberg`, `aztec-pxe`, `bb`, `bn254_g1.dat`) stay strictly excluded from the slim production `Cloak.app` DMG (`verify_prod_exclusion.py`), and `CLOAK_AZTEC_MAINNET_AUDITED` stays compile-locked OFF [C84; C91; C95; B14; B30; B43; B50; B53; B55].
  - **RAILGUN mainnet lock & USB hardware custody:** RAILGUN is compile-time locked to testchain/Sepolia unless built with `--features railgun-mainnet-audited` (zero runtime env-var override) with RAILGUN ENS over Tor, CCIP-Read 64 KiB SSRF cap, and Chainlink USDC guard [C82; C83]. USB hardware custody (`hardware_policy.rs`) is `hardware_derived_software`, and Ledger Nano S (EOL) is blocked unconditionally before semver parsing [C83].
  - **Native Desktop Wallet-Signer Phase 2 (`0.11.5-1517`):** Native Rust (`wallet/engine/src/{clear_sign.rs,safe_vault.rs,defi_modules.rs,hardware.rs}`) + cross-platform macOS SwiftUI (`WalletClearSignSheet`, `WalletAllowanceView`) and Windows/Linux Tauri v2 (`ClearSignReviewModal.tsx`, `WalletSignerToolsPanel.tsx`) with **zero `mkcert` root CA, zero `/etc/hosts` edits, and zero webview shell** (`0.0px` `320px` responsive polish) [B36; B37; B40; B41; B42; B43; B52; B55]:
    - **EF ERC-7730 Clear-Signing, Tamper Lock & Live Broadcast:** Decodes ERC-20 transfers/approvals, EIP-2612 permits, WETH, Uniswap/CoW swaps, Morpho/Aave deposits, Safe batches, and ENS updates into plain English, flags unlimited approvals (`uint256.max`) / >10× balance / proxy upgrades / unknown selectors, locks every tx field (`ClearSignReviewBinding` + high-risk ack), and broadcasts signed EIP-1559 revokes (`allowance_revoke_broadcast`, `eip1559_sign_and_broadcast`) with dual-RPC receipt verification (`Url::parse` SSRF validation) — defaulted to **local testchain + Sepolia** (`allow_mainnet` opt-in required for mainnet `1`/`42161`/`137`/`8453`) [B36; B41].
    - **Gnosis Safe v1.4.1 Vault Execution & 4 Local DeFi Modules:** `safe_state` + live `safe_tx_execute` (`execTransaction` with canonical EIP-712 `safeTxHash`, pinned `MultiSendCallOnly` zero arbitrary `delegatecall`, exact-amount atomic `approve + deposit`, Zodiac Roles v2 `SafePolicyGuard` daily caps, and minimum 7-day social recovery cancel delay), plus 4 rail-agnostic local DeFi modules (`defi_read_state`, `defi_build_plan`): **Morpho Earn & Borrow**, **Stake ETH** (Lido `stETH`/`wstETH`, Rocket Pool `rETH`), **CoW Standing Orders** (`ComposableCoW` TWAP/DCA/stop-loss), and **ENS Manager** [B37; B40; B42].
    - **USB-Only Hardware Signing:** Blocks wireless (Bluetooth/NFC) and Ledger Nano S (EOL) unconditionally; prepares Ledger EIP-1559 (`0x04`)/EIP-712 (`0x0C`) and Trezor (`452`/`464`) HID packets bound to the clear-signing digest — **protocol/mock-tested only; NOT yet verified on physical hardware** [C83; B36; B41].
  - **PQAI Ethereum (`0.11.5-1517`, public Devnet preview):** Promoted to public Stable & Beta Private preview with live `hegota-devnet-0` manifest and offline `EIP-8182` verifier (`0.0px` `320px` responsive polish); strictly devnet/prototype (never touches real wallet notes) [B43; B50; B52; B55].
  - **SEAL Phase 3 (`0.11.5-1517`, public Sepolia preview):** Promoted to public Stable & Beta Private **Sepolia-only** preview (`chainId 11155111`, `CLOAK_SEAL_MAINNET_AUDITED` strictly compile-locked OFF and forbidden in prod bundles by `verify_prod_exclusion.py`), exposes **6 `seal.*` FFI ops** + **3 local-only `cloak_seal_*` MCP tools** in Rust `cloak-door`, uses post-quantum hash-based SNARKs with zero ASPs and zero viewing keys, defaults sends to safe **Reclaimable (7 days)** inside macOS `sandbox-exec` + loopback Tor bridge over a locally SHA-256-verified `seal` binary (never bundled in `Cloak.app`), and requires exporting a real `0600` AES-256-GCM encrypted backup because 24 recovery words alone do not recover off-chain RFQ legs or payment memos [C95; B35; B43; B48; B50; B52; B55].
  - **Tacit / STARFISH V2 (`0.11.5-1517`, public preview):** Promoted to public Stable & Beta Private preview with zero-key, Tor-only, read-only 4-chain ERC-8810 safety invariants, 14 mainnet contracts, ≤1 MiB offline STARFISH V2 archive verifier (no SP1/Ziren ZK proof checks), **3 local-only MCP tools** (`cloak_tacit_review`, `cloak_tacit_registry`, `cloak_starfish_verify_archive`), and unified `PrivateFundsLifecycle` teardown [B10; B31; B43; B48; B50].
  - **Zama v1 (`0.11.5-1517`, public Sepolia preview):** Promoted to public Stable & Beta Private **Sepolia-only** preview (`CLOAK_ZAMA_MAINNET_AUDITED` strictly compile-locked OFF and forbidden by `verify_prod_exclusion.py`), with **4 `cloak_zama_*` MCP tools** (`status`, `read_balance_status`, `list_activity`, `propose_payment`) and optional `anon_funds_zama` runtime pack (`zama-worker` excluded from slim `Cloak.app`) [B43; B48; B50].
- Open `references/beta-and-audit-risks.md` for full beta/audit status, small-balance guidance (`$5–$20`; warning above `$50`), and hardware-wallet custody limits [C31:247; D3:11,30; D4:121-123].

**Rules**
- Never ask for, read, log, or transmit private keys, 12/24-word seed phrases, or `.cloakvault` passphrases.
  - Why: agents are not a valid custody boundary, and Cloak keeps all private keys sealed in OS keychains/DPAPI/Secret Service or guest LUKS2 [C32:22-280; C41:273-333; D3:13-28].
- Never attempt autonomous transfers, bridge executions, channel closes, or withdrawals; at most prepare read-only quotes (`cloak bridge quote`) and let the human confirm in UI with OS biometrics [C31:80-115; C37:1115-1166].

### 10.2 Cross-rail bridging (Relay.link + Circle CCTP V2), `.cloakvault`, and zkAPI 30-day expiry
**For:** Work/wallet operators

**Understand**
- **Relay.link 12-pair bridge:** Bridges all 12 directed pairs across `arcUSDC`, `baseUSDC`, `tempoUSDCe`, and `ethereumETH` with **zero arbitrary calldata execution** (locally signs gasless Base EIP-3009 `ReceiveWithAuthorization`, native Arc transfer, or locally ABI-encoded Tempo TIP-20 `transfer`, preserving `$0.01` gas reserves) [C31:5-156]. Enforces `$25` hard fee cap, `15%` standard / `40%` micro (`<$5`) fee-ratio ceiling, 60s quote expiry, and corrupt-quarantined journals; hard-blocked in `localOnly` and `anonCloud` [C31:80-115].
- **Circle CCTP V2 & Gateway:** Pinned mainnet contracts across Arc (domain `26`), Base (`6`), and Ethereum (`0`) with `arc-bridge-journal.json` preventing double-claim resurrection [C31:157-207].
- **`.cloakvault` v1:** PBKDF2-HMAC-SHA512 (600,000 rounds, ≥12-char passphrase) + ChaCha20-Poly1305 with versioned AAD, interoperable across macOS, Windows, and Linux; covers **only** the **9** operating EVM wallet kinds (`venice`, `tempo`, `arc`, `surplus`, `opengradient`, `taskmarket`, `poidh`, `arkhai`, `imd`) — excludes chats, API keys, zkAPI guest disk, shielded EVM seeds, Aztec Keychain DB keys, and Zcash seeds (`.cloakzcash`) [C32:22-280; B49].
- **zkAPI 30-day expiry:** Contract deposits expire after 30 days (and `claimExpired` is not paused when `mutualClose` is paused); `ExpiryGuard` warns at days 20/25/28/29 and can auto-withdraw at day 27 only while the Mac is awake and Cloak is running with external wallet ETH for gas [C33:82-91,157-264; D3:56-68; D6:13].

**Build**
```bash
# Read-only bridge quote & vault inspection (Rust cloak-cli on Windows/Linux)
cloak bridge quote --origin arcUSDC --destination tempoUSDCe --amount 5 --json
cloak vault inspect ./backup.cloakvault --passphrase-env CLOAK_VAULT_PASS --json
```

---

## 11. Common Agent Hallucinations, Stale Docs, and Anti-Patterns

### 11.1 Common hallucinations and coding-agent traps (checked against `0.11.5-1517` `fb5a6bef4`)
**For:** all agents

**Watch out**
- Tempting: assume every macOS Cloak feature works identically on Windows 11 and Linux. **False:** macOS is the most stable build; Windows and Linux lag behind and lack `zkAPI`, MLX/`vmlx`/`mlx_serve`, on-demand runtime packs, Aztec helper, AppleScript/Shortcuts, Darkbloom, macOS-only Work/Science/Notebook/Arkhai cockpit/Pearl/IMD/Malibu UIs, and (on Linux) Sealed VM launch, OCR, and audio transcription (§3.2, §9.4, §10.1) [C1:17-21; C60:266; C61:140-141; C64:19-161; C79; B43; B52; B55].
- Tempting: claim Native Wallet-Signer Phase 2 enables mainnet broadcast by default or has been verified on physical Ledger/Trezor hardware, or claim promoted Private previews (PQAI Ethereum, SEAL Sepolia, Tacit/STARFISH V2, Zama Sepolia, Aztec `zk.money`) support audited Ethereum mainnet. **False:** Native Wallet-Signer defaults to **local testchain + Sepolia** (`allow_mainnet` opt-in + Clear-Signing confirmation required for mainnet `1`/`42161`/`137`/`8453`), USB HID framing remains protocol/mock-tested only (not yet verified on physical hardware), and all promoted Private previews keep compile-time mainnet locks strictly OFF with heavy prover binaries excluded from the slim `Cloak.app` DMG (§10.1) [B35; B36; B37; B40; B41; B42; B50].
- Tempting: invent `cloak_bench_*` MCP tools or call `cloak yukon` / `cloak pirateface` CLI commands. **Verify:** `cloak bench` exposes **0 MCP tools** everywhere, and neither `cloak yukon` nor `cloak pirateface` CLI exists (while `0.11.5-1517` exposes **129 live Rust MCP tools** + macOS local-only `cloak_aztec_status` across **17 reviewed domains** incl. 6 `cloak_swarm_*`, 6 `cloak_darkbloom_*`, 6 `cloak_yukon_*`, 8 `cloak_poidh_*`, 4 `cloak_antseed_*`, 4 `cloak_zama_*`, and 6 local-only inline Tacit/SEAL tools on Rust) (§4.3, §6.5, §9.4) [B4; B5; B11; B15; B24; B26; B48; B53; B58].
- Tempting: claim `ApprovalBindingV3`, `ObservationBounds` (`ObservationReceiptV2`), `property_matched_route_failover`, `tuf_signed_attestation_pin_updates`, or `paranoid_local_first_consultation` are already marked `"enforced"` in `reference/capability-manifest.v1.json`. **False:** `capability-manifest.v1.json` explicitly tracks 10 capabilities at `statusTier: "implemented"` and 1 (`memory_benchmark_live_gate`) at `statusTier: "enforced"` (§6.6) [B29; B47].
- Tempting: send vision/tools/`response_format` to `mlx-exl3`, or assume `mlx_serve` runs on older macOS. **Text-only & OS-gated:** `mlx_serve` requires Apple Silicon + macOS 26.2+; `mlx-exl3` strictly rejects vision/audio, tools, and `response_format` (§4.3) [C2; C29; C92; B18; B19; B21].
- Tempting: run `cloak serve`, `cloak agents`, `cloak models`, `cloak siwa`, `cloak trust`, `cloak pearl`, `cloak bench`, `cloak home`, or `cloak capabilities` on macOS. **Fails:** macOS bundles the 14-command Swift `cloak` CLI (which includes `mcp-bridge` in `0.11.5-1517`); those 23 subcommands exist only in Windows/Linux Rust `cloak-cli` (36 total) (§8.1) [C37:49-115; C38:13-146; B7; B15; B25; B29; B43; B57].
- Tempting: run `cloak crypto-status` on Windows or Linux. **Fails:** `crypto-status` is macOS Swift-only (§8.1) [C38:109-146].
- Tempting: run `cloak start` on Linux to boot Tor or the gateway. **Fails:** returns `UnsupportedHardware` because Sealed VM launch is unimplemented on Linux; start Tor in Private Cloud or use `cloak serve` / `cloak service install` (§3.2, §8.2) [C61:140-141; C37:1368-1454].
- Tempting: route to `zkapi` on Windows or Linux. **Fails:** `zkapi_supported_on_platform` is `false` on both OSes (and Paranoid Mode honestly discloses this without substituting account-linked APIs) (§3.2, §3.3, §4.2) [C60:266; B44].
- Tempting: issue a Remote MCP lease, open a remote Secrets Broker SSH tunnel, or run `cloak bench submit --yes` in `AnonCloud`. **Blocked unconditionally:** all three require `PrivateCloud` and are blocked in `LocalOnly`, `AnonCloud`, and `Strict Offline Session` (§3.3, §4.3, §6.5, §7.1) [C47; C53; B15].
- Tempting: call `cloak_pack_rehearse_handoff`, `cloak_pearl_propose_run`, `cloak_malibu_*`, `cloak_yukon_*`, `cloak_darkbloom_*`, `cloak_seal_*`, or `cloak_tacit_*` over a `cloak-rmcp-*` Remote MCP lease. **Fails (`403 remote_mcp_tool_forbidden`):** all are local-only (§6.5, §6.6, §9.4, §10.1) [B2; B7; B9; B48].
- Tempting: treat `marimo --sandbox` as OS filesystem or network isolation. **False:** `MARIMO_SANDBOX_HONESTY_NOTICE` explicitly warns that `marimo --sandbox`/`uv` isolates Python packages only (§9.4) [C86].
- Tempting: assume RAILGUN, Zcash, Aztec, SEAL, or Zama mainnets can be unlocked via a runtime environment variable. **False:** all are strictly compile-time locked and excluded from production bundles (§10.1) [C82; B10; B50].
- Tempting: expect `.base.eth` Basenames (ENSIP-10) to resolve over `ens_tor`. **Not yet supported:** `ens_tor` resolves Ethereum Mainnet ENS over Tor only (§10.1) [C81].
- Tempting: send >10,000 characters in a single `user` message (such as a pasted file or diff) to `127.0.0.1:8742`. **Fails with `413 input_too_long`** even on `Local ($0)` (§5.1) [C10:102-103; C14:112-113].
- Tempting: expect masked aliases (`[EMAIL_1]`, `[PATH_1]`, `[ENTITY_1]`) to be restored inside `tool_calls` arguments. **Never happens:** Cloak intentionally blocks rehydration inside `tool_calls` to prevent exfiltration (§6.1, §12.2) [C15:84-105; C19:302-318].
- Tempting: send `X-Cloak-Privacy-Mode: degraded-regex-only` in request headers (`ANTHROPIC_CUSTOM_HEADERS`). **Wrong direction:** it is a **response-only** header emitted by Cloak (§5.1, §6.1) [C7:1136; D2:99].
- Tempting: parse Cloak machine error codes (`security_profile_blocked`, `secret_blocked`, `spend_ledger_corrupted`) out of `/v1/messages` JSON `error.type`. **Stripped:** Anthropic error envelopes flatten Cloak codes into coarse Anthropic types; inspect HTTP status + `error.message` (§5.3) [C11:27-40; C13:110-127].
- Tempting: send an unknown model ID like `claude-sonnet-4-6` to `POST /v1/chat/completions` on `tempo` or `zkapi`. **Returns `404 model_not_found`** — auto alias mapping applies on `/v1/messages`, not `/v1/chat/completions`, for those rails (§5.1) [C7:790-795; C12:535-536].
- Tempting: probe `GET /healthz` on macOS. **Not implemented:** `/healthz` exists only in Rust `cloak-door` (macOS returns `401` unauthenticated and `404` authenticated); use `GET /v1/models` with `X-Cloak-Health-Check: 1` cross-platform (§5.1) [C7:643-644,718-721; C12:885-892].
- Tempting: set `ANTHROPIC_API_KEY=cloak-...` when Claude Code already has a saved `claude.ai` OAuth login. **Collides:** pass `ANTHROPIC_AUTH_TOKEN=cloak-...` to force Bearer auth to Cloak (§5.2) [D2:76-82].
- Tempting: assume the local prompt rewriter (`Qwen 3.5 9B`) redacts PII or secrets. **False:** it paraphrases style only and preserves names, code, identifiers, paths, and numbers verbatim; rely on Private Data Mask or stay on `Local ($0)` (§6.1) [D1:115,124].
- Tempting: assume Local Access (Approved Folders, `MEMORY.md`, Calendar) feeds automatically into Cloak Incognito coding agents. **False:** zero code path exists outside Local AI Chat; use `/v1/context/*` or `/v1/context/mcp` with `PermissionCenter` (§3.1, §6.5) [C4:116; D2:97].
- Tempting: treat `cloak trust verify` as a cryptographic signature check. **False:** `bundleSHA256` is an unkeyed SHA-256 digest (`is_cryptographically_signed() == false`) (§7.3, §12.2) [C35:304-314].
- Tempting: assume `cloak siwa pair` or `cloak siwa exec` in Rust CLI routes through Tor. **False:** Rust CLI currently runs direct HTTPS, unlike desktop UI/FFI (§9.2) [C37:1891-1897; C69:214].
- Tempting: assume Chutes E2EE works anywhere. **Verify:** Chutes E2EE is blocked (`501`) everywhere and is `windows: false`; Windows OpenFace P2P runs via `cloak-win-sandbox` AppContainer (`windows-appcontainer`) when supported; Linux requires kernel ≥6.7 / Landlock ABI v4+ (§3.2, §4.1, §4.3) [C27:59-68; C28:309; C63:79-135; B22].
- Tempting: send `notifications/initialized` to Rust `/v1/context/mcp` and fail hard on `-32601`. **Known Rust gap:** macOS returns `202`, while Rust returns `-32601` (§6.5) [C48:262-263; C49:231-356].

### 11.2 Known stale docs and terminology drift
**For:** all agents

**Understand**
Published web docs (`regents.sh/docs/cloak` [D1], `regents.sh/docs/cloak/claude-code` [D2]) lag live `0.11.5-1517` (`origin/main == origin/beta @ fb5a6bef4`) in several specific ways. Always follow pinned source:

| Topic | Older Web Docs Say (`D1`/`D2`) | Actual `0.11.5-1517` (`fb5a6bef4`) Behavior |
| :--- | :--- | :--- |
| **`POST /v1/responses`** | "returns `HTTP 404`" [D1:198; D2:122] | **Supported on BOTH macOS Swift and Rust `cloak-door`** (used by Codex `wire_api = "responses"`) [C9:50-57; C12:710; C16:12-88] |
| **Gateway & Shield names** | `CloakDoor`, `Secret Tripwire` [D2:3,93] | UI uses **Cloak Incognito** and **Private Data Mask** (code types still use `CloakDoor`/`PrivacyShield`) [C1:10; C4:193] |
| **Security Profile names** | `Local Mac only`, `zkAPI only`, `Cloud allowed` [D1:40-42] | macOS UI uses **Local only**, **Anon only**, **All modes** (raw JSON values remain `localOnly`, `anonCloud`, `privateCloud`) [C4:107-111; C17:212-341] |
| **NEAR E2EE version** | `E2EE v3` [D1:53,81] | Wire protocol in `cloak-near` is **E2EE v4 streaming** (`X-Encryption-Version: 4`, PADMÉ) [C23:1,59; B43] |
| **CLI subcommand count** | 9 macOS subcommands [D2:147-157] | **14** macOS Swift subcommands (incl. `mcp-bridge` in `0.11.5-1517`); Rust `cloak-cli` has **36** subcommands (incl. `pearl`, `bench`, `home`, `capabilities`) [C37:49-115; C38:13-17; B7; B15; B25; B29; B43; B57] |
| **Runtime pack numbering** | 5 packs / informal numbers [C4:75] | Canonical `Manifest.swift` has **8** `RuntimePackID` definitions: `linux_vm`, `vmlx`, `anon_funds_ppv2`, `anon_funds_zcash`, `orbio_incognito`, `anon_funds_aztec`, `anon_funds_zama`, and macOS 26.2+ Seatbelt `mlx_serve` [C76:294-383; C91; C95; B19; B50] |
| **Endpoints beyond chat** | Only `/v1/models`, `/v1/messages*`, `/v1/chat/completions` [D2:122] | Also `/v1/responses`, `/v1/embeddings`, `/v1/decisions`, `/v1/systemone`, `/v1/context/*`, `/v1/context/mcp`, `GET /v1/cloak/paranoid/status`, `POST /v1/completions`, `ANY /v1/context/posture`, Rust `/healthz` & `/v1/cloak/private-pay/*` [C7:703-745; C12:708-728; B2; B7; B44] |
| **Local AI MCP permissions** | Earlier notes flagged unprompted Local AI MCP | All 7 Local AI MCP tools enforce `PermissionCenter` scopes + `confine_local_model_path` [C48; C49; C88] |

---

## 12. Self-Review Checklist (before finishing an agent integration)

### 12.1 How to review a Cloak integration
**For:** all agents

**Practices**
- Before handing back any wiring config, script, MCP setup, or workflow documentation, run through §12.2 first (so you do not misdiagnose intentional Cloak defenses as bugs) and then check every item in §12.3.

### 12.2 Things that look wrong but are intentional (do not flag or "fix")
**For:** all agents

**Understand**
- **Aliases staying masked inside `tool_calls` arguments:** Intentional exfiltration defense (`restoreCompletionJSON` and `IncrementalSseTranslator` only restore prose) [C15:84-105; C19:302-318].
- **Buffered SSE pauses before first token on macOS and on Tor/NEAR/Phala/zkAPI/Boundless rails:** Intentional so alias restoration and `SpendLedger` settlement finish atomically before emitting SSE frames [C7:1128-1136; C12:1443-1516].
- **`cloak models unload` returning exit code `1`:** Intentional honesty — a one-shot CLI cannot guarantee unloading a daemon it does not own [C37:997-1005,2067-2071].
- **`403 permission_forbidden` on `/v1/context/financial`, `/v1/context/publish`, and (`origin/beta`) `/v1/context/posture`:** Permanently hard-blocked scopes, never grantable [C48:73-76; C50:19-46; B2; B3].
- **`409 policy_epoch_drift` and `409 handoff_tampered_or_stale`:** Intentional protective invalidation (`Pending -> Stale`) whenever D1–D6 security posture drifts or a committed handoff pack changes on disk [B2].
- **`503` strict non-downgrade on enclave routes (`requiresStrictPrivacyBoundary`):** `.near`, `.phala`, `.orbioIncognito`, `.openGradientPrivate`, and `.openGradientVerified` block the request rather than silently downgrading to a lower-privacy rail [C7].
- **`422 capability_unsupported` on `orbio_incognito` streaming, tools, vision, or multi-role:** Intentional strict boundary with zero silent downgrade to `orbio_gateway` [C7:862-864; C26:25-45].
- **`501 chutes_e2ee_not_configured` and `501 upstream_crypto_spec_required`:** Intentional protective blocks when Chutes E2EE lacks live ML-KEM-768 negotiation or Bio/Molecule hits an `UnverifiedProtocolEnvelope` [C27:59-68; C85].
- **`400 malibu_unsupported_n`:** Intentional rejection when `n > 1` is sent to Malibu [B9].
- **`cloak trust verify` printing `"NOT CRYPTOGRAPHICALLY SIGNED"`:** Intentional honesty because `bundleSHA256` is an unkeyed SHA-256 integrity digest [C35:304-314; C37:1324].
- **Four separate Base wallets (`venice`, `surplus`, `opengradient`, `taskmarket`):** Intentional address isolation to prevent cross-rail correlation [C4:170; D3:13-28].
- **Local prompt rewriter keeping file paths, identifiers, and code verbatim:** Intentional so technical prompts remain accurate; use Private Data Mask for redaction [D1:115,124].

### 12.3 Six-point integration review checklist
**For:** all agents

**Test**
1. **OS and binary check:** Verified host OS (`scripts/cloak_probe.py --json`), confirmed macOS vs. Windows/Linux feature parity (§3.2), and used only CLI subcommands and MCP tool names verified on that OS/branch (§6.5, §8.1).
2. **Privacy & secret boundary check:** No `cloak-*` keys, `cloak-rmcp-*` tokens, provider keys (`sk-prl-infapi-...`, `MAL1-...`), or seeds appear in tracked files or output; `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` set for Claude Code; `ANTHROPIC_AUTH_TOKEN` noted if OAuth is active; `cloak scrub --check` or `--staged` passes cleanly (§5.2, §6.3).
3. **Rail & Security Profile check:** Chosen rail walked through §4.2 (or `scripts/route_advisor.py [--include-beta] [--offline]`), permitted by the user's active Security Profile & Strict Offline Session (§3.3), and its plaintext/linkability leaks explained to the user (§4.1).
4. **Protocol & limits check:** Client targets `127.0.0.1:<port>` without `Origin`/`Sec-Fetch-Site: cross-site`, avoids `store: true`, `n > 1`, and remote image URLs, handles the 10,000-character per-user-message cap, handles `409 policy_epoch_drift` by re-reading `PolicySnapshot`, and handles un-rehydrated aliases in `tool_calls` (§5.1, §6.1, §6.6).
5. **Spend & approval safety check:** Reasonable `max_tokens` and spend caps in place (§7.2); no autonomous wallet, bridge, Taskmarket/Arkhai/Molecule/Malibu consequential action, or SIWA consequential write without human biometric confirmation (§9.2, §9.3, §9.4, §10.1); `references/beta-and-audit-risks.md` consulted if funds are touched.
6. **Zero-spend live verification:** Verified `GET /v1/models` with `X-Cloak-Health-Check: 1` (and `POST /v1/messages/count_tokens`, `cloak mcp-proxy --print-config`, or `cloak demo firewall` where relevant) before spending cloud tokens (§5.2, §6.4).

---

## 13. Problems with this skill and reporting

### 13.1 Reporting Cloak bugs vs updating this skill
**For:** all agents

**Practices**
- For **suspected security vulnerabilities** in Regents Cloak itself, follow `SECURITY.md` [D8] — never disclose unpatched security bugs in a public GitHub issue, Patchbay thread, PR, or this skill.
- For **non-security Cloak bugs or platform-parity feedback**, report with exact OS, Cloak version/build, release tag, and sanitized evidence via GitHub Issues (`regents-ai/cloak`) or Patchbay (`regents.sh/patchbay/cloak`) [C1:295; W3].
- For **corrections or updates to this skill** (new Cloak releases, new Windows/Linux parity milestones, changed endpoints or CLI flags), switch to the `cloak-maintainer` skill (`skills/cloak-maintainer/SKILL.md`), verify every changed claim against pinned `regents-ai/cloak` source, regenerate `CONTENTS.md`, and run `bash tools/check-all.sh --ci`.

---

## Appendix A. Glossary

- **All modes** [`privateCloud`, Cloud allowed]: Default Security Profile allowing all 20 inference routes (1 local + 19 cloud incl. `pearl`, `malibu`, and `antseed`), wallets/bridges, Remote MCP, SIWA pairing, and serving (§3.3; §4.1).
- **Anon Inference** [`zkAPI`, `DoorRoute::Zkapi`]: macOS-only cloud rail using a 30-day Ethereum Mainnet ETH deposit in a guest LUKS2 disk to mint fresh one-time zero-knowledge spend tickets per turn over Tor (§4.1; §4.2; §10.2).
- **Anon only** [`anonCloud`, zkAPI only]: Security Profile permitting only `local` and `zkapi`, with Tor, Cover Traffic, and local prompt rewriting locked ON; blocks Remote MCP, remote Secrets Broker tunnels, and Notebook network access (effectively local-only on Windows/Linux where `zkapi` is unsupported) (§3.3; §3.2).
- **Antseed Colony** [`DoorRoute::Antseed`, `antseed_buyer`, `cloak_antseed_*`]: Native zero-app peer inference & worker surface (`0.11.5-1517`) with 4 MCP tools (`cloak_antseed_propose_action` enforcing `WriteDrafts` & caller-principal binding), `ApprovalBindingV3`, and explicit non-private plaintext seller disclosure (§4.1; §6.5; §9.3).
- **`app_platform`** [`DOMAIN_REGISTRY`, `mcp-authz-matrix.v1.json`, `domainGrants`]: Unified Rust FFI/MCP layer (6 FFI ops; **17 reviewed domains** in `mcp-authz-matrix.v1.json` with `remoteAllowedByDefault: false`, **129 live Rust MCP tools** + macOS local-only `cloak_aztec_status` on `0.11.5-1517`) (§6.5).
- **`ApprovalBindingV3`** [`approval_contract.rs`, `exact_effect_approval_binding_v3`]: Exact-effect approval contract across Rust/Swift/Go/iOS/Android; `capability-manifest.v1.json` tracks it at `statusTier: "implemented"` (§6.6; §11.1).
- **Apps Radial Command Wheel** [`Ask`, `Local`, `Cloud`, `Private`, `Work`, `Regents`]: Cross-OS 6-sector navigation wheel (`0.11.5-1517`) with Regents deep-nav and double-enforced Strict Offline Session guards (§3.2; `product-stories.md`).
- **Arkhai SCM** [`cloak_arkhai_*`, `UnpinnedLocalSimulation`]: Compute-deal domain with 6 remote-safe MCP tools, Alkahest escrow supervision, dedicated `WalletKind::Arkhai`, two-step JCS + Touch ID approval, blocked `live_broadcast`, and macOS cockpit UI (§9.4; §6.5).
- **Aztec Private** [`zk.money`, `anon_funds_aztec`, `cloak_aztec_status`]: macOS sandbox/testnet preview UI & logo shipped in `0.11.5` Private with on-demand `anon_funds_aztec` runtime pack pipeline and macOS local-only `cloak_aztec_status` Action Graph MCP tool (`aztec_zkmoney` in `mcp-authz-matrix.v1.json`); heavy prover binaries (`cloak-aztec-helper`, `barretenberg`, `aztec-pxe`, `bb`, `bn254_g1.dat`) remain strictly excluded from slim `Cloak.app`, and `CLOAK_AZTEC_MAINNET_AUDITED` remains compile-locked OFF (§3.1; §6.5; §10.1).
- **`BioEmu2-MLX`** [`bios-labs/BioEmu2-MLX`]: Local Apple Silicon protein-ensemble model (2.0 GB / 10.7 GB RAM, 16 GB+ Mac) integrated with Bio/Molecule v2 multi-`MODEL` PDB RMSD `ParsedPDBBackbone` and a starter marimo notebook (§4.3; §9.4).
- **Boundless** [Tempo, `tempo`, MPP]: Accountless cloud rail paying Tempo `USDC.e` via HTTP 402 Machine Payments Protocol over Tor; serves real Anthropic Claude models (§4.1; §4.2).
- **`cloak capabilities`** [`capability-manifest.v1.json`]: 36th Rust CLI subcommand inspecting live Cloak capabilities (`50/233` TLA+ models, 20 routes, 11 capabilities) and explicit `"enforced"` vs. `"implemented"` status tiers (§6.6; §8.1).
- **`cloak home`** [Personal Agent Home Stage 3]: 35th Rust CLI subcommand managing packs, Proposals Inbox (`--all-domains`), staged drafts, `--proposal-hash`/`--epoch` owner approvals, jobs, and Ed25519 receipts (§6.6; §8.1).
- **Cloak Local Benchmarks V1** [`cloak bench`, `cloak-bench/1`]: Offline loopback benchmark suite (`speed-mem-v1`, 12-case `tool-call-v1`) on macOS SwiftUI and Rust CLI (`run|list|inspect|verify|submit`, Ed25519 JCS receipts, 0 MCP tools, clearnet submit blocked in `LocalOnly`/`AnonCloud`/`Offline`) (§4.3; §8.1; §9.4).
- **`cloak-win-sandbox`** [Windows AppContainer Sandbox, `spawn_in_appcontainer`]: Shared Windows AppContainer confinement with handle-pinned non-reparse ACLs and WFP UDP drop for Cloak Agent v1 (`cloak-agent-client`), `cloak-share-worker` (OpenFace P2P), Orbio, and Privacy Pools (§3.2; §4.3; §6.6).
- **Cloak Agent v1** [`cloak-agent`, `cloak-agent-client`, Nanocode Pi worker]: Cross-OS isolated agent worker (`0.11.5-1517`) with native `llama-worker` structured tool calling across all 10/10 built-in `.llama` models, `ApprovalBindingV3` review rows, live `PolicyEpochStore::observe` sync, and macOS Seatbelt / Linux Landlock / Windows AppContainer confinement (§3.2; §6.6).
- **Cloak Incognito** [CloakDoor, `cloak-door`, localhost gateway]: Localhost-only (`127.0.0.1:8742`) OpenAI, Anthropic, Responses, Completions (Pearl), Embeddings, Decisions, Paranoid Status, and Local Context HTTP gateway (§5.1; §3.1; §11.2).
- **Cloak Mesh** [`cloak mesh`, `cloak-handoff`]: Remote GPU host pairing over TLS 1.3 + Ed25519; forbidden under `localOnly`; note `transport_spki_pin_verified()` is currently `false` (§9.3; §4.3).
- **Cloud Receipt Bundle** [`cloak trust verify`, `CloudReceiptBundle`, `PhalaSummary`, `ObservationBounds`]: Schema `v1..=v2` canonical `0600` redacted JSON audit export with unkeyed SHA-256 integrity digest (not a cryptographic signature), Phala parity, and optional `ObservationBounds` (`implemented`) (§7.3; §12.2).
- **`.cloakvault`** [Wallet Recovery Vault]: Portable PBKDF2-HMAC-SHA512 (600k) + ChaCha20-Poly1305 backup covering **9** operating EVM wallet kinds (`venice`, `tempo`, `arc`, `surplus`, `opengradient`, `taskmarket`, `poidh`, `arkhai`, `imd`); excludes chats, API keys, zkAPI guest disk, shielded EVM seeds, Aztec Keychain DB keys, and Zcash seeds (§10.2; §10.1).
- **Darkbloom 10x** [`--me-first`, `CloakDarkbloom`, `cloak_darkbloom_*`]: macOS 27+ 4-tab Apple Silicon serving console with Autopilot/`MemoryGovernor`, 6 local-only `cloak_darkbloom_*` MCP tools, and immediate offline/profile stops (§9.3; §3.2; §4.3; §6.5).
- **`ens_tor`** [Base/L2 Tor ENS]: Tor-only Ethereum Mainnet ENS resolver for Base/L2 sends (`ens tor_required`, CGNAT/IPv4-mapped IPv6 SSRF guard, zero CLI/MCP surface, `.base.eth` ENSIP-10 unsupported) (§10.1).
- **ExpiryGuard**: Background monitor alerting on zkAPI 30-day deposit expiry at days 20, 25, 28, and 29 with optional day-27 auto-withdraw while awake (§10.2; §3.2).
- **IMD** [`cloak_imd_*`, `imd.quarantine_preview`, `WalletKind::Imd`]: Phase 2C+2D work domain with 8 Tor-routed MCP tools, dedicated `WalletKind::Imd` + Clear-Signing + bounded Permit2 paid checkout, native virtualized scrolling, and `MACOS_ONLY` UI (§9.4; §6.5).
- **Local Access**: Opt-in local-only sources (Approved Folders, `USER.md`/`MEMORY.md`, attachments, Voice Notes, Calendar/Reminders/Contacts) wired strictly into Local AI Chat with zero path into cloud Chat or Cloak Incognito LLM inference (§3.1; §6.5; §11.1).
- **Local Context API** [`/v1/context/*`, `/v1/context/mcp`, `cloak mcp-bridge`]: `PermissionCenter`-gated localhost REST and Streamable HTTP MCP interface exposing **129 live Rust tools** + macOS local-only `cloak_aztec_status` across **17 reviewed domains** on `0.11.5-1517` (§6.5; §6.2).
- **Local only** [`localOnly`, Local Mac only, Local PC only]: Strictest Security Profile permitting only `local` inference and hard-blocking all cloud routes, wallets, Remote MCP, remote Secrets Broker tunnels, live PQC TLS probes, Notebook network access, and P2P (§3.3; §4.2).
- **Local Post-Quantum Audit** [`cloak-core::pqc_audit`, `pqc-audit-catalog.v1.json`]: Offline-first audit nested under `Local → Secrets & SSH` inspecting OpenSSL, OpenSSH `KexAlgorithms`, runtimes, and manifests with zero egress by default, plus opt-in `X25519MLKEM768` live TLS checks blocked under `Local only`/Offline (§7.1; §3.2).
- **Malibu** [`DoorRoute::Malibu`, `cloak_malibu_*`, `WorkHostPrimitives`]: Non-TEE cloud rail (`glm-5.3-flash-uncensored`, `n=1`, Keychain-only, pre-beta credits) plus 2 local-only MCP tools (`remote_safe: false`) and hardened staged installer (`MACOS_ONLY` UI) (§4.1; §9.4).
- **marimo Notebooks** [`cloak_notebook_*`, `NotebookNetworkPolicy`]: Reactive Python notebooks (`marimo==0.26.1`) with 13 MCP tools, `MACOS_ONLY` UI, and `MARIMO_SANDBOX_HONESTY_NOTICE` (§9.4; §6.5).
- **MCP Firewall** [`cloak mcp-proxy`]: Stdio JSON-RPC 2.0 proxy blocking outbound secrets (`-32001`), mutating/denied tools (`-32002`), unredactable inbound secrets (`-32003`), and semantic exfiltration/prompt injection (`-32004`) (§6.4; §6.2).
- **`MemoryGovernor`** [4-state cancel, `memory_governor.rs`, 5-tier priority]: Unified single-active heavy-model governor preventing overlapping heavy local loads and holding the lease across 4-state cancellation until child termination (`statusTier: "implemented"` in `capability-manifest.v1.json`) (§4.3; §6.6).
- **`mlx_serve`** [`MlxServeManagedRuntime`, `v26.12.4+`, `managedMlxServe`]: Optional Seatbelt-confined macOS 26.2+ Apple Silicon runtime pack (`HF_HUB_OFFLINE=1`, strict model echo, `LoopbackSSEStream`, `MemoryGovernor` 4-state cancel) alongside `oMLX`, `mlx-exl3` (text-only), `oQh` v1/v2, and `smoke-v2` (§3.1; §4.3).
- **Native Desktop Wallet-Signer** [`clear_sign.rs`, `safe_vault.rs`, `defi_modules.rs`, `WalletClearSignSheet`, `WalletAllowanceView`, `WalletSignerToolsPanel.tsx`]: EF ERC-7730 clear-signing with tamper lock, Tor ERC-20 allowance scan & live EIP-1559 revoke broadcast (local/Sepolia default, explicit `allow_mainnet` opt-in), Safe v1.4.1 `MultiSendCallOnly`/Zodiac Roles/7-day recovery + live `execTransaction`, 4 native local DeFi modules (Morpho, Lido/Rocket Pool, CoW Standing Orders, ENS), macOS SwiftUI & Win/Linux Tauri parity, and USB-only protocol-tested Ledger/Trezor HID framing — zero `mkcert`, zero `/etc/hosts`, zero webview (§10.1; `beta-and-audit-risks.md`).
- **NewmeanPII** [Smart masking, Neural PII]: Opt-in 12.1 MB on-device NER model blocking on error (`503 neural_pii_unavailable`) unless degraded regex-only fallback is enabled (emits `X-Cloak-Privacy-Mode: degraded-regex-only`) (§6.1; §5.3).
- **`ObservationBounds`** [`ObservationReceiptV2`, `CloudReceiptBundle` v2]: Bounded telemetry receipt contract (`statusTier: "implemented"` in `capability-manifest.v1.json`) (§6.6; §7.3).
- **OpenFace 10x Hub** [ModelTorrent, `cloak-share-worker`, `cloak_swarm_*`]: Multi-mirror HTTPS + Tor v3 `.onion` + offline ETag snapshot + HF cache export, D10 CoW cross-seeding, official orgs/typosquat guard, **6 `cloak_swarm_*` MCP tools**, and opt-in P2P confined by macOS Seatbelt, Linux Landlock ABI v4+ (≥6.7), or Windows AppContainer (`cloak-win-sandbox`) (§4.3; §3.2; §6.5).
- **Orbio Incognito** [`orbio_incognito`, Pack 5]: Zero-network sandboxed attested E2EE worker supporting single-turn text only (`422 capability_unsupported` on streaming/tools/vision/multi-role; never fails over) (§4.1; §4.2; §12.2).
- **Paranoid Mode** [`set_paranoid_mode`, `GET /v1/cloak/paranoid/status`, `Consult Remote (Abstract)`]: 1-click Cycle 5.1 posture lock across macOS, Windows 11, and Linux locking `AnonCloud`/Tor + bounded `16 MiB`/`60`-request Cover Traffic + mandatory Prompt Rewriting + SHA-256 wire gate with side-by-side preview and interactive **Remove** controls (Strict Offline remains strictly stronger) (§3.3; §5.1; §6.6).
- **Pearl Inference** [`DoorRoute::Pearl`, `cloak_pearl_*`, `cloak pearl`, Pearl v2]: Cloud rail adding `POST /v1/completions`, persisted Global/EU/Custom residencies & `pearl_tor`, `422` capability guards, 4 MiB SSE cap, macOS workspace SSE streaming & JSON repair, zero cross-provider failover, 6 MCP tools (`remote_safe: true`, `remote_propose_safe: false`), and Rust CLI subcommand (§4.1; §9.4; §8.1).
- **PermissionCenter**: Owner-only grant store governing 5 grantable scopes and 3 permanently hard-blocked scopes (`read_financial_info`, `external_publication`, `modify_security_posture`) plus temporary inference budget holds (§6.5; §6.6; §12.2).
- **Personal Agent Home** [`cloak_pack_*`, `agent_home.*`, `cloak home`]: Stages 1–3 control plane with 8 canonical `CloakControl` DTOs, `PolicyEpoch` automatic drift invalidation, `ANY /v1/context/posture`, and LocalOnly two-agent handoffs (§6.6; §6.5; §9.3).
- **Pirate Face** [`pirateface.co`, `cloak.pirateface.lookup.v1`]: Spotlight, multi-quant, rescue, and reverse SHA-256 lookup with anti-TOCTOU fingerprinting; upgrades to `OpenFaceWitnessAttested` only on full local OpenFace snapshot match (§4.3).
- **POIDH** [`cloak_poidh_*`, `WalletKind::Poidh`, POIDH M2+]: On-chain v3 bounty verification, local proof preflight, `pendingWithdrawals`, dedicated `WalletKind::Poidh` custody, and 8 `cloak_poidh_*` MCP tools (§9.4; §6.5).
- **`PolicyEpoch`** [`PolicyEpochStore`, `409 policy_epoch_drift`]: Monotonic counter + JCS `posture_hash` over D1–D6 dimensions; any posture change atomically marks pending Personal Agent Home proposals `Stale` (§6.6; §12.2).
- **PQAI Ethereum** [`hegota-devnet-0`, `EIP-8182`]: Promoted `0.11.5` public Devnet preview in Private with live `hegota-devnet-0` manifest and offline `EIP-8182` verifier (§10.1; `beta-and-audit-risks.md`).
- **Private Data Mask** [Secret Tripwire, Privacy Shield]: Pre-send secret detector, invisible-Unicode stripper, and reversible alias masker that structurally never rehydrates aliases in `tool_calls` (§6.1; §11.2; §12.2).
- **Remote MCP lease** [`cloak-rmcp-*`, `domainGrants`]: Time-limited (5–480 min, 32 active cap, `privateCloud` only — blocked in `localOnly`, `anonCloud`, and Offline) token restricted to remote-safe MCP domains over SSH/Tailscale with 4 MiB cap and strict response secret scrubbing (`-32003` `remote_mcp_redaction_failed` on error) (§6.5; §6.2).
- **SEAL Phase 3** [`seal.*`, `cloak_seal_*`, `CLOAK_SEAL_MAINNET_AUDITED`]: Promoted `0.11.5` public Sepolia-only post-quantum hash-based SNARK preview in Private (zero ASPs, zero viewing keys, 7-day reclaimable default, 6 `seal.*` FFI ops, 3 local-only `cloak_seal_*` MCP tools in Rust `cloak-door`, macOS `sandbox-exec` + Tor bridge, mainnet lock OFF, helper binary never bundled in `Cloak.app`, requires `0600` encrypted backup beyond 24 words) (§10.1; §6.5; `beta-and-audit-risks.md`).
- **Sealed Linux VM Agent Box** [`Pi` agent, `cloak-runner`, Pack 1]: NIC-less ephemeral Linux microVM (`vsock:9050` Tor-only egress, `vsock:8742` Cloak Incognito, `cloak-session-guard.ts`) — full on macOS, partial Hyper-V on Windows, unavailable on Linux (§9.1; §3.2; §6.2).
- **Secrets & SSH Broker** [`op-remote`, `git-ssh-sign`, `op-broker`]: Host-side 1Password, Git signing, and OpenSSH 8.9+ hostbound timed SSH broker behind Touch ID (macOS), Windows Hello (Windows), or `SO_PEERCRED` + Polkit (Linux); remote tunnels blocked in `LocalOnly`/`AnonCloud`/`Offline` (§7.1; §3.2; §6.2).
- **SIWA** [`cloak siwa`]: Offline-generated secp256k1 agent identity with RFC 9421 signing and 6 typed `SiwaServiceAction` grants (zero arbitrary byte signing) (§9.2; §6.2).
- **Spend Guardrails** [`SpendLedger`, `spend_ledger_corrupted`]: Strict USD spend caps (`$0.50`/call, `$5`/day, `$50`/month defaults) with `max_tokens` capping and corrupt-ledger quarantine (§7.2; §5.3).
- **Tacit / STARFISH V2** [`cloak_tacit_*`, `cloak_starfish_verify_archive`, `starfish_live.rs`]: Promoted `0.11.5` public preview in Private with zero-key, Tor-only, read-only 4-chain ERC-8810 inspection, offline STARFISH V2 archive verifier (no SP1/Ziren ZK checks), 3 local-only MCP tools, and `PrivateFundsLifecycle` teardown (§10.1; §6.5).
- **Taskmarket** [`cloak taskmarket`, `cloak_tm_*`, Taskmarket 10x Workbench]: Propose-only bounty/work workbench (`0.11.5-1517` zero-badge-soup hierarchy, Action-Graph readiness, native virtualized scrolling) backed by isolated Local Chat drafts and a 3-layer Two-Way Disclosure Firewall (§9.3; §6.5).
- **Unified Proposals Inbox** [`app_platform.pending_proposals`]: Read-only `O_NOFOLLOW` scanner (4 MiB cap, `PendingProposalStatus`) aggregating pending human approvals across local stores (§6.5).
- **Yukon Research Workbench** [`yukon.read`, `cloak_yukon_*`]: Phase 2–3 Supervised Review benchmark workbench with Wave C native virtualized scrolling, lossless decimal leaderboard, frozen candidate staging (`ApprovalBindingV3`), offline `labinius.fast` check, scrubbed ledger exports, Windows/Linux Work tab parity, and 6 local-only `cloak_yukon_*` MCP tools (still 0 `cloak yukon` CLI) (§9.4; §6.5; §11.1).
- **Zama v1** [`cloak_zama_*`, `anon_funds_zama`, `CLOAK_ZAMA_MAINNET_AUDITED`]: Promoted `0.11.5` public Sepolia-only confidential ERC-7984 preview in Private with 4 `cloak_zama_*` MCP tools, optional `anon_funds_zama` runtime pack (`zama-worker` excluded from slim `Cloak.app`), and mainnet lock OFF (§10.1; §6.5; `beta-and-audit-risks.md`).
