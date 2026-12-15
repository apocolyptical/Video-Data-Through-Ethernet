import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("Change this with IP Address", 1234))
s.listen(5)
print("hi")
while True:
    client, addr = s.accept()
    print("hello")
    print(f"{addr} connected")
    client.send(bytes("Welcome", "utf-8"))