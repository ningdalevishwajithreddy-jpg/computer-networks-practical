import socket
import threading


SERVER_ADDRESS = ("127.0.0.1", 5001)
BUFFER_SIZE = 1024

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    client_name = input("Enter your chat name: ").strip()
    if client_name and "|" not in client_name:
        break
    print("Please enter a name without the | character.")

client_socket.sendto(
    f"JOIN|{client_name}".encode("utf-8"), SERVER_ADDRESS
)

stop_receiving = threading.Event()
client_socket.settimeout(0.5)


def receive_messages():
    while not stop_receiving.is_set():
        try:
            data, _ = client_socket.recvfrom(BUFFER_SIZE)
        except socket.timeout:
            continue
        except OSError:
            break

        parts = data.decode("utf-8").split("|", 2)
        if parts[0] == "MESSAGE" and len(parts) == 3:
            print(f"\n[{parts[1]}]: {parts[2]}", flush=True)
        elif parts[0] == "JOIN" and len(parts) == 2:
            print(f"\n{parts[1]} joined the chat.", flush=True)
        elif parts[0] == "LEAVE" and len(parts) == 2:
            print(f"\n{parts[1]} left the chat.", flush=True)


receiver_thread = threading.Thread(target=receive_messages, daemon=True)
receiver_thread.start()

print("Type a message and press Enter. Type 'exit' to leave.", flush=True)

try:
    while True:
        text = input("> ")
        if text.lower() == "exit":
            client_socket.sendto(b"EXIT", SERVER_ADDRESS)
            break

        client_socket.sendto(
            f"MSG|{client_name}|{text}".encode("utf-8"), SERVER_ADDRESS
        )
except KeyboardInterrupt:
    client_socket.sendto(b"EXIT", SERVER_ADDRESS)
finally:
    stop_receiving.set()
    client_socket.close()
    receiver_thread.join(timeout=1)
    print("You left the chat.", flush=True)
