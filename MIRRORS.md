# Mirrors and publishing policy

The blog at blog.bifunctional.xyz is the canonical home for every post. Copies on other platforms are mirrors. Each mirror points its canonical URL back at the blog post.

## Mirrors

| Platform | Status | How the copy is made |
| --- | --- | --- |
| dev.to | Automated | `scripts/mirror.py`, run by `.github/workflows/mirror.yml` through the dev.to API. Saved as drafts unless a manual run sets `publish`. |
| Substack | Manual | Pasted from the `manual-mirrors` workflow artifact. Substack has no public publishing API. |
| HackerNoon | Manual | Imported from the `manual-mirrors` workflow artifact through the writer dashboard. HackerNoon has no public write API that we could find. |

## Running locally

Requires Python 3.11 or newer (for `tomllib`). From the repo root:

```bash
# Render every post and write the HackerNoon and Substack copies. No network calls.
python3.11 scripts/mirror.py --all --dry-run

# Only the copies for hand import
python3.11 scripts/mirror.py --all --platforms hackernoon,substack

# Live dev.to drafts for changed posts. Needs DEVTO_API_KEY in the environment.
python3.11 scripts/mirror.py path/to/post.md --platforms devto
```

Output goes to `mirror-out/`. The script refuses to run live dev.to without `DEVTO_API_KEY`, and it does not read the key from any file in the repo.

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
- **Tracking mirrors:** PostPilot records the links of each published copy. PostPilot does not publish to dev.to, Substack or HackerNoon.
- **Account credentials and sensitive details:** kept in NordPass. Access goes through official connectors or the PostPilot MCP. Keys, passwords, cookies and session tokens are never written to the repo, to a commit, or to chat.

## Known exception

The dev.to mirror calls the dev.to API directly, with an API key held as the GitHub Actions secret `DEVTO_API_KEY`. That is not an official connector and not PostPilot. No connector for dev.to was available when this was written. Replace this path with a connector or a PostPilot route when one exists, and remove this section when it does.

## Rules for contributors

- Never commit an API key, cookie, password or token, even in a draft or a test file.
- Never paste a session cookie into a script to publish to Substack. Its endpoints are unofficial and the cookie grants full account access.
- Mirror output in `mirror-out/` is ignored by git. Treat it as a draft until it has been reviewed.
- A post is mirrored only after its blog URL is live.
