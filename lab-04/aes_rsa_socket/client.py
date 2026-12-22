# Hà Xuân Chiến - 2380612351
import socket
import threading

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad

# Kết nối tới server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client_socket.connect(("localhost", 12345))
except ConnectionRefusedError:
    raise SystemExit("Chưa bật server. Hãy chạy server.py trước rồi mới chạy client.py")

# Cặp khóa RSA của client
client_key = RSA.generate(2048)

# Nhận khóa công khai của server, gửi khóa công khai của mình
server_public_key = RSA.import_key(client_socket.recv(2048))
client_socket.send(client_key.publickey().export_key(format="PEM"))

# Nhận khóa AES đã mã hóa, giải mã bằng khóa riêng RSA của mình
encrypted_aes_key = client_socket.recv(2048)
aes_key = PKCS1_OAEP.new(client_key).decrypt(encrypted_aes_key)


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.iv + cipher.encrypt(pad(message.encode(), AES.block_size))


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[:AES.block_size]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(encrypted_message[AES.block_size:]), AES.block_size).decode()


def receive_messages():
    try:
        while True:
            encrypted_message = client_socket.recv(1024)
            if not encrypted_message:
                break
            print("Received:", decrypt_message(aes_key, encrypted_message))
    except OSError:  # socket đã đóng khi gõ exit
        pass


# Luồng nhận tin chạy song song với luồng gửi tin
threading.Thread(target=receive_messages, daemon=True).start()

print("Đã kết nối server. Gõ tin nhắn rồi Enter.")
while True:
    message = input("Enter message ('exit' to quit): ")
    try:
        client_socket.send(encrypt_message(aes_key, message))
    except ConnectionError:
        raise SystemExit("Server đã tắt. Hãy bật lại server.py")
    if message == "exit":
        break

client_socket.close()
