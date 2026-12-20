# Verifying the microphone research snapshot

This directory has two checksum sets with different purposes.

- [SHA256SUMS.txt](SHA256SUMS.txt) is the original capture record, preserved as received. Of its 25 entries, six match the Git files byte for byte. Eight more match after converting line endings to CRLF. Ten other content entries remain different. The last entry refers to the checksum file itself.
- [GIT-SNAPSHOT.sha256](GIT-SNAPSHOT.sha256) covers the 48 tracked files in [this Git snapshot](https://github.com/geocausa/SP11X1e-audio/tree/d38c2c34b8bbf783a27b164a920082a675f2efb0/artifacts/microphone-re-20260824/windows-oracle), including the original checksum list. It does not certify the original capture or resolve the ten differences.

To check a clean Linux checkout, run these commands from the repository root.

```sh
cd artifacts/microphone-re-20260824/windows-oracle
sha256sum --check GIT-SNAPSHOT.sha256
```

These are research files. For the recommended audio package and its own release checksums, use the [FullIO v19c release](https://github.com/geocausa/SP11X1e-audio/releases/tag/fullio-v19c-20260826).
