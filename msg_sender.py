import json
import sys
import os
from dotenv import load_dotenv
from textual.app import App
from textual.widgets import Input, RichLog
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed

load_dotenv(override=True)

class MyApp(App):
    CSS = """
    RichLog {
        border: round green;
        padding: 0 1;
        margin: 1 2;
    }

    Input {
        margin: 0 2;
    }
    """

    def compose(self):
        yield RichLog(wrap=True)
        yield Input(placeholder="Enter message...")

    async def on_mount(self):
        self.websocket = await connect(f"ws://localhost:{os.getenv('port')}")
        self.run_worker(self.listener())

    async def listener(self):
        log = self.query_one(RichLog)
        async for message in self.websocket:
            data = json.loads(message)
            log.write(f"{data['usr_name']}: {data['msg']}")

    async def on_input_submitted(self, event):
        msg = event.value

        if msg == "exit":
            self.exit()
            return

        event.input.value = ""
        data = {"usr_name": usr_name, "msg": msg}
        try:
            await self.websocket.send(json.dumps(data))
        except ConnectionClosed:
            self.query_one(RichLog).write("Disconnected from server. Restart the app.")


usr_name = input("User-Name: ")

if usr_name == "":
    print("Invalid username, program terminated")
    sys.exit(0)

MyApp().run()