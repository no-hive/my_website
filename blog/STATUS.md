# Article status

Set each article's `metadata.json` with its matching slug, boolean `draft`, and ISO `date`. A release build includes an article only if `draft` is false and the date is valid. A future date is not a scheduler: publish a new release when ready. Source preview pages can be refreshed with `node blog/scripts/sync-status.mjs`; the production build independently sets display status and filters drafts. A draft in a public GitHub repository remains readable there even though it is absent from the IPFS release. See PUBLISHING.md.
