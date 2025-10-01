import socket

# Configuração do servidor UDP
IP = "0.0.0.0"   # escuta em todas interfaces
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((IP, PORT))

print(f"Servidor UDP rodando em {IP}:{PORT}")

while True:
    data, addr = sock.recvfrom(1024)
    print(f"Mensagem recebida de {addr}: {data.decode()}")
    resposta = f"Confirmação recebida: {data.decode()}"
    sock.sendto(resposta.encode(), addr)
