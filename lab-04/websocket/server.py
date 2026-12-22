# Hà Xuân Chiến - 2380612351
# Cứ 3 giây server gửi tên một loại trái cây cho mọi client đang kết nối
import random

import tornado.ioloop
import tornado.web
import tornado.websocket


class WebSocketServer(tornado.websocket.WebSocketHandler):
    clients = set()

    def open(self):
        WebSocketServer.clients.add(self)

    def on_close(self):
        WebSocketServer.clients.remove(self)

    @classmethod
    def send_message(cls, message: str):
        print(f"Sending message {message} to {len(cls.clients)} client(s).")
        for client in cls.clients:
            client.write_message(message)


class RandomWordSelector:
    def __init__(self, word_list):
        self.word_list = word_list

    def sample(self):
        return random.choice(self.word_list)


def main():
    app = tornado.web.Application(
        [(r"/websocket/", WebSocketServer)],
        websocket_ping_interval=10,
        websocket_ping_timeout=10,
    )
    app.listen(8888)
    print("Server đang chạy tại ws://localhost:8888/websocket/")

    io_loop = tornado.ioloop.IOLoop.current()
    word_selector = RandomWordSelector(["apple", "banana", "orange", "grape", "melon"])

    periodic_callback = tornado.ioloop.PeriodicCallback(
        lambda: WebSocketServer.send_message(word_selector.sample()), 3000
    )
    periodic_callback.start()
    io_loop.start()


if __name__ == "__main__":
    main()
