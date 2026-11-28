import socket
import threading
from config import NAME_SERVER_HOST, NAME_SERVER_PORT
from utils import recv_line, send_line

services = {}
services_lock = threading.Lock()


def handle_client(conn, addr):
    with conn:
        line = recv_line(conn)
        if not line:
            return

        parts = line.split()
        command = parts[0].upper()

        if command == "REGISTER":
            if len(parts) != 4:
                send_line(conn, "ERR FORMATO_INVALIDO")
                return

            name = parts[1]
            ip = parts[2]

            try:
                port = int(parts[3])
            except ValueError:
                send_line(conn, "ERR PORTA_INVALIDA")
                return

            if port < 1 or port > 65535:
                send_line(conn, "ERR PORTA_INVALIDA")
                return

            with services_lock:
                services[name] = (ip, port)
            print(f"Serviço {name} registrado no endereço {ip}:{port}")
            send_line(conn, "OK")

        elif command == "RESOLVE":
            if len(parts) != 2:
                send_line(conn, "ERR FORMATO_INVALIDO")
                return

            name = parts[1]

            with services_lock:
                result = services.get(name)

            if result is None:
                print(f"Serviço {name} não encontrado")
                send_line(conn, "ERR NOT_FOUND")
                return

            ip, port = result
            send_line(conn, f"OK {ip} {port}")
            print(f"Enviando consulta ao serviço {name} com endereço {ip}:{port}")

        else:
            send_line(conn, "ERR FORMATO_INVALIDO")


def start_dns():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sock.bind((NAME_SERVER_HOST, NAME_SERVER_PORT))
        server_sock.listen()
        print(f"DNS rodando em {NAME_SERVER_HOST}:{NAME_SERVER_PORT}")

        while True:
            conn, addr = server_sock.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()


if __name__ == "__main__":
    start_dns()
