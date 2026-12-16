import re


def tem_dados_pessoais(texto):
    # procura um email (algo@algo.algo)
    if re.search(r"\S+@\S+\.\S+", texto):
        return True

    # tira o indicativo, espacos, pontos e tracos para apanhar
    # numeros escritos como 912 345 678 ou 912-345-678
    texto = texto.replace("+351", "")
    texto = re.sub(r"[ .-]", "", texto)

    # procura exatamente 9 numeros (telemovel ou nif)
    if re.search(r"(?<!\d)\d{9}(?!\d)", texto):
        return True

    return False
