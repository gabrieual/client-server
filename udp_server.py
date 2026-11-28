import socket
import threading
from app import analyze_text
from config import UDP_SERVER_HOST, UDP_SERVER_PORT, UDP_SERVICE_NAME
from utils import register_service


def handle_request(server_sock, data: bytes, addr):
    msg = data.decode("utf-8").rstrip("\r\n")
    print(f"Mensagem recebida: {msg}")
    result = analyze_text(msg)
    server_sock.sendto(result.encode("utf-8"), addr)


def start_udp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_sock:
        server_sock.bind((UDP_SERVER_HOST, UDP_SERVER_PORT))

        if not register_service(UDP_SERVICE_NAME, UDP_SERVER_HOST, UDP_SERVER_PORT):
            print("Falha ao registrar servico UDP no DNS")
            return

        print(f"Servidor UDP rodando em {UDP_SERVER_HOST}:{UDP_SERVER_PORT}")

        while True:
            data, addr = server_sock.recvfrom(4096)
            t = threading.Thread(
                target=handle_request,
                args=(server_sock, data, addr),
                daemon=True,
            )
            t.start()


if __name__ == "__main__":
    start_udp_server()
