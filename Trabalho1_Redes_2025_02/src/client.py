import socket

# Configuração do cliente UDP
SERVER_IP = "192.168.1.7"   # IP do servidor (da VM)
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Cliente UDP iniciado. Digite mensagens para enviar.")

while True:
    msg = input("Você: ")
    if msg.lower() == "sair":
        break
    sock.sendto(msg.encode(), (SERVER_IP, PORT))
    data, _ = sock.recvfrom(1024)
    print("Servidor:", data.decode())
