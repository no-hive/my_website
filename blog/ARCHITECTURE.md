# Publishing architecture

The GitHub repository holds the editable source. A stable GitHub Release selects an exact `main` commit. GitHub Actions builds the entire static site into `dist`, excluding draft articles and their references; it packages and verifies a CAR, uploads and pins it on Filebase, verifies retrieval, then updates a stable IPNS name. The `.gwei` website record can point to that IPNS name once. Article URLs remain normal paths; interactive HTML/CSS/JS is local to the built site. A changed release has a new root CID, but the IPNS name remains unchanged.

This replaces the earlier proposal for an immutable shell, separate registry and iframe-based articles. There is no live GitHub dependency for reading. The current workflow needs Filebase credentials and an existing, resolving IPNS key before production. It is prepared in the feature branch and has not been tested against Filebase or the .gwei gateway. See `PUBLISHING.md` for the procedure, rollback and limitations.
