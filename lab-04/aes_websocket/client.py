# Hà Xuân Chiến - 2380612351
import asyncio

import tornado.websocket


async def main():
    connection = await tornado.websocket.websocket_connect("ws://localhost:8889/aes/")
    loop = asyncio.get_running_loop()
    while True:
        # input() chạy ở luồng phụ để không chặn kết nối
        message = await loop.run_in_executor(None, input, "Enter message ('exit' to quit): ")
        if message == "exit":
            break
        await connection.write_message(message)
        print("Encrypted (IV + ciphertext, hex):", await connection.read_message())
    connection.close()


if __name__ == "__main__":
    asyncio.run(main())
