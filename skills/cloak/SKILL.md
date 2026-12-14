---
name: cloak
description: "Use when configuring, routing, automating, reviewing, or troubleshooting AI agents with Regents Cloak (0.10.10 Stable, live 0.11.0-1188 Mac Beta, & Cycle 4 origin/main): Cloak Incognito (127.0.0.1:8742), 14 coding-agent wirers, Private Data Mask, cloak mcp-proxy, Local Context API & app_platform MCP (87 live tools across 13 domains incl. cloak_yukon_* & cloak_poidh_*), Personal Agent Home (PolicyEpoch, cloak home, Proposals inbox), cloak capabilities, cloak scrub, Secrets & SSH Broker, cloak siwa, cloak pearl, cloak bench, Local AI Stage 1B, Windows AppContainer (cloak-win-sandbox), OpenFace v0.4.0, POIDH M2, Pearl v2, Bio/Molecule v2, Native Wallet-Signer Phase 2 (ERC-7730 clear-signing, live revoke/Safe v1.4.1 execTransaction, 4 local DeFi modules, USB HID), dev-gated SEAL, Human-First UX & 18-route product stories, or OS parity. Use even when the request only names CloakDoor, a Cloak error code, or a cloak CLI subcommand. Not for building Cloak itself, bypassing Security Profiles or biometric gates, or extracting private keys."
---

# Use Regents Cloak as an Agent

This skill helps you connect, operate, review, and troubleshoot AI agents using Regents Cloak (`0.10.10` Stable, live `0.11.0-1188` Mac Beta, and Cycle 4 `origin/main`) safely and accurately across macOS, Windows 11, and Linux. It holds what scattered docs do not: which inference rail and tool boundary to choose and why, what each choice reveals and to whom, exact macOS vs. Windows/Linux gaps, which CLI flags, HTTP routes, FFI ops, and MCP tool names actually exist on live **`0.11.0-1188` Mac Beta** (`9393eabc`, promoting all 17 Section 3 waves: 19 providers, **87 live MCP tools** across 13 reviewed domains in `mcp-authz-matrix.v1.json`, **36 Rust CLI subcommands** incl. `cloak home` & `cloak capabilities --json`, 7 macOS runtime packs, **47/219 TLA+ models**, Windows AppContainer `cloak-win-sandbox`, and honest `"implemented"` vs. `"enforced"` tiers in `capability-manifest.v1.json`) and Cycle 4 **`origin/main @ 70980837`** (Human-First Notebook UX & app-wide selectable text, Work `/break-ui` across 11 tabs, Windows/Linux Human-First sweep, Track 2 Native Desktop Wallet-Signer Phase 2 live revoke/Safe v1.4.1 `execTransaction`/4 local DeFi modules across macOS SwiftUI & Win/Linux Tauri, and dev-gated Track 1 SEAL Sepolia rail), which common habits fail, and how to verify an integration without spending funds. In this skill "the user" is the person whose machine runs Cloak; "the agent" is you or the coding/autonomous client being wired through Cloak.

**Platform stability rule:** The **macOS** build (native SwiftUI/AppKit on Apple Silicon; Stable `0.10.10-919`, live Beta `0.11.0-1188`, Cycle 4 `origin/main`) is the primary and **most stable** build of Regents Cloak, shipping with Apple notarization, Sparkle delta updates, and all 7 on-demand runtime packs (`vmlx`, `linux_vm`, `anon_funds_ppv2`, `anon_funds_zcash`, `anon_funds_aztec`, `orbio_incognito`, plus macOS 26.2+ Seatbelt `mlx_serve`). **Windows 11** (`windows-0.11.0-beta.1`) and **Linux** (`linux-0.11.0-beta.1`) run on the shared Rust + Tauri v2 shell as fast-follow prereleases; they can lag behind macOS releases and do not support several features (such as `zkAPI` Anon Inference, Apple MLX/`vmlx`/`mlx_serve`, on-demand runtime packs, Sealed VM launch on Linux, Aztec Stage 1A–1C, SEAL dev-preview, AppleScript/Shortcuts, Darkbloom Earn, and macOS-only Science/Notebook/Arkhai/Pearl/IMD/Malibu Work UIs — note `0.11.0-1188` / `origin/main @ 70980837` adds Windows AppContainer `cloak-win-sandbox`, cross-platform Yukon Work tab parity, the Windows/Linux Human-First Simplicity sweep, and Tauri v2 parity for Track 2 Clear-Signing, live revoke, Safe Vault, and the 4 local DeFi modules). Never assume a macOS capability exists on Windows or Linux — and never assume a Rust `cloak-cli` subcommand exists in macOS's bundled Swift `cloak` CLI (§3.2, §8.1).

