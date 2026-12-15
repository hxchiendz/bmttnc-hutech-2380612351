# Hà Xuân Chiến - 2380612351
from hashlib import sha256
from pathlib import Path

import ecdsa

KEYS = Path(__file__).parent / "keys"


class ECCCipher:
    def generate_keys(self):
        KEYS.mkdir(exist_ok=True)
        private_key = ecdsa.SigningKey.generate(curve=ecdsa.NIST256p)
        public_key = private_key.get_verifying_key()  # Q = d * G
        (KEYS / "privateKey.pem").write_bytes(private_key.to_pem())
        (KEYS / "publicKey.pem").write_bytes(public_key.to_pem())

    def load_keys(self):
        private_key = ecdsa.SigningKey.from_pem((KEYS / "privateKey.pem").read_bytes())
        public_key = ecdsa.VerifyingKey.from_pem((KEYS / "publicKey.pem").read_bytes())
        return private_key, public_key

    def sign(self, message, private_key):
        return private_key.sign(message.encode("utf-8"), hashfunc=sha256)

    def verify(self, message, signature, public_key):
        try:
            return public_key.verify(signature, message.encode("utf-8"), hashfunc=sha256)
        except ecdsa.BadSignatureError:
            return False
