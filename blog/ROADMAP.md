# Implementation roadmap
- [ ] Inspect current static site and deployment; confirm gwei gateway behavior.
- [ ] Confirm Filebase plan/API, IPNS key custody, refresh policy; choose gateway and backup pinning.
- [ ] Implement metadata validation and deterministic builds for Markdown, MDX, HTML.
- [ ] Implement provider adapter, registry generation, pin verification and rollback.
- [ ] Test manual publish with sample interactive article and stable IPNS.
- [ ] Add blog tab/hash routing to index.html, matching current themes.
- [ ] Implement sandboxed iframe loader, responsive layout and error states.
- [ ] Test CSP/CORS, mobile, malicious messages, invalid registry and RPC.
- [ ] Deploy shell once; record website CID and IPNS name.
- [ ] Publish second article; prove website CID and domain record unchanged.
- [ ] Enable trusted push workflow, refresh if required, monitoring and rollback drill.
- [ ] Document authoring and maintenance.
Acceptance: two independent interactive articles, stable website CID, working old article links, failed publish leaves prior registry available, no secrets exposed.