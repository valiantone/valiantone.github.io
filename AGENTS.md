# CLAUDE.md

Instructions for coding agents working in this repository.

## Publishing and mirrors

The blog at blog.bifunctional.xyz is the canonical home of every post. Mirrors are described in [MIRRORS.md](MIRRORS.md). That file is the policy, and it wins over anything here.

After a change to `content/posts/` is pushed to `main` or merged, ask once, before ending the turn:

> Republish this post to any mirrors? Choose any of: dev.to, Substack, HackerNoon, or none.

Then act on the answer:

- **none:** stop. Do nothing else.
- **dev.to:** add the selected platforms to the post's front matter (`[extra] mirror = ["devto"]`), commit, and push. PostPilot runs the dev.to call (`postpilot-mcp mirror`), and it saves drafts. Publishing live on dev.to is the owner's step, by hand.
- **Substack or HackerNoon:** PostPilot writes the copy for hand import (`postpilot-mcp mirror`) and records it as awaiting import. Open the copy with `open`, so the user can select all, copy and paste it into the platform. Do not publish to either platform without a yes from the user for that specific post and platform. If the user asks you to use the browser, confirm first.

## Hard rules

- Never print, store, or commit a key, token, cookie or password. The dev.to key lives in the owner's macOS Keychain, set from NordPass, and nowhere in this repo.
- Do not mirror a post that still contains Zola shortcodes (`{{ ... }}` or `{% ... %}`). The script refuses it. Replace the shortcodes with plain Markdown first, and get the user's approval for the replacement.
- Do not mirror a draft (`draft = true`).
- Mirror only what the post selects. Never add a platform to a post's list without the user's answer.

## Checking the code

- `uv run --python 3.11 --with markdown scripts/mirror.py --all --dry-run` renders every post without network calls.
- Run `python3.11 -m py_compile scripts/mirror.py` after editing the script.
