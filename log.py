import os #permiteo interagir com o sistema operacional
from pathlib import Path #serve para trabalhar com caminho de arquivos de forma mais segura

LOG_PATHS = {
    "sistema": "/var/log/system.log",
    "instalacao": "/var/log/install.log",
    "apache": "/var/log/apache2/access_log",
    "apache_erros": "/var/log/apache2/error_log"
}

def ler_logs():
    for tipo, caminho_str in LOG_PATHS.items():
        caminho = Path(caminho_str)

        print(f"\n Logo sendo Exibido: {tipo.upper()}")
        if caminho.exists():
            try:
                with open(caminho) as log:
                    linhas = log.readlines() [-15:] #[-15] serve para mostrar as ultimas linhas
                    for linha in linhas:
                        print(linha.strip())
            except PermissionError:
                print("Infelizmente voce não possui permissão pra isso, tente com o comando 'sudo'")

        else:
            print("Não encontramos nenhum Path")
if __name__ == '__main__':
    ler_logs()