import socket
from utils import nome_familia, nome_tipo

configs = [
    (socket.AF_INET,  socket.SOCK_STREAM),
    (socket.AF_INET,  socket.SOCK_DGRAM),
    (socket.AF_INET6, socket.SOCK_STREAM),
    (socket.AF_INET6, socket.SOCK_DGRAM),
]

for i, (familia, tipo) in enumerate(configs, 1):
    try:
        s = socket.socket(familia, tipo)
        timeout = s.gettimeout()
        t_str = "None (bloqueante)" if timeout is None else str(timeout)
        print(f"{i}. {nome_familia(familia)} + {nome_tipo(tipo)} | timeout: {t_str} | OK")
        s.close()
    except OSError as e:
        print(f"{i}. {nome_familia(familia)} + {nome_tipo(tipo)} | ERRO: {e}")

# Justificativa técnica:
# TCP (SOCK_STREAM) exige ciclo de vida orientado à conexão:
#   servidor: bind -> listen -> accept -> recv/send
#   cliente:  connect -> send/recv
#
# UDP (SOCK_DGRAM) é sem conexão:
#   servidor: bind -> recvfrom
#   cliente:  sendto  (connect opcional)
#
# Isso impacta os próximos exercícios diretamente: exercícios TCP
# precisarão gerenciar estado de conexão e encerramento correto;
# exercícios UDP precisarão lidar com ausência de garantias de
# entrega e ordenação. IPv6 muda a tupla de endereço de 2 para 4
# campos (host, port, flowinfo, scope_id), afetando bind/connect.
