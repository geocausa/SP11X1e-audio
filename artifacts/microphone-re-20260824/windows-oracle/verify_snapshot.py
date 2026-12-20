"""Verify the Git snapshot and reconstruct the historical capture bytes in memory."""

from hashlib import sha256
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
RECORD = "SHA256SUMS.txt"
# These ten rows were added after the 15-line record in commit 6c4c720f.
ADDED = {
    RECORD, "GKVL.bin", "GKVT.bin", "SCDE.bin", "SCDO.bin", "SCLU.bin",
    "endpoint2-setcfg-inventory.json", "endpoint2-static-graph-spec.json",
    "gkv-inventory.json", "sclu-inventory-full.json",
}


def entries(data, count):
    result = {}
    for row in data.decode("ascii").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  ([-.A-Za-z0-9_]+(?:/[-.A-Za-z0-9_]+)*)", row)
        if not match or match[2] in result or set(match[2].split("/")) & {".", ".."}:
            raise ValueError("Invalid or repeated checksum row")
        result[match[2]] = match[1]
    if len(result) != count:
        raise ValueError(f"Expected {count} checksum rows, found {len(result)}")
    return result


def historical(name, data):
    if name == RECORD:
        # The checksum was recorded before the later list replaced the old one.
        return b"".join(
            row + b"\r\n" for row in data.splitlines()
            if row.split(maxsplit=1)[1].decode("ascii") not in ADDED
        )
    if name.endswith(".json"):
        return data.replace(b"\n", b"\r\n")
    if name == "CHECKPOINT-20260824-WINDOWS-MIC-ORACLE.md":
        return data[:-1] + b"\r\n" if data.endswith(b"\n") else data
    if name.startswith(("qcasd-", "qcaucd-")) and name.endswith(".txt"):
        # DecompileAddresses.java inserts LF around headings. Only bodies used CRLF.
        return re.sub(
            rb"(\n//// [^\n]+\n)(.*?)(?=\n//// |\Z)",
            lambda m: m[1] + m[2].replace(b"\n", b"\r\n"),
            data, flags=re.DOTALL,
        )
    return data


def verify(root):
    snapshot = entries((root / "GIT-SNAPSHOT.sha256").read_bytes(), 48)
    verified = {}
    for name, expected in snapshot.items():
        data = (root / name).read_bytes()
        if name.endswith((".md", ".txt", ".json", ".log")):
            # Allow Git's Windows checkout conversion on text files only.
            if sha256(data).hexdigest() != expected:
                data = data.replace(b"\r\n", b"\n")
        if sha256(data).hexdigest() != expected:
            raise ValueError(f"Git snapshot mismatch in {name}")
        verified[name] = data
    if RECORD not in verified:
        raise ValueError("Missing historical record in snapshot")
    for name, expected in entries(verified[RECORD], 25).items():
        if name not in verified or sha256(historical(name, verified[name])).hexdigest() != expected:
            raise ValueError(f"Historical checksum mismatch in {name}")
    print("Verified 48 snapshot files and 25 historical checksums, including the previous list.")


if __name__ == "__main__":
    try:
        verify(ROOT)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
