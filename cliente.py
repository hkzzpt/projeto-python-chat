import os
import socket
import threading

os.system("cls")

def receber(ficheiro):
    for linha in ficheiro:
        print(linha.strip())
    print("Ligação terminada.")


nome = input("O teu nome: ")
endereco = input("IP do servidor (Enter para este computador): ")
if endereco == "":
    endereco = "127.0.0.1"

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    sock.connect((endereco, PORTA))
except OSError:
    print("Não foi possível ligar ao servidor.")
    raise SystemExit

sock.sendall((nome + "\n").encode("utf-8"))
ficheiro = sock.makefile("r", encoding="utf-8")
threading.Thread(target=receber, args=(ficheiro,), daemon=True).start()

print("Escreve e carrega Enter. Privado: /pv nome mensagem. Sair: /sair")

try:
    while True:
        texto = input()
        if texto == "/sair":
            break
        sock.sendall((texto + "\n").encode("utf-8"))
except OSError:
    print("Ligação perdida.")

sock.close()