You MUST read the whole of this file before following any pointer into `references/`, because its rules apply to every task and its task table lists every section a task needs, so reading only the first match misses rules that change the answer.

## How the skill is laid out

Paths are relative to this skill's directory.

- `SKILL.md`: this page.
- `references/full-skill.md`: the complete skill body. Never read it whole; read only the line ranges you need.
- `references/CONTENTS.md`: every section, subsection, role heading, and decision-graph node, with its link and line range.
- `references/bibliography.md`: one line per pinned Cloak source file or external reference (`[C##]` baseline, `[B##]` `0.11.0-1115`, live `0.11.0-1188` Mac Beta `9393eabc`, & Cycle 4 `origin/main @ 70980837`, `[D##]`, `[W##]`).
- `references/beta-and-audit-risks.md`: beta audit status, wallet custody boundaries, zkAPI 30-day contract expiry/pause risk, Native Wallet-Signer preview/USB limits, Aztec/SEAL/RAILGUN/Zcash mainnet locks, Tacit dev-preview gates, and platform security caveats. Open it whenever the user handles real funds, wallets, bridges, Private Funds, or asks about audit posture or threat-model limits (§10.1).
- `references/product-stories.md`: compact, citation-verified Human + Agent Product Stories & Route Guide across all 18 Cloak routes, plus Cloak's **Human-First Simplicity** UX separation rule and 4-state honesty matrix. Open it when explaining Cloak workflows to humans, mapping plain UI routes to agent/MCP tools, or checking what is live vs. preview vs. dev-gated.
- `scripts/`: two stdlib-only Python helper scripts (see Scripts).

## How to find things

