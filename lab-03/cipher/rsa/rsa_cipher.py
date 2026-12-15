# Hà Xuân Chiến - 2380612351
from pathlib import Path

import rsa

KEYS = Path(__file__).parent / "keys"


class RSACipher:
    def generate_keys(self):
        KEYS.mkdir(exist_ok=True)
        public_key, private_key = rsa.newkeys(2048)
        (KEYS / "publicKey.pem").write_bytes(public_key.save_pkcs1())
        (KEYS / "privateKey.pem").write_bytes(private_key.save_pkcs1())

    def load_keys(self):
        private_key = rsa.PrivateKey.load_pkcs1((KEYS / "privateKey.pem").read_bytes())
        public_key = rsa.PublicKey.load_pkcs1((KEYS / "publicKey.pem").read_bytes())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode("utf-8"), key)

    def decrypt(self, ciphertext, key):
        return rsa.decrypt(ciphertext, key).decode("utf-8")

    def sign(self, message, private_key):
        return rsa.sign(message.encode("utf-8"), private_key, "SHA-256")

    def verify(self, message, signature, public_key):
        try:
            return rsa.verify(message.encode("utf-8"), signature, public_key) == "SHA-256"
        except rsa.VerificationError:
            return False
