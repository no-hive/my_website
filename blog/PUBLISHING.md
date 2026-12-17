# Publishing
## One-time setup
Create Filebase account and IPFS bucket (no-hive-blog), verify current pricing, directory upload/pinning and IPNS API support. Create/import dedicated IPNS key, back it up securely offline; verify export/import portability before freezing website CID. Store scoped provider credentials in GitHub Actions Secrets, never frontend or repository. Configure public IPNS name and gateway. Test gwei gateway CSP/CORS/frame restrictions and actual IPNS resolution.
## Pipeline
On trusted main pushes affecting blog sources (after launch), or manual dispatch: validate metadata and unique slugs; compile Markdown/MDX or bundle HTML/JS with relative paths; upload/pin each article directory; verify retrieval; generate full versioned registry excluding drafts; upload/pin registry directory; verify index.json and referenced entries; only then publish IPNS to registry CID. Verify resolution with retries and record previous/new CIDs and commit SHA in deployment log. Serialize publication and refresh operations; never publish partial registry. Fail closed. Rebuild deterministically where possible; reuse unchanged CIDs.
## Maintenance
Confirm Filebase IPNS expiry and automatic republishing behavior (48h validity was discussed but is unverified for current service). If needed schedule refresh well before expiry, e.g. every 12h, resolving latest successful CID under same concurrency lock. Alert on failure. Retain old pins; rollback by republishing prior verified registry CID. Test cold cache and propagation delays. Consider redundant pinning.
## Security
No secrets in browser or logs. Protect publishing branch/environment; never expose secrets to untrusted PRs. Pin Actions and lock dependencies. Sanitize Markdown; review MDX/JS as executable code. Use least privilege. Do not enable production workflow until acceptance tests pass.
## Lightweight GEO
Run geo/generate.mjs with published original prose manifest before pinning the release; include license.xml, license.html, robots.txt, llms.txt, llms-full.txt and Markdown article copies. See geo/README.md.
