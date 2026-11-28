import socket
import sys
import time
from config import TCP_SERVICE_NAME
from utils import recv_line, resolve_service, send_line


def run_tcp_client(msg: str):
    t_total_start = time.perf_counter()

    address = resolve_service(TCP_SERVICE_NAME)
    if address is None:
        print(f"Servico '{TCP_SERVICE_NAME}' nao encontrado no DNS.")
        return

    ip, port = address

    t_req_start = time.perf_counter()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((ip, port))
        send_line(sock, msg)
        response = recv_line(sock)
    t_end = time.perf_counter()

    req_ms = (t_end - t_req_start) * 1000
    total_ms = (t_end - t_total_start) * 1000

    print(f"Resposta: {response}")
    print(f"Tempo TCP: {req_ms:.3f} ms | Tempo total: {total_ms:.3f} ms")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        texto = " ".join(sys.argv[1:])
    else:
        texto = input("Texto para analisar: ")

    run_tcp_client(texto)
