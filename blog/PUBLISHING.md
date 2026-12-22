# Publishing the site on IPFS

Status: implementation prepared on `feature/interactive-blog`; Filebase, CAR import, IPNS resolution, GitHub Actions and the .gwei gateway have not been tested end to end. Do not point the production domain at the new name until those checks succeed. See also `ARCHITECTURE.md`.

## What is published

`python3 blog/scripts/build.py` creates `dist/` without changing source files. `node blog/scripts/build.mjs` is an equivalent entry point. Each `blog/<slug>/metadata.json` must contain the matching `slug`, a boolean `draft`, and a valid ISO date for a published article. An article is public only when `draft` is `false` and the date is valid. Drafts stay in GitHub but their article directories, listings, recommendations, generated previews and index entries are excluded from the public build. The pipeline does not automatically publish articles when a future date arrives; a new release is required. It does not prevent reading source files in a public repository or retract previously published IPFS data.

The build assembles the full static site, copies each published article's HTML/Markdown/assets, removes draft-specific cover assets when unused elsewhere, rebuilds recommendations, Blog structured data, sitemap and llms files, and checks local HTML asset references. Shared images used by published pages remain. Old redirects are included only when their destinations are present. Missing metadata on a real article, mismatched cards, missing dates and missing local assets stop the build. Current discovery files are regenerated rather than copied from the repository.

Local checks:

```sh
python3 blog/scripts/build.py
python3 -m unittest discover -s blog/tests -v
python3 -m http.server 8000 --directory dist
```

Inspect `http://localhost:8000/`, Blog and the published articles. The `.gwei.limo` canonical URLs in metadata remain the production origin. External services, fonts and embeds need network access. Release builds may not be byte-for-byte reproducible across platforms: verify the resulting CAR/root on the target runner.

## One-time Filebase setup — after registration

1. Create an **IPFS** bucket (not the regular S3 object-storage tier). Confirm that CAR import works on your account's tier and check pricing/limits. Bucket CID is not used.
2. Create a dedicated IPNS key/name. Prefer generating and backing up your key under your control, then importing it if supported; verify restore/export and republishing in the actual account before using it for a public domain. Filebase also allows managed keys, which gives the service signing capability. Never commit the private key.
3. Make sure the new IPNS name already resolves to an existing, pinned test CID. This bootstraps the first deployment: the publisher deliberately requires a known previous CID. Verify the name/key with the Filebase RPC `key/list` and `name/resolve`. Keep the original site pinned during testing.
4. In GitHub create a protected environment named `ipfs-production`, restrict it to `main`, and add required reviewers if desired. Configure these environment **secrets**:
   - `FILEBASE_ACCESS_KEY_ID` and `FILEBASE_SECRET_ACCESS_KEY` — S3 IPFS bucket access.
   - `FILEBASE_RPC_TOKEN` — Filebase IPFS RPC bearer token for the same bucket and its IPNS key.
5. Set repository or `ipfs-production` environment **variables**:
   - `FILEBASE_BUCKET`: bucket name.
   - `FILEBASE_IPNS_KEY`: key name in Filebase RPC `key/list`.
   - `FILEBASE_IPNS_NAME`: public IPNS name (without `ipns://`).
   - Optional repository variable `IPFS_MONITOR_ENABLED=true` enables the scheduled public IPNS availability check.
6. Verify that the account can import CAR and the RPC token can list keys, resolve the name and publish. This has not been verified against a real account. If Filebase's paid/free limits, key ID encoding, API behavior or CAR wrapping differ from their docs, fix the adapter and rerun tests before production.
7. Add workflow files to the repository's default branch. Release-triggered and scheduled workflows depend on GitHub's default-branch behavior: a copy existing only in a feature branch is preparation, not an active production release pipeline.
8. Run **Publish site to IPFS → Run workflow → build-only** on the feature branch or `main`; inspect the `public-site` artifact and test its paths and interactive elements. Build-only packs and unpacks the CAR and checks it matches the build, with no Filebase credentials or IPNS update.
9. After review and merge to `main`, publish a stable GitHub Release pointing at the current `main` commit. The production job runs only for a published, non-prerelease release; it rejects stale tags. It checks out the exact release SHA, builds once, and publishes the same artifact. Moving main during publishing stops the release before the IPNS update. Use a new release after any change.
10. Validate the new IPNS URL independently. Only afterwards, separately configure `.gwei` website content to `ipns://<name>` and verify `no-hive.gwei.limo`. No domain transaction is performed by these workflows.

## Publication behavior and failure recovery

The workflow installs `ipfs-car@3.1.0`, packs the `dist` directory and locally unpacks/compares it before publishing. It uploads a unique CAR object through `s3.filebase.com` with `import=car`, validates the Filebase root CID against the CAR root, and compares bytes for key site pages and every published article HTML/Markdown via the Filebase IPFS gateway. It confirms that the configured IPNS name and key match, that `main` and the previous pointer have not changed, then publishes and resolves the new IPNS record. Multiple publishing and rollback workflows share one concurrency group. Update propagation through other gateways is eventual; this workflow does not currently validate the `.gwei` domain.

`deployment-report.json` records tag, commit, previous CID, next CID, IPNS name and status. It is uploaded as a GitHub Actions artifact for 90 days and attached to the corresponding release where permitted. If publishing times out or the report says `update_requested`/`publish_returned`, **the pointer may already have changed**: resolve it before retrying. GitHub Release creation and IPFS publication are separate: a release may exist even when deployment fails.

Filebase objects from previous releases are retained by default; no automatic unpinning or deletion is performed. Monitor usage and manually prune only versions that are no longer needed. Do not overwrite object keys. If you need redundant availability, configure another pinning provider and verify it separately.

### Roll back

1. Retrieve a previous verified CID from the release's `deployment-report.json` (`previousCid`) and verify that the old object is still pinned, not merely cached. Resolve the current IPNS CID via Filebase RPC.
2. Run **Roll back IPFS site** on `main`; provide the old CID, expected current CID, and type `ROLLBACK`. The workflow uses the protected `ipfs-production` environment and the same concurrency group. It refuses an unexpected current CID or key/name mismatch and checks that the old index is retrievable.
3. Verify IPNS and the public gateway after propagation. Cache retrieval alone cannot prove the old CID remains pinned; check Filebase separately.

The scheduled `Check IPNS availability` is opt-in and tests whether the Filebase gateway returns the current IPNS root. It does not prove the pointer matches the latest release, check the `.gwei` gateway, or republish IPNS. Confirm Filebase's IPNS automatic republishing for the selected service and monitor independently; DHT records expire without renewal. A scheduled workflow cannot run from a branch that is not the default branch.

## Security and remaining limitations

GitHub Release publishing must be restricted to trusted users and tags; protect `main`, release creation and the environment. Third-party actions are pinned to commits; the CAR tool version is pinned but its transitive dependencies are not yet locked. Do not log keys or grant credentials to untrusted pull requests. GitHub Actions permissions for the publish job include `contents: write` only so it can attach the deployment report to the release. If release assets are immutable or permissions are blocked, use the workflow artifact to recover the report.

Run a full Filebase sandbox test, key recovery drill, release rollback drill, gateway cache test, and browser checks before connecting the domain. External content and dynamic resources are not fully verified by the build, and the publishing check samples pages rather than every binary. A single pinning provider is a single operational dependency. Current HTTPS gateway retrieval trusts the gateway; verifying IPFS blocks independently is outside this first version.
