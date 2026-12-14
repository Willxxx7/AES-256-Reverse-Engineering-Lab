"""Synthetic AES modes and authenticated tampering experiment."""
from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
import os
def experiment():
    key=os.urandom(32); data=b"A"*64
    results={}
    for name,mode in [("ECB",modes.ECB()),("CBC",modes.CBC(os.urandom(16))),("CTR",modes.CTR(os.urandom(16)))]:
        enc=Cipher(algorithms.AES(key),mode).encryptor()
        c=enc.update(data)+enc.finalize()
        results[name]={"unique_blocks":len(set(c[i:i+16] for i in range(0,len(c),16)))}
    nonce=os.urandom(12); a=AESGCM(key); c=a.encrypt(nonce,data,b"lab")
    try:
        a.decrypt(nonce,bytes([c[0]^1])+c[1:],b"lab")
        results["GCM_tamper_rejected"]=False
    except InvalidTag: results["GCM_tamper_rejected"]=True
    return results
if __name__=="__main__":
    print(experiment())
