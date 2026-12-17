import asyncio
import json
import os
from dotenv import load_dotenv

from websockets.asyncio.server import serve, broadcast

load_dotenv(override=True)

clients = set()


async def handler(websocket):
    clients.add(websocket)              # add on connect
    try:
        async for message in websocket:     # the only loop
            cleaned_msg = json.loads(message)
            send_msg_to_all_clients(cleaned_msg)
    finally:
        clients.discard(websocket)      # remove on disconnect


def send_msg_to_all_clients(msg):
    broadcast(clients, json.dumps(msg))


async def main():
    print("Admin: Starting Message Server")
    server = await serve(handler, "", int(os.getenv('port')))
    await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())