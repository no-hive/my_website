# IPFS publication roadmap

- [x] Inspect the current static site and article metadata.
- [x] Build a complete public static site from published articles only; regenerate recommendations and discovery indexes.
- [x] Prepare release workflow, Filebase upload and IPNS publication with preflight verification.
- [x] Prepare opt-in IPNS availability monitoring and manual rollback.
- [x] Add local build and mocked publication safety tests; document setup.
- [ ] Register with Filebase and confirm CAR import on the chosen plan.
- [ ] Create/import and safely back up an IPNS key; verify restore and automatic republishing.
- [ ] Configure GitHub environment, secrets and variables; run build-only workflow.
- [ ] Test a real upload, IPNS update and rollback on a non-production name; inspect desktop/mobile and interactive features.
- [ ] Verify `.gwei` gateway resolution and caches; connect the production domain only after checks pass.
- [ ] Merge workflows into the default branch and perform a first stable release.

An IPFS site release gets a new root CID when content changes. The IPNS name and configured `.gwei` record stay stable. The earlier fixed-CID iframe/registry plan is superseded. See PUBLISHING.md.
