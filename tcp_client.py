import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to TCP server.")
print("Type messages and press Enter.")
print("Type 'exit' to end the connection.")

try:
    while True:
        message = input("Enter message for TCP server: ").strip()
        if not message:
            continue

        client.sendall(message.encode())
        response = client.recv(1024)
        print("Server response:", response.decode())

        if message.lower() == "exit":
            break
finally:
    client.close()
    print("Connection closed.")