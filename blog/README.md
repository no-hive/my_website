# Interactive blog

The editable articles and site are in this repository. The release build includes only articles with valid metadata, `draft: false`, and a date. See [PUBLISHING.md](PUBLISHING.md) for local builds, planned Filebase/IPNS setup, GitHub Actions, safeguards, rollback and current testing limitations. See [ARCHITECTURE.md](ARCHITECTURE.md) for the publication model.

Article recommendations are generated in the release build from the published Blog cards. The existing `sync-related.py` is for editing/previewing source pages and may include draft cards; production must always use `build.py`.
