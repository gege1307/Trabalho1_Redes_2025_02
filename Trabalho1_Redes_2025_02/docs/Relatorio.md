# Relatório – Trabalho I de Redes de Computadores
## Comunicação P2P com UDP

### 1. Introdução
O presente trabalho tem como objetivo implementar e analisar um sistema de comunicação em rede utilizando o protocolo UDP em um ambiente P2P (peer-to-peer).  
A proposta é consolidar os conceitos estudados em sala de aula, compreendendo na prática a diferença entre TCP e UDP, a importância do endereçamento IP e o funcionamento de sockets na linguagem Python.

### 2. Arquitetura P2P
Uma rede P2P é caracterizada pela ausência de um servidor central fixo: cada nó (peer) pode atuar tanto como cliente quanto como servidor.  
No trabalho, implementamos uma **versão estática**, onde os peers precisam conhecer previamente os endereços uns dos outros.  
Exemplos reais de redes P2P:
- **BitTorrent**: compartilhamento de arquivos em larga escala.
- **Skype (versão antiga)**: chamadas VoIP descentralizadas.
- **Blockchain**: manutenção de registros distribuídos.

### 3. Protocolo Utilizado
Optamos pelo **UDP (User Datagram Protocol)** em vez do TCP.  
- **Vantagens:** rapidez, baixa latência, simplicidade.  
- **Desvantagens:** não garante entrega, ordem ou integridade (precisaria de mecanismos extras).  

Essa escolha é coerente com aplicações que precisam de velocidade acima de confiabilidade absoluta (ex.: jogos online, streaming, VoIP).

### 4. Implementação Técnica
O sistema foi implementado em Python 3.x.  

**server.py**
- Cria um socket UDP e escuta em uma porta definida (ex.: 5000).
- Recebe mensagens enviadas pelos peers.
- Responde confirmando o recebimento.

**client.py**
- Cria um socket UDP.
- Permite que o usuário digite mensagens para enviar a um servidor/peer.
- Recebe e exibe a resposta.

A separação entre cliente e servidor foi feita para simplificar os testes, mas ambos podem coexistir em um mesmo peer.

### 5. Cenário Real Simulado
Os testes foram realizados em uma VM com Linux Mint rodando no VirtualBox:
- Endereço IP: `192.168.1.7`
- Máscara: `/24`
- Gateway: `192.168.1.1`

Foram executados dois terminais simultâneos na VM:
- Um rodando `server.py`.
- Outro rodando `client.py`.

Além disso, o cliente também foi executado em outra máquina da rede local, enviando mensagens para o IP da VM.  
O servidor respondeu normalmente, confirmando que a comunicação UDP entre máquinas distintas foi estabelecida.

### 6. Testes Realizados
- **Teste 1 – Localhost:** cliente e servidor na mesma máquina → mensagens trocadas com sucesso.  
- **Teste 2 – Rede local:** cliente em outra máquina enviando mensagens para `192.168.1.7` → comunicação confirmada.  
- **Teste 3 – Múltiplas mensagens:** envio repetitivo de mensagens → servidor respondeu a todas.  

### 7. Análise Crítica
- UDP é eficiente para comunicações rápidas, mas inseguro para cenários críticos.  
- Em um sistema P2P real, seria necessário implementar:
  - Retransmissão em caso de perda de pacotes.
  - Confirmação de entrega.
  - Controle de congestionamento.

Apesar disso, para fins acadêmicos, o modelo apresentado cumpre a proposta de demonstrar a troca de mensagens entre peers usando UDP.

### 8. Conclusão
O trabalho possibilitou a aplicação prática dos conceitos de redes de computadores, consolidando o entendimento de:
- Estrutura de uma rede P2P.  
- Diferenças entre TCP e UDP.  
- Configuração de sockets em Python.  
- Importância da configuração de IPs em máquinas virtuais.  

A atividade mostra, em pequena escala, como sistemas maiores como torrents ou VoIP podem funcionar de forma descentralizada sobre UDP.
