import socket


SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5001
BUFFER_SIZE = 1024

clients = {}

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((SERVER_HOST, SERVER_PORT))

print(f"UDP chat server is running on {SERVER_HOST}:{SERVER_PORT}", flush=True)

try:
    while True:
        try:
            data, client_address = server_socket.recvfrom(BUFFER_SIZE)
        except ConnectionResetError:
            print("A UDP client is no longer reachable; continuing to listen.", flush=True)
            continue

        message = data.decode("utf-8")
        parts = message.split("|", 2)
        command = parts[0]

        if command == "JOIN" and len(parts) == 2:
            client_name = parts[1]
            clients[client_address] = client_name
            print(f"{client_name} joined the chat.", flush=True)

            for other_address in clients:
                if other_address != client_address:
                    server_socket.sendto(
                        f"JOIN|{client_name}".encode("utf-8"), other_address
                    )

        elif command == "MSG" and len(parts) == 3:
            if client_address in clients:
                client_name = clients[client_address]
                text = parts[2]
                print(f"{client_name}: {text}", flush=True)

                outgoing_message = f"MESSAGE|{client_name}|{text}".encode("utf-8")
                for other_address in clients:
                    if other_address != client_address:
                        server_socket.sendto(outgoing_message, other_address)

        elif command == "EXIT":
            if client_address in clients:
                client_name = clients.pop(client_address)
                print(f"{client_name} left the chat.", flush=True)

                for other_address in clients:
                    server_socket.sendto(
                        f"LEAVE|{client_name}".encode("utf-8"), other_address
                    )

except KeyboardInterrupt:
    print("\nStopping the chat server...", flush=True)
finally:
    server_socket.close()
    print("Server socket closed.", flush=True)
