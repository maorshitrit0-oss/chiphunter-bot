"""Run payloads are encrypted by the Worker (the code repo is public, and GitHub shows a run's inputs in its log).

Key = SHA-256(TELEGRAM_BOT_TOKEN + ":payload") — a secret both the Worker and GitHub already have.
Format: "enc:" + base64(12-byte IV + AES-256-GCM ciphertext). Anything else is returned unchanged (manual runs).
python -m chiphunter.seal "<payload>"  -> prints the plain payload
"""
from __future__ import annotations

import base64
import hashlib
import os
import sys


def open_payload(p: str) -> str:
    if not p.startswith("enc:"):
        return p
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    key = hashlib.sha256((os.environ["TELEGRAM_BOT_TOKEN"] + ":payload").encode()).digest()
    raw = base64.b64decode(p[4:])
    return AESGCM(key).decrypt(raw[:12], raw[12:], None).decode("utf-8")


if __name__ == "__main__":
    sys.stdout.write(open_payload(sys.argv[1] if len(sys.argv) > 1 else ""))
