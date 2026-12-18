# Interactive Research Blog — foundation
Status: planning only (2026-12-16). Start with ARCHITECTURE.md, PUBLISHING.md and ROADMAP.md. The goal is an independently published blog with interactive research, simulations and demos on no-hive's existing static website. No production integration, credentials, dependencies or active workflows are included yet.

## Related articles
The footer on each article is generated from the Blog directory cards, excluding the current article. Run `python3 blog/scripts/sync-related.py` after changing the Blog list or adding a page. The social previews workflow also runs this automatically. The result is plain static HTML, with relative IPFS-safe links; no additional runtime fetch is needed.
