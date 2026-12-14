#!/usr/bin/env python3
# Tor control password for this app (PyBLOCK, 2026-12-14). Upstream Umbrel ships one fixed password for every
# install, and Tor's control port listens on the Umbrel apps network, so any other app could drive this node's Tor.
# Prints "<password> <tor HashedControlPassword>": a new random password, or the hash of the one given as argument.
# The hash is Tor's own format (RFC 2440 iterated+salted S2K, SHA-1, count byte 0x60), as `tor --hash-password`.
import hashlib
import os
import sys

pw = sys.argv[1] if len(sys.argv) > 1 else os.urandom(24).hex()
salt = sys.argv[2] if len(sys.argv) > 2 else os.urandom(8).hex()   # second argument: only for the self-test
salt_b, c = bytes.fromhex(salt), 0x60
count = (16 + (c & 15)) << ((c >> 4) + 6)
data = salt_b + pw.encode()
h = hashlib.sha1()
while count > 0:
    h.update(data[:count])
    count -= len(data)
print(pw, "16:" + (salt_b + bytes([c]) + h.digest()).hex().upper())
