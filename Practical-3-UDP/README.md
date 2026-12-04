# UDP-Based Multi-Client Chat Application

## Aim

To build a small group chat in which two or more Python clients exchange messages through one UDP server.

## UDP theory

UDP (User Datagram Protocol) sends independent datagrams without first establishing a connection. It has low overhead, but does not guarantee that a message will arrive or arrive in order. This practical demonstrates message exchange; it does not provide guaranteed messaging.

## Client-server architecture

- The server uses an IPv4 UDP socket (`socket.AF_INET` and `socket.SOCK_DGRAM`) at `127.0.0.1:5001`.
- Each client chooses a chat name and registers with the server.
- The server stores each client's address and name in a dictionary.
- When a client sends a message, the server forwards it to every other registered client.
- Join and leave notifications are sent to the other clients. Typing `exit` leaves the chat.
- Each client uses a small background thread to display incoming messages while the user continues typing.

## How to run

Open a terminal in this folder and start the server:

```powershell
python server.py
```

Open a separate terminal for each participant and run one command per terminal:

- Terminal 2: `python client.py`
- Terminal 3: `python client2.py`
- Terminal 4: `python client3.py`

Enter a different chat name in each, for example Alice, Bob, and Charlie. Type a message and press Enter to send it. Type `exit` to leave. Stop the server with Ctrl+C.

## Example conversation

1. Alice sends `Hello everyone!`; Bob and Charlie see `[Alice]: Hello everyone!`.
2. Bob sends `Hi Alice!`; Alice and Charlie see `[Bob]: Hi Alice!`.
3. Charlie sends `Hello Alice and Bob!`; Alice and Bob see `[Charlie]: Hello Alice and Bob!`.
4. Alice sends `How are you both?`; Bob and Charlie see `[Alice]: How are you both?`.

The sender's own messages are displayed by the server, not echoed back to that sender's client.

## Screenshots

The genuine terminal screenshots are saved in the `Screenshots` folder:

- `Screenshot 2026-12-04 111349.png` — server startup and received group messages.
- `Screenshot 2026-12-04 111802.png` — Rehan's client receiving group messages.
- `Screenshot 2026-12-04 111850.png` — Monish's client receiving group messages.
- `Screenshot 2026-12-04 111943.png` — Chintu's client receiving group messages.

These captures show the group conversation. A separate screenshot of a client typing `exit` has not been captured yet.
