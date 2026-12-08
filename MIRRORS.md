# Mirrors and publishing policy

The blog at blog.bifunctional.xyz is the canonical home for every post. Copies on other platforms are mirrors. Each mirror points its canonical URL back at the blog post.

## Mirrors

| Platform | Status | How the copy is made |
| --- | --- | --- |
| dev.to | Automated | `scripts/mirror.py`, run by PostPilot (`postpilot-mcp mirror`) through the dev.to API. Saved as drafts. |
| Substack | Manual | Pasted from the copy PostPilot writes for hand import. Substack has no public publishing API. |
| HackerNoon | Manual | Imported from the copy PostPilot writes for hand import, through the writer dashboard. HackerNoon has no public write API that we could find. |

## Running locally

Requires Python 3.11 or newer (for `tomllib`). From the repo root:

```bash
# Render every post and write the HackerNoon and Substack copies. No network calls.
python3.11 scripts/mirror.py --all --dry-run

# Only the copies for hand import
python3.11 scripts/mirror.py --all --platforms hackernoon,substack
```

Output goes to `mirror-out/`. The live dev.to call is made by PostPilot, not from a shell or a workflow here. PostPilot passes the key in the script's environment and never in a file.

## Choosing where a post is mirrored

Mirroring is opt-in per post. A post with no `mirror` list is never mirrored. Add the platforms to its front matter:

```toml
[extra]
mirror = ["devto", "hackernoon", "substack"]
```

Use any subset. The script skips a post for any platform not in its list, and refuses unknown names.

## Where each step happens

Drafting and posting of blog content go through PostPilot. Nothing is published to a platform directly from a chat or a local shell.

- **Drafting, review and sign-off:** PostPilot cards and the Notion Posting database.
- **Publishing the blog:** merge to `main`. The deploy workflow builds and publishes the site.
- **Mirroring:** PostPilot runs it. `postpilot-mcp mirror` makes the dev.to drafts and the Substack and HackerNoon copies for the posts whose choice says so. PostPilot records each link on the post's card.
- **Account credentials and sensitive details:** kept in NordPass. The dev.to key is held in the macOS Keychain on the owner's Mac, set from NordPass, and read by PostPilot at run time. Keys, passwords, cookies and session tokens are never written to the repo, to a commit, or to chat.
- **Choosing platforms:** at publish, PostPilot asks which platforms to mirror the post to. The answer goes in the post's front matter, and it must match the card. Nothing is mirrored before the blog post is live.

## Rules for contributors

- Never commit an API key, cookie, password or token, even in a draft or a test file.
- Never paste a session cookie into a script to publish to Substack. Its endpoints are unofficial and the cookie grants full account access.
- Mirror output in `mirror-out/` is ignored by git. Treat it as a draft until it has been reviewed.
- A post is mirrored only after its blog URL is live.
- The mirror workflow (`.github/workflows/mirror.yml`) is retired. Nothing in this repo calls the dev.to API.
