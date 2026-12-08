# CLAUDE.md

Instructions for coding agents working in this repository.

## Publishing and mirrors

The blog at blog.bifunctional.xyz is the canonical home of every post. Mirrors are described in [MIRRORS.md](MIRRORS.md). That file is the policy, and it wins over anything here.

After a change to `content/posts/` is pushed to `main` or merged, ask once, before ending the turn:

> Republish this post to any mirrors? Choose any of: dev.to, Substack, HackerNoon, or none.

Then act on the answer:

- **none:** stop. Do nothing else.
- **dev.to:** add the selected platforms to the post's front matter (`[extra] mirror = ["devto"]`), commit, and push. The mirror workflow then waits for approval in the `devto` environment. Ask whether to publish live or keep drafts. Drafts are the default.
- **Substack or HackerNoon:** run `uv run --python 3.11 --with markdown scripts/mirror.py <post> --platforms substack,hackernoon --html --dry-run`. Then give the user the path to the `.html` file and open it with `open`, so they can select all, copy and paste into the platform. Do not publish to either platform without a yes from the user for that specific post and platform. If the user asks you to use the browser, confirm first.

## Hard rules

- Never print, store, or commit a key, token, cookie or password. The dev.to key lives only in the `devto` environment secret.
- Do not mirror a post that still contains Zola shortcodes (`{{ ... }}` or `{% ... %}`). The script refuses it. Replace the shortcodes with plain Markdown first, and get the user's approval for the replacement.
- Do not mirror a draft (`draft = true`).
- Mirror only what the post selects. Never add a platform to a post's list without the user's answer.

## Checking the code

- `uv run --python 3.11 --with markdown scripts/mirror.py --all --dry-run` renders every post without network calls.
- Run `python3.11 -m py_compile scripts/mirror.py` after editing the script.
