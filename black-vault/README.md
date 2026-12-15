# Operation Black Vault
Open https://willxxx7.github.io/AES-256-Reverse-Engineering-Lab/black-vault/ . All evidence is fictional and generated locally. No real keys or files.
1. Decode VkFVTFQ= (VAULT). Encoding is not encryption.
2. Recover the NIST block; expected 00112233445566778899aabbccddeeff.
3. Generate evidence, identify AES-GCM, 256-bit key, 12-byte nonce and 16-byte tag. Copy the supplied recovery key into the input. Expected: CASE BV-042 | ARCHIVE VERIFIED | ACCESS AUTHORISED.
4. Test modified ciphertext; authentication must fail. Repeat original recovery.
5. Generate CBC evidence; expected BLACK VAULT TRAINING RECORD. Web Crypto uses PKCS#7 padding for CBC. Compare ECB patterns in the visual lab.
6. Download JSON and independently verify using Python with cryptography installed:
```python
import json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
with open("black-vault-evidence.json") as f:
    e=json.load(f)
b=bytes.fromhex
p=AESGCM(b(e["recovery_key_hex"])).decrypt(b(e["nonce_hex"]),b(e["ciphertext_hex"]+e["tag_hex"]),None)
print(p.decode())
```
CyberChef: use AES Decrypt with hex key and nonce, GCM mode, hex ciphertext and separate hex tag if the version supports it. Verify against Python; interfaces vary.
7. Record evidence, hypothesis, configuration, output, negative test, limitations. Ask a local AI reviewer to explain the supplied synthetic configuration without treating its claims as proof.
Keys are supplied deliberately. This is implementation reconstruction, not key cracking. The JSON contains a training key and must not be treated as a production format.
