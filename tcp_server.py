import socket
import threading
from app import analyze_text
from config import TCP_SERVER_HOST, TCP_SERVER_PORT, TCP_SERVICE_NAME
from utils import recv_line, register_service, send_line


def handle_client(conn, addr):
    with conn:
        msg = recv_line(conn)
        print(f"Mensagem recebida: {msg}")
        result = analyze_text(msg)
        send_line(conn, result)


def start_tcp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sock.bind((TCP_SERVER_HOST, TCP_SERVER_PORT))
        server_sock.listen()

        if not register_service(TCP_SERVICE_NAME, TCP_SERVER_HOST, TCP_SERVER_PORT):
            print("falha ao registrar servico TCP no DNS")
            return

        print(f"Servidor TCP rodando em {TCP_SERVER_HOST}:{TCP_SERVER_PORT}")

        while True:
            conn, addr = server_sock.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()


if __name__ == "__main__":
    start_tcp_server()
