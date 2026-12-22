# Hà Xuân Chiến - 2380612351
# Server chat: trao khóa AES cho từng client bằng RSA, rồi chuyển tin nhắn đã mã hóa AES.
import socket
import threading

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

# Khởi tạo server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(("localhost", 12345))
server_socket.listen(5)

# Cặp khóa RSA của server
server_key = RSA.generate(2048)
print("Server đang chạy tại localhost:12345, chờ client kết nối...")

# Danh sách client đang kết nối: (socket, khóa AES riêng của client đó)
clients = []


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv + ciphertext  # gửi kèm IV ở 16 byte đầu


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[:AES.block_size]
    ciphertext = encrypted_message[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ciphertext), AES.block_size).decode()


def handle_client(client_socket, client_address):
    print(f"Connected with {client_address}")

    # 1. Gửi khóa công khai RSA của server cho client
    client_socket.send(server_key.publickey().export_key(format="PEM"))

    # 2. Nhận khóa công khai RSA của client
    client_received_key = RSA.import_key(client_socket.recv(2048))

    # 3. Tạo khóa AES, mã hóa bằng khóa công khai của client rồi gửi đi
    aes_key = get_random_bytes(16)
    cipher_rsa = PKCS1_OAEP.new(client_received_key)
    client_socket.send(cipher_rsa.encrypt(aes_key))

    clients.append((client_socket, aes_key))

    # 4. Nhận tin, giải mã, mã hóa lại bằng khóa của từng client khác rồi chuyển tiếp
    try:
        while True:
            encrypted_message = client_socket.recv(1024)
            if not encrypted_message:  # client tắt ngang
                break
            decrypted_message = decrypt_message(aes_key, encrypted_message)
            print(f"Received from {client_address}: {decrypted_message}")
            if decrypted_message == "exit":
                break
            for client, key in list(clients):
                if client != client_socket:
                    client.send(encrypt_message(key, decrypted_message))
    except (ConnectionError, ValueError):
        pass

    clients.remove((client_socket, aes_key))
    client_socket.close()
    print(f"Connection with {client_address} closed")


# Chấp nhận kết nối, mỗi client chạy trên một luồng riêng
while True:
    client_socket, client_address = server_socket.accept()
    threading.Thread(target=handle_client, args=(client_socket, client_address), daemon=True).start()
