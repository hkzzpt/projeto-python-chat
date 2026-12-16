import os
import socket
import threading

from protecao import tem_dados_pessoais

os.system("cls")

PORTA = 5050

clientes = {}


def enviar(sock, texto):
    sock.sendall((texto + "\n").encode("utf-8"))


def enviar_todos(texto):
    for sock in list(clientes.values()):
        try:
            enviar(sock, texto)
        except OSError:
            pass


def mensagem_privada(nome, texto):
    # texto tem o formato: /pv destino mensagem
    partes = texto.split(" ", 2)

    if len(partes) < 3:
        enviar(clientes[nome], "Uso: /pv nome mensagem")
    elif partes[1] not in clientes:
        enviar(clientes[nome], "Utilizador não encontrado.")
    else:
        destino = partes[1]
        mensagem = partes[2]
        enviar(clientes[destino], "[privado de " + nome + "] " + mensagem)
        enviar(clientes[nome], "[privado para " + destino + "] " + mensagem)


def tratar_cliente(sock):
    # criar logs
    ficheiro = sock.makefile("r", encoding="utf-8")
    nome = None

    try:
        # a primeira linha que o cliente envia e o nome
        nome = ficheiro.readline().strip().replace(" ", "_")

        if nome == "" or nome in clientes:
            enviar(sock, "Nome inválido ou já em uso.")
            return

        clientes[nome] = sock
        print(nome, "entrou")
        enviar_todos(nome + " entrou no chat.")

        # as linhas seguintes sao mensagens
        for linha in ficheiro:
            texto = linha.strip()

            if texto == "":
                continue

            if tem_dados_pessoais(texto):
                enviar(sock, "Mensagem bloqueada: não podes enviar emails nem números de 9 dígitos.")
            elif texto.startswith("/pv "):
                mensagem_privada(nome, texto)
            else:
                enviar_todos(nome + ": " + texto)

    except OSError:
        pass
    finally:
        # quando o cliente sai tira o da lista
        if clientes.get(nome) is sock:
            del clientes[nome]
            print(nome, "saiu")
            enviar_todos(nome + " saiu do chat.")
        sock.close()


servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", PORTA))
servidor.listen()
print("Servidor a correr na porta", PORTA)

while True:
    sock, endereco = servidor.accept()
    threading.Thread(target=tratar_cliente, args=(sock,), daemon=True).start()
