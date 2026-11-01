# fflate 0.8.2

Pinned MIT-licensed offline inflater, taken unchanged from `package/umd/index.js` in
https://registry.npmjs.org/fflate/-/fflate-0.8.2.tgz . Only `unzlibSync` is used.

Upstream: https://github.com/101arrowz/fflate/tree/v0.8.2

Tarball SHA-256: `61fd5061e2fc8e5e3e3129f7f2fec7bd78a313e1bf4becbf1cc1cc9998d141dc`

Vendored script SHA-256: `c3b34f2e9f5e74d4d7d64e01cac7a0c01954c6c406414d42185c7b53d6875ddf`

The decoder separately validates the zlib Adler-32 trailer, since fflate's inflater
checks the format but does not promise checksum validation. No CDN/runtime network.
