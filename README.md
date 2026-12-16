# Sistema de Chat

Chat em Python (cliente-servidor) que funciona na linha de comandos (CMD).
Não é preciso instalar nada.

## Como usar

1. Num computador, abre o CMD na pasta do projeto e corre o servidor:

   `python servidor.py`

2. Em cada computador que queira conversar, abre outro CMD e corre:

   `python cliente.py`

3. Escreve o teu nome. Na pergunta do IP:
   - carrega Enter se o servidor estiver no mesmo computador;
   - ou escreve o IP do computador do servidor (descobre-se com `ipconfig`).

## Comandos

- Escrever e carregar Enter: envia a mensagem para todos.
- `/pv nome mensagem`: mensagem privada.
- `/sair`: sair do chat.

## Filtro

O servidor bloqueia mensagens com e-mails ou números de 9 dígitos (telemóvel e NIF).

## Ficheiros

- `servidor.py`: recebe as ligações e reenvia as mensagens.
- `cliente.py`: liga ao servidor, envia e mostra as mensagens.
- `protecao.py`: função que deteta e-mails e números de 9 dígitos.
