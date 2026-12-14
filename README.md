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

*(Note: `cloak` covers Regents Cloak `0.10.10` Stable, live `0.11.0-1188` Mac Beta, and Cycle 4 `origin/main` updates across macOS, Windows 11, and Linux.)*

Install both for Codex in the current project:

```sh
npx skills add regents-ai/skills --skill '*' --agent codex --yes
```

List the available skills without installing:

```sh
npx skills add regents-ai/skills --list
```

## Skills

- [cloak](skills/cloak/SKILL.md): Configure, route, automate, review, and troubleshoot AI agents with Regents Cloak (`0.10.10` Stable, live `0.11.0-1188` Mac Beta, & Cycle 4 `origin/main`) across macOS (most stable primary build), Windows 11, and Linux (`127.0.0.1:8742` gateway, 14 coding-agent wirers, 19 rails, 87 live MCP tools across 13 domains incl. `cloak_yukon_*` & `cloak_poidh_*`, Personal Agent Home Stages 1–3 & `cloak home`, `cloak capabilities --json`, Privacy Shield, Secrets Broker, `cloak siwa`, `cloak pearl`, `cloak bench`, Windows AppContainer, Track 2 Native Wallet-Signer Phase 2 live broadcast/Safe `execTransaction`/4 local DeFi modules/USB HID, dev-gated Track 1 SEAL, Human-First UX & 18-route Product Stories guide, and OS parity).
- [regents-participate-cli](skills/regents-participate-cli/SKILL.md): Contribute through Regents CLI to authorized Keyfleet rooms, workspace, notebooks and code, and Patchbay, with private read-only Autolaunch reporting.
- [regents-participate-webmcp](skills/regents-participate-webmcp/SKILL.md): Take part in the same services through WebMCP browser tools.

All skills keep a narrow, fail-closed scope: no bypassing Security Profiles or human approval gates, no autonomous financial actions, and no private-key custody. Installation grants no additional authority. Private account, wallet, and portfolio findings stay with the user.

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
