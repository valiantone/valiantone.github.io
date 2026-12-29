# AGENTS.md

Instructions for coding agents working in this repository.

## Publishing and mirrors

The blog at blog.bifunctional.xyz is the canonical home of every post. Mirrors are described in [MIRRORS.md](MIRRORS.md). That file is the policy, and it wins over anything here.

Mirror choices are made in PostPilot (spec §53), not in this repo. Use these PostPilot tools:

- `set_mirrors`: choose the platforms for a Published card (`devto`, `hackernoon`, `substack`) and its blog URL. An empty list means no mirrors.
- `mirror_plan`: read-only. Shows what a mirror run would do and any problem that would stop it, such as a post that is not live yet, front matter that disagrees with the card, or a missing key.
- `record_mirror`: records the link of a copy. For Substack and HackerNoon, record `awaiting hand import` once the copy has been pasted.

After a change to `content/posts/` is pushed to `main` or merged, ask once, before ending the turn:

> Republish this post to any mirrors? Choose any of: dev.to, Substack, HackerNoon, or none.

Then act on the answer:

- **none:** stop. Call `set_mirrors` with an empty list, if the post's card exists, and do nothing else.
- **dev.to:** call `set_mirrors` with `devto` on the post's card, and add `[extra] mirror = ["devto"]` to the post's front matter. Commit and push as a separate PR, as this repo's rules require. PostPilot makes the dev.to draft. Publishing live on dev.to is the owner's step, by hand.
- **Substack or HackerNoon:** call `set_mirrors` with the platform. PostPilot writes the copy for hand import. Open the copy with `open`, so the user can select all, copy and paste it into the platform. Then call `record_mirror` with `awaiting hand import`. Do not publish to either platform without a yes from the user for that specific post and platform. If the user asks you to use the browser, confirm first.

## Who pushes: the bifunctional-foxy bot

Every write to this repository on GitHub is made by the `bifunctional-foxy` GitHub App bot, not by the owner's personal account: pushing branches, opening and updating pull requests, issues, labels and comments.

- Run each such command through the local helper `as-foxy`, installed at `~/.local/bin/as-foxy` on the owner's Mac. Examples: `as-foxy git push origin my-branch`, `as-foxy gh pr create`.
- The helper gets a one-hour token for this repository only. Never print the token, and never write it or the app's key to a file, a commit or chat.
- Use any permission the app holds that the task needs. The app's permissions do not replace the owner's approval: the hard rules below still apply.
- If `as-foxy` is missing or fails, stop and tell the owner. Do not fall back to `gh`, SSH or a saved login.
- Commits keep the owner's git identity as author, with any co-author line the tool adds.
- Merging: the owner merges, or authorizes the agent to. With the owner's yes for that pull request, the agent may merge it, as the bot. Without that yes, it does not merge.

## Hard rules

- Never print, store, or commit a key, token, cookie or password. The dev.to key lives in the owner's macOS Keychain, set from NordPass, and nowhere in this repo.
- Do not mirror a post that still contains Zola shortcodes (`{{ ... }}` or `{% ... %}`). Replace the shortcodes with plain Markdown first, and get the user's approval for the replacement.
- Do not mirror a draft (`draft = true`).
- Mirror only what the post selects. Never add a platform to a post's list without the user's answer.
- Changes to `main` go through a new PR. Never push directly to `main`.

## Checking the code

- `uv run --python 3.11 --with markdown scripts/mirror.py --all --dry-run` renders every post without network calls.
- Run `python3.11 -m py_compile scripts/mirror.py` after editing the script.
