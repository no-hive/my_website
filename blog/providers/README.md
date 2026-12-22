# Publishing provider

The first adapter is implemented in `blog/scripts/publish.py` using Filebase's S3-compatible IPFS upload and IPFS RPC API. It requires configured credentials and an existing IPNS name. `filebase.mjs` remains an unused planning stub, not a working adapter. See `blog/PUBLISHING.md` for setup and limitations. CAR import on the free plan, key portability and IPNS behavior need a live test before production.
