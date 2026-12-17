# Terminal Chat App

A real-time chat app that runs in the terminal, built with Python, WebSockets and [Textual](https://github.com/Textualize/textual).

## Demo

![Chat demo](chat-readme/assets/demo.gif)

## Screenshot

![Chat window](chat-readme/assets/chat.png)

## Features

- Messages are broadcast to every connected client
- Type messages while new ones keep appearing above
- Username shown with each message
- Type `exit` to leave the chat

## Requirements

- A recent version of Python 3
- `websockets` and `textual`

## Installation

```bash
pip install websockets textual
```

## Usage

1. Start the server:

```bash
python3 server.py
```

2. Open another terminal for each user and run:

```bash
python3 msg_sender.py
```

3. Enter a username, then start chatting.

## How It Works

- `server.py` keeps a set of connected clients and broadcasts each message to all of them.
- `msg_sender.py` sends messages as JSON and listens for new ones in a background worker.

## Configuration

The app uses `ws://localhost:8001`, so server and clients run on the same computer. To change the port, edit it in both `server.py` and `msg_sender.py`.
