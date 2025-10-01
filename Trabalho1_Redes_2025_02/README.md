# Trabalho I – Redes de Computadores (2025/2)

Implementação de uma rede **P2P sobre UDP** em Python.  
O projeto foi realizado em máquina virtual Linux Mint no VirtualBox, utilizando rede local com IP real (192.168.1.7).

## Estrutura do Repositório
```
Trabalho1_Redes_2025_02/
│── README.md
│── docs/
│   └── Relatorio.md
│── src/
    ├── server.py
    └── client.py
```

## Como executar
1. Clonar o repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/Trabalho1_Redes_2025_02.git
   cd Trabalho1_Redes_2025_02/src
   ```

2. Iniciar o servidor:
   ```bash
   python3 server.py
   ```

3. Iniciar o cliente em outro terminal:
   ```bash
   python3 client.py
   ```

4. Digitar mensagens no cliente → o servidor responde automaticamente.

## Cenário de Teste
- Ambiente: **Linux Mint em VM VirtualBox**  
- IP: `192.168.1.7`  
- Rede: NAT configurada para acesso em LAN  

## Observações
- Modelo **P2P estático**: cada peer conhece o IP do outro.  
- Comunicação via **UDP** (rápida, mas não garante entrega).  
- Código comentado e pronto para ser expandido em rede com múltiplos peers.
