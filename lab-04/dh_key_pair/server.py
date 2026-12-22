# Hà Xuân Chiến - 2380612351
# Server: tạo tham số chung (p, g) và cặp khóa DH, công bố khóa công khai ra file .pem
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import dh


def generate_dh_parameters():
    # p là số nguyên tố 2048 bit, g = 2 (có thể mất vài giây đến cả phút)
    return dh.generate_parameters(generator=2, key_size=2048)


def generate_server_key_pair(parameters):
    private_key = parameters.generate_private_key()  # số bí mật a
    public_key = private_key.public_key()           # A = g^a mod p
    return private_key, public_key


def main():
    parameters = generate_dh_parameters()
    private_key, public_key = generate_server_key_pair(parameters)

    with open("server_public_key.pem", "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ))
    print("Đã lưu khóa công khai vào server_public_key.pem")


if __name__ == "__main__":
    main()
