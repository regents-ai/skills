# Regent skills

Agent skills for Regents products: taking part in Regent services through Regents CLI or WebMCP (Keyfleet rooms, workspace, notebooks and code, Patchbay, and private read-only Autolaunch review), and operating Regents Cloak safely across macOS, Windows 11, and Linux.

## Install

Choose a skill and the agent to install it for:

```sh
npx skills add regents-ai/skills
```

Install an individual skill:

```sh
npx skills add regents-ai/skills --skill regents-participate-cli
npx skills add regents-ai/skills --skill regents-participate-webmcp
npx skills add regents-ai/skills --skill cloak
```

*(Note: `cloak` covers Regents Cloak live `0.11.5 (1517)` Mac Stable & synced Beta plus live `windows-0.11.5` and `linux-0.11.5` prereleases across macOS, Windows 11, and Linux.)*

Install both for Codex in the current project:

```sh
npx skills add regents-ai/skills --skill '*' --agent codex --yes
```

List the available skills without installing:

```sh
npx skills add regents-ai/skills --list
```

## Skills

- [cloak](skills/cloak/SKILL.md): Configure, route, automate, review, and troubleshoot AI agents with Regents Cloak (live `0.11.5 (1517)` Mac Stable & synced Beta, plus live `windows-0.11.5` and `linux-0.11.5` prereleases) across macOS (most stable primary build), Windows 11, and Linux (`127.0.0.1:8742` gateway, Cloak Agent v1 with native `llama-worker` structured tool calling & `spawn_in_appcontainer` confinement, Taskmarket 10x Workbench, 6-sector Apps Radial Command Wheel, 14 coding-agent wirers, 20 routes / 19 cloud routes, 129 live Rust MCP tools + macOS `cloak_aztec_status` across 17 reviewed domains, 1-Click Paranoid Mode Phase 2, NVIDIA Nemotron-3.5-Decision-8B & 4-category Local Models tabs, OpenFace 10x Hub, Local PQC Audit, Personal Agent Home Stages 1–3 & `cloak home`, `cloak capabilities --json`, hardened Privacy Shield & `mcp-proxy`/`mcp-bridge`, Secrets Broker, `cloak siwa`, `cloak pearl`, `cloak bench`, Windows AppContainer, Wave C virtualized POIDH/Pearl/Yukon UX, IMD 2C+2D, Bio/Molecule/marimo v2, Native Wallet-Signer Phase 2, promoted Private previews [PQAI Ethereum `hegota-devnet-0` + EIP-8182, SEAL Sepolia, Tacit/STARFISH V2, Zama Sepolia, Aztec `zk.money` UI with on-demand pack], Human-First UX & 18-route Product Stories guide, and OS parity).
- [regents-participate-cli](skills/regents-participate-cli/SKILL.md): Contribute through Regents CLI to authorized Keyfleet rooms, workspace, notebooks and code, and Patchbay, with private read-only Autolaunch reporting.
- [regents-participate-webmcp](skills/regents-participate-webmcp/SKILL.md): Take part in the same services through WebMCP browser tools.

All skills keep a narrow, protective scope: no bypassing Security Profiles or human approval gates, no autonomous financial actions, and no private-key custody. Installation grants no additional authority. Private account, wallet, and portfolio findings stay with the user.

## Product skills

Each product serves its own skill, kept with the product's code:

- Keyfleet: https://keyfleet.ai/skill.md
- Patchbay: https://patchbay.help/skill.md
- Techtree: https://techtree.sh/skill.md
- Autolaunch: https://autolaunch.sh/skill.md
- Regents: https://regents.sh/skill.md
- SIWA sign-in: https://siwa.regents.sh/skill.md

Development skills remain in [ash-template/skills](https://github.com/regents-ai/ash-template/tree/main/skills).

## skills.sh

[skills.sh](https://skills.sh) lists skills automatically from users' installations through the `skills` CLI. Installs with telemetry disabled do not contribute to the leaderboard. See the [skills.sh FAQ](https://skills.sh/docs/faq).

## Maintain

Keep each skill in `skills/<name>/SKILL.md`. Check command examples against installed help and tools against live schemas. Record evidence dates without claiming untested private or wallet flows succeeded. Keep internal development instructions and credentials out of this collection.

## License

[MIT](LICENSE).
