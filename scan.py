# Run ONLY on your own home network
import socket
target = input("Your router IP (Default Gateway): ").strip()
print("Scanning... Ctrl+C to stop")
while True:
    for port in range(1, 201):
        s = socket.socket()
        s.settimeout(0.05)
        s.connect_ex((target, port))
        s.close()
