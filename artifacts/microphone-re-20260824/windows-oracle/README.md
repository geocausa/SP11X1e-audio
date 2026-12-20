# Verifying the microphone research snapshot

All 25 entries in [SHA256SUMS.txt](SHA256SUMS.txt) can be reproduced. The original record and the research files are unchanged.

From the repository root, run the offline check with Python 3.9 or newer.

```sh
python3 artifacts/microphone-re-20260824/windows-oracle/verify_snapshot.py
```

On Windows, `py -3` can replace `python3`. The [verifier](verify_snapshot.py) checks the 48 files listed in [GIT-SNAPSHOT.sha256](GIT-SNAPSHOT.sha256) against their [Git snapshot](https://github.com/geocausa/SP11X1e-audio/tree/d38c2c34b8bbf783a27b164a920082a675f2efb0/artifacts/microphone-re-20260824/windows-oracle). It then reconstructs the capture bytes in memory and checks the older list. It writes no files and returns a nonzero exit status on failure.

| Entries | Capture format |
| ---: | --- |
| 6 | Five binary files and the ACDB dispatch note match Git byte for byte. |
| 8 | JSON files have Windows CRLF line endings. |
| 9 | The QCASD and QCAUCD text exports have LF around each heading and CRLF in the body. See the [export writer](../../../tools/ghidra/DecompileAddresses.java). |
| 1 | The Windows microphone checkpoint has CRLF only on its final line. |
| 1 | The entry named `SHA256SUMS.txt` matches the [previous 15-line list](https://github.com/geocausa/SP11X1e-audio/blob/6c4c720f1175553aadd57b8ffcc3a8076fb1af16/artifacts/microphone-re-20260824/windows-oracle/SHA256SUMS.txt) with CRLF line endings. |

To check only the Git snapshot in a clean Linux checkout, run these commands from the repository root.

```sh
cd artifacts/microphone-re-20260824/windows-oracle
sha256sum --check GIT-SNAPSHOT.sha256
```

These are research files. For the recommended audio package and its own release checksums, use the [FullIO v19c release](https://github.com/geocausa/SP11X1e-audio/releases/tag/fullio-v19c-20260826).
