# Hà Xuân Chiến - 2380612351
# Mở rộng câu 04: client gửi thông điệp, server mã hóa AES rồi gửi kết quả về
import tornado.ioloop
import tornado.web
import tornado.websocket
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

AES_KEY = get_random_bytes(16)  # khóa AES-128 của server, tạo mới mỗi lần chạy


class AESWebSocket(tornado.websocket.WebSocketHandler):
    def open(self):
        print("Client connected")

    def on_message(self, message):
        cipher = AES.new(AES_KEY, AES.MODE_CBC)
        encrypted = cipher.iv + cipher.encrypt(pad(message.encode(), AES.block_size))
        print(f"Encrypt '{message}' -> {encrypted.hex()}")
        self.write_message(encrypted.hex())

    def on_close(self):
        print("Client disconnected")


def main():
    app = tornado.web.Application([(r"/aes/", AESWebSocket)])
    app.listen(8889)
    print("AES WebSocket server: ws://localhost:8889/aes/  (AES key:", AES_KEY.hex() + ")")
    tornado.ioloop.IOLoop.current().start()


if __name__ == "__main__":
    main()
