import sys
from utils import resolve_service


def run_missing_client(service_name: str):
    address = resolve_service(service_name)
    if address is None:
        print(f"Servico '{service_name}' nao encontrado no DNS")
        return

    ip, port = address
    print(f"Servico '{service_name}', endereço: {ip}:{port}")


if __name__ == "__main__":
    nome = input("Nome do serviço desejado: ")
    run_missing_client(nome)