- For any topic, first grep `references/CONTENTS.md` (`grep -i 'mcp' references/CONTENTS.md`), then grep the glossary (Appendix A), and read the subsection ranges they give.
- For an exact HTTP error code, JSON-RPC code, MCP tool name, DTO, header, or CLI subcommand, grep `references/full-skill.md` directly: `grep -nF 'policy_epoch_drift' references/full-skill.md`. Then go up to the subsection heading and read the labels that bear on the question.
- Wherever `§` appears in this skill, it means a section of `references/full-skill.md`: `§5` is section 5 and `§5.1` is subsection 5.1. Get a subsection's exact line range with `grep '\[§5\.1 ' references/CONTENTS.md`, then read only those lines with `sed -n 'START,ENDp' references/full-skill.md`.
- To look up a term (including legacy names such as "CloakDoor", "Secret Tripwire", or "Local Mac only"), grep the glossary: `grep -in '^- \*\*[^*]*cloakdoor' references/full-skill.md`.
- To collect anti-patterns for a workflow, grep the one-line Tempting entries: `grep -n '^- Tempting:' references/full-skill.md`.
- A citation such as `[C12:80-115]` or `[B5:1222-1308]` means entry C12 or B5 with its line range. Look up its pinned GitHub URL with `grep '^- B5 ' references/bibliography.md`. Where old docs or training data disagree with pinned Cloak source (`origin/main @ c699dcd9` and `0.11.0` Beta commits), pinned source wins (§11.2).

## How to read the body

- Every subsection opens with a **For** line naming which agent roles need it (`all agents`, `coding agents`, `autonomous/headless`, `MCP/tool integrators`, `Work/wallet operators`). Skip subsections that do not apply to your task.
- Bullets sit under fixed labels, in this order: **Understand** (verified facts, no instructions), **State of play** (history, known gaps, expected changes), **Rules** (firm lines: breaking one breaks privacy, funds, or execution), **Practices** (defaults to follow unless you have a stated reason), **Opinions** (considered judgements where alternatives exist), **Watch out** (catches, OS divergences, and `Tempting:` anti-patterns), **Ask** (questions only the user can answer, with what each answer selects), **How to decide** (real choices and what settles them), **Options** (viable designs with trade-offs and a **Default** or "No default"), **Leaks** (what each choice reveals, and to whom), **Example**, **Platform gaps** (macOS vs. Windows vs. Linux differences), **Build** (exact commands, headers, schemas, and steps), **Test** (zero-spend and live checks), and **See** (source citations and related sections). §1.1 defines every label.
- Read across the labels of any relevant subsection, not only the line your grep hit: a Rule, Watch out, or Platform gap a few lines away often changes the answer.
- Pointers come in two strengths. Consider following ordinary `§` pointers and `See` lines. A mandatory pointer has the form "When you <situation>, you MUST read §x.y "<title>" in full": when its condition holds, read that whole subsection (or, for a decision graph, its "How to use it" and every node on your path) before acting.
- Sub-bullets use `Why:`, `Background:`, `Example:`, `Fits when:`, `Leaks:`, and `Ways:`.
- Decision graphs (§4.2 for inference rail choice, §6.2 for tool/context/secret boundary choice) open with "How to use it". Read that first and walk one node at a time rather than reading the whole graph.

## Rules for every task

- Check the host OS, installed `cloak` binary, and active Security Profile / Strict Offline Session before choosing a rail, CLI subcommand, or MCP tool; run `python3 scripts/cloak_probe.py --json` when you have shell access on the host (§3.2, §8.1).
- Respect the user's active Security Profile (`localOnly`, `anonCloud`, `privateCloud`), `Strict Offline Session`, and Firewall preset (`Standard`, `Strict`, `Paranoid`, `Custom`): never instruct or script widening a Security Profile, bypassing `PolicyEpoch`, disabling Private Data Mask, or bypassing Tor, Spend Guardrails, `PermissionCenter`, or biometric approval gates without explicit user confirmation (§3.3, §6.6, §7.2).
- Default to the most private rail that satisfies the task's actual capability needs (`Local ($0)` first, then attested E2EE or unlinkable `zkAPI` on macOS, then ZDR/Tor rails); never send sensitive code or local records to a cloud rail merely because it is convenient (§1.3, §4.1, §4.2).
- Never print, log, echo, commit, or write raw `cloak-<64 hex>` keys, `cloak-rmcp-<64 hex>` tokens, provider API keys (`sk-prl-infapi-...`, `mp_...`, `MAL1-...`), `.cloakvault` passphrases, or wallet private keys into tracked files, shell history, or chat output (§5.2, §6.3, §9.4, §10.1).
- Never fabricate MCP tool names, CLI subcommands, or enforcement claims: verify against §6.5, §6.6, §8.1, and §10.1 (for example, OpenFace/Swarm/Pirate Face and Cloak Local Benchmarks V1 expose **zero** MCP tools; `cloak_yukon_*` [4 local-only] and `cloak_poidh_*` [4 read-only] are live in `0.11.0-1188`, with still 0 `cloak yukon` CLI subcommands; macOS Swift `cloak` has 13 subcommands vs. Rust `cloak-cli`'s 36 on `0.11.0-1188` / `origin/main` incl. `home` and `capabilities`; Track 2 Native Wallet-Signer Phase 2 [`161e9292`..`25f850c5`] ships live EIP-1559/revoke/Safe `execTransaction` broadcast defaulted to local testchain + Sepolia behind explicit `allow_mainnet` opt-in plus 4 local DeFi modules, while USB HID framing remains protocol/mock-tested only and not yet verified on physical hardware; Track 1 SEAL `1414645f` is strictly dev-gated Sepolia-only and prod-excluded; and Consolidation Roadmap items marked `"implemented"` in `capability-manifest.v1.json` — `ApprovalBindingV3`, `ObservationBounds`, `property_matched_route_failover`, `tuf_signed_attestation_pin_updates` — must never be described as end-to-end `"enforced"`) (§3.2, §4.3, §6.5, §6.6, §8.1, §10.1, §11.1).
- Respect Cloak's **Human-First Simplicity** separation: Cloak keeps human-facing screens plain, calm, single-CTA, privacy-first, and selectable-text-everywhere, while documenting technical flags, JSON schemas, execution modes, and MCP specs here and in Settings/Inspector — never tell humans to hunt for raw internal enum names (`localOnly`, `Source Only`, `Local Trusted`), and open `references/product-stories.md` when translating between plain Cloak routes and agent workflows (§1.1, §11.2).
- Never assume macOS parity on Windows 11 or Linux: macOS is the most stable build, while Windows/Linux prereleases lag and omit features (`zkAPI`, Linux Sealed VM launch, MLX, on-demand runtime packs, Aztec Stage 1A, and macOS-only Work/Science/Notebook UIs) (§3.2, §8.1).
- When choosing an inference rail or a tool/context boundary, walk the decision graphs (§4.2 and §6.2) rather than picking from memory, and explain the resulting leaks and platform limits to the user in plain terms (§1.4, §4.2, §6.2).
- Never initiate financial actions, wallet exports, bridge transfers, Taskmarket/Arkhai/Molecule/Pearl/Malibu consequential actions, or SIWA consequential writes on your own: Cloak structurally separates agent proposal from human biometric confirmation (§6.5, §6.6, §9.2, §9.3, §9.4, §10.1).
- Verify any new gateway wiring or MCP setup with zero-spend checks (`GET /v1/models` with `X-Cloak-Health-Check: 1`, `POST /v1/messages/count_tokens`, `cloak scrub --check`, `cloak demo firewall`) before running paid cloud turns (§5.2, §6.3, §12.3).
- Read these in full when their situation arises (mandatory pointers):
  - When you wire or debug any agent against `127.0.0.1:8742`, you MUST read §11.1 "Common hallucinations and coding-agent traps" and §5.1 "Endpoints, authentication, headers, limits, and streaming" in full.
  - When the host is Windows 11 or Linux (or when writing cross-platform instructions), you MUST read §3.2 "Platform stability and feature parity: macOS vs Windows vs Linux" in full.
  - When choosing an inference rail for a workload, you MUST walk §4.2 "Decision graph: choosing an inference rail" in full for your path.
  - When connecting an agent to local files, MCP servers, `app_platform` domains, Personal Agent Home handoffs, remote hosts, or 1Password/SSH keys, you MUST walk §6.2 "Decision graph: choosing a tool, context, or secret-protection boundary" in full for your path.
  - When handling wallets, Clear-Signing/Safe vault/USB hardware previews, bridges, zkAPI deposits, Private Funds (PPv2, `ens_tor`, RAILGUN, Zcash, Aztec Stage 1A–1C, SEAL dev-preview, Tacit dev-preview), or answering security/audit questions, you MUST read `references/beta-and-audit-risks.md` and §10.1 "Strict wallet custody boundaries and isolated per-rail wallets" in full.
- Before flagging something as a Cloak bug during a review, check §12.2 "Things that look wrong but are intentional", because many fail-closed behaviors look like errors at first glance.

## Start a task

Find every row that matches the task, not only the first, and read their sections in the order given. If no row fits, use the last row.

| Task | Read, in order |
|---|---|
| Explaining what a human + personal agent can do across Cloak's 18 routes, mapping plain Human-First UI labels to agent/MCP tools, or checking 4-state ship honesty | `references/product-stories.md`, §1.1, §3.2, §11.2 |
| Checking what Cloak build, OS, CLI, and capabilities are available on this machine | Run `python3 scripts/cloak_probe.py --json`, then §3.2, §8.1 |
| Connecting Claude Code, Codex, OpenCode, Goose, Antigravity, Cursor/Grok Build, Hermes, Pi, Prime Agent, fx, Aider, Cline, Continue, or Zed to Cloak | §1.2 (Coding agents), §3.2, §5.1, §5.2, §11.1, §12.3 |
| Choosing which local or cloud inference rail to use (all 17 main + Pearl/Malibu beta rails, TEE, Tor, Claude, OS support) | §4.2 (walk graph), §4.1, §3.2, §4.4, or run `python3 scripts/route_advisor.py` |
| Setting up Local AI Stage 1A/1B (`managedMlxServe`, `LoopbackSSEStream`, `mlx-serve v26.12.4+`, `oMLX`, `mlx-exl3`, `MemoryGovernor`, `smoke-v2`, `oQh`, MLX LoRA), `cloak bench`, or OpenFace `v0.4.0` Wave B2 + Windows AppContainer | §3.3, §4.3, §3.2, §8.1 |
| Debugging a Cloak Incognito HTTP error (`400`–`505`) or strict enclave failover halt | grep `references/full-skill.md` for the exact error code, then §5.3, §5.1, §4.4, §6.1, §11.1 |
| Explaining why aliases did not restore in tool calls, or configuring Private Data Mask / `NewmeanPII` / prompt rewriter / SM-25 PII-only scrub | §6.1, §3.3, §5.1, §12.2 |
| Wrapping a local stdio MCP server behind Cloak's firewall (`cloak mcp-proxy`) | §6.2 (walk graph), §6.4, §6.1, §8.1 |
| Calling Local Context API, `app_platform` MCP tools (87 live tools across 13 domains on `0.11.0-1188` / `origin/main` incl. `cloak_yukon_*` & `cloak_poidh_*`), `mcp-authz-matrix.v1.json`, `RemoteMcpLeaseOptions.domain_grants`, or `cloak mcp-bridge` | §1.2 (Tool and MCP integrators), §6.2 (walk graph), §6.5, §3.2, §5.1 |
| Working with Personal Agent Home Stages 1–3 (`cloak home`, `PolicyEpoch`, LocalOnly handoff `cloak_pack_*`, Proposals inbox) or Consolidation Roadmap (`cloak capabilities --json`, `ApprovalBindingV3`, `ObservationBounds`) | §1.2 (Tool and MCP integrators), §6.6, §6.5, §7.3, §3.3 |
| Scanning code, files, stdin, or staged Git diffs for leaked secrets (`cloak scrub`) | §6.2 (walk graph), §6.3, §8.1 |
| Brokering 1Password secrets, Git commit signing, or timed SSH access (`op-remote`, `git-ssh-sign`, reverse tunnels) | §6.2 (walk graph), §7.1, §3.2, §3.3 |
| Managing Spend Guardrails, `budget_limit_exceeded`, or a quarantined `spend_ledger_corrupted` state | §7.2, §5.3, §12.2 |
| Exporting or verifying Cloud Receipt Bundles (incl. Phala summary), release signatures, or job records (`cloak trust`, `verify-release`, `record`) | §7.3, §3.2, §8.1, §11.1 |
| Automating Cloak from scripts, headless Linux (`systemd --user`), Wayland, macOS AppleScript, Shortcuts, or `cloak://` URLs | §1.2 (Autonomous and headless agents), §8.1, §8.2, §3.2 |
| Running an isolated coding task inside the Sealed Linux VM Agent Box (`Pi` in `bubblewrap` + `torsocks`) | §9.1, §3.2, §4.1, §6.2 |
| Creating or using a SIWA agent identity and scoped typed grants (`cloak siwa`) | §1.2 (Multi-agent and Work operators), §9.2, §3.3, §8.1 |
| Working with Taskmarket, Regents Work, Cloak Mesh, Darkbloom Earn & Enclaves, or Antseed | §1.2 (Multi-agent and Work operators), §9.3, §3.2, §6.5 |
| Working with Bio + Molecule v2 + marimo Notebooks (`BioEmu2-MLX`), Yukon Cross-Platform + MCP, POIDH M2, Arkhai SCM, Pearl v2, IMD, or Malibu | §1.2 (Multi-agent and Work operators), §9.4, §6.5, §4.1, §3.2 |
| Understanding wallets, Native Wallet-Signer Phase 2 (ERC-7730 clear-signing, Tor allowance scanner & live revoke, Safe v1.4.1 `execTransaction`, 4 local DeFi modules, USB HID), Relay.link / CCTP V2, `.cloakvault`, zkAPI 30-day expiry, PPv2 + `ens_tor`, RAILGUN, Zcash, Aztec Stage 1A–1C, SEAL Sepolia dev-preview, or Tacit/STARFISH Phase 2B dev-preview | `references/beta-and-audit-risks.md`, §10.1, §10.2, §3.2 |
| Reconciling older Cloak web docs (`CloakDoor`, `/v1/responses` 404, `E2EE v3`, old CLI/pack lists) with current `0.11.0` Beta source | §11.2, §11.1, §3.2 |
| Reviewing an existing agent's Cloak configuration or workflow | §12.1, §12.2, §12.3, §11.1, §3.2 |
| Looking up a Cloak term or legacy alias | Appendix A, then §3.1 |
| Any other question about using Regents Cloak as an agent | grep `references/CONTENTS.md` for the topic and Appendix A for its terms, then read those subsections |

## Scripts

Both scripts use Python 3's standard library only and make zero mutations to Cloak configuration or funds.

- `python3 scripts/cloak_probe.py [--port 8742] [--api-key-env VAR] [--json]`: probes the host OS, installed `cloak` CLI flavor (macOS Swift vs. Rust), control socket/pipe, live gateway reachability, and OS-specific capability posture without printing secrets (§3.2, §8.1).
- `python3 scripts/route_advisor.py --os macos|windows|linux --profile localOnly|anonCloud|privateCloud [--offline] [--include-beta] [--needs-claude] [--needs-streaming] [--needs-tools] [--needs-vision] [--no-account-link] [--needs-tee] [--no-cloud-plaintext] [--json]` (or `--example`): offline route compatibility planner returning valid rails, exact rejections, leakage summaries, and platform stability caveats (§4.1, §4.2).

## Problems with the skill

Record any factual drift, new Cloak release behavior, or missing OS caveat with the exact Cloak version, OS, commit or release tag, and observed error (§13.1).

To change or correct this skill, use the `cloak-maintainer` skill at `../cloak-maintainer/SKILL.md` (in a checkout of `cloak-skill`, agents reading `.agents/skills/` or `.claude/skills/` find it automatically). Open `cloak-maintainer` only when editing this skill, never while using Cloak.
