import socket

HOST = "127.0.0.1"
PORT = 6000

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Connected to UDP server.")
print("Type messages and press Enter.")
print("Type 'exit' to end the session.")

while True:
    message = input("Enter message for UDP server: ").strip()
    if not message:
        continue

    client.sendto(message.encode(), (HOST, PORT))
    response, addr = client.recvfrom(1024)
    print("Server response:", response.decode())

    if message.lower() == "exit":
        break

client.close()
print("UDP client closed.")