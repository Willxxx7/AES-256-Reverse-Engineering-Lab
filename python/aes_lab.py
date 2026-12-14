"""Independent reference experiments. Synthetic data only."""
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import json, statistics

def encrypt(block: bytes, key: bytes) -> bytes:
    if len(block)!=16 or len(key)!=32:
        raise ValueError("Require 16-byte block and 32-byte key")
    ctx=Cipher(algorithms.AES(key),modes.ECB()).encryptor()
    return ctx.update(block)+ctx.finalize()

def avalanche(block,key):
    base=encrypt(block,key)
    counts=[]
    for i in range(128):
        changed=bytearray(block)
        changed[i//8]^=1<<(i%8)
        counts.append(sum((a^b).bit_count() for a,b in zip(base,encrypt(bytes(changed),key))))
    return {"mean":statistics.mean(counts),"min":min(counts),"max":max(counts),"counts":counts}

if __name__=="__main__":
    key=bytes(range(32))
    block=bytes.fromhex("00112233445566778899aabbccddeeff")
    assert encrypt(block,key).hex()=="8ea2b7ca516745bfeafc49904b496089"
    print(json.dumps(avalanche(block,key),indent=2))
