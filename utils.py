import socket

FAMILIA_NOMES = {
    socket.AF_INET: "AF_INET",
    socket.AF_INET6: "AF_INET6",
}

TIPO_NOMES = {
    socket.SOCK_STREAM: "SOCK_STREAM",
    socket.SOCK_DGRAM: "SOCK_DGRAM",
}
def nome_familia(f):
    return FAMILIA_NOMES.get(f, str(f))

def nome_tipo(t):
    return TIPO_NOMES.get(t, str(t))
