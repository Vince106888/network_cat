import socket

HOST = "0.0.0.0"
PORT = 6000

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print(f"[LISTENING] UDP server is listening on {HOST}:{PORT}")

while True:
    data, addr = server.recvfrom(1024)
    message = data.decode().strip()
    print(f"[RECEIVED from {addr}] {message}")

    if message.lower() == "exit":
        server.sendto(b"UDP session ended", addr)
    else:
        server.sendto(b"Message received by UDP server", addr)