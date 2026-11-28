import socket
from config import NAME_SERVER_HOST, NAME_SERVER_PORT


def send_line(sock, msg: str) -> None:
    if not msg.endswith("\n"):
        msg += "\n"
    sock.sendall(msg.encode("utf-8"))


def recv_line(sock) -> str:
    chunks = []
    while True:
        data = sock.recv(1024)
        if not data:
            break
        chunks.append(data)
        if b"\n" in data:
            break

    raw = b"".join(chunks).decode("utf-8")
    return raw.split("\n", 1)[0].rstrip("\r")


def register_service(name: str, host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((NAME_SERVER_HOST, NAME_SERVER_PORT))
        send_line(sock, f"REGISTER {name} {host} {port}")
        response = recv_line(sock)
    return response == "OK"


def resolve_service(name: str):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((NAME_SERVER_HOST, NAME_SERVER_PORT))
        send_line(sock, f"RESOLVE {name}")
        response = recv_line(sock)

    parts = response.split()
    if len(parts) == 3 and parts[0] == "OK":
        return parts[1], int(parts[2])
    return None
