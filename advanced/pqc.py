"""Optional real ML-KEM experiment using liboqs Python bindings."""
def experiment():
    import oqs
    with oqs.KeyEncapsulation("ML-KEM-768") as receiver:
        public=receiver.generate_keypair()
        with oqs.KeyEncapsulation("ML-KEM-768") as sender:
            ciphertext,secret=sender.encap_secret(public)
        recovered=receiver.decap_secret(ciphertext)
        return {"public_key_bytes":len(public),"ciphertext_bytes":len(ciphertext),"shared_secret_matches":secret==recovered}
if __name__=="__main__":
    print(experiment())
