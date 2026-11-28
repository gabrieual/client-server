import socket
import sys
import time
from config import SOCKET_TIMEOUT, UDP_SERVICE_NAME
from utils import resolve_service


def run_udp_client(msg: str):
    t_total_start = time.perf_counter()

    address = resolve_service(UDP_SERVICE_NAME)
    if address is None:
        print(f"servico '{UDP_SERVICE_NAME}' nao encontrado no DNS")
        return

    ip, port = address

    t_req_start = time.perf_counter()
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.settimeout(SOCKET_TIMEOUT)
            sock.sendto(msg.encode("utf-8"), (ip, port))
            data, _ = sock.recvfrom(4096)
            response = data.decode("utf-8").rstrip("\r\n")
    except socket.timeout:
        print("Timeout para a resposta do servidor UDP")
        return
    t_end = time.perf_counter()

    req_ms = (t_end - t_req_start) * 1000
    total_ms = (t_end - t_total_start) * 1000

    print(f"Resposta: {response}")
    print(f"Tempo UDP: {req_ms:.3f} ms | tempo total: {total_ms:.3f} ms")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        texto = " ".join(sys.argv[1:])
    else:
        texto = input("Texto para analisar: ")

    run_udp_client(texto)
