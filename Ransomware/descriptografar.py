from cryptography.fernet import Fernet
import os

def carregar_chave():
    return open("chave.key", "rb").read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_descriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in {"script.py", "descriptografar.py", "LEIA ISSO.txt"} and not nome.endswith(".key") and nome.endswith(".txt"):
                lista.append(caminho)
    return lista

def main():
    pasta_alvo = "arquivos_teste"
    chave = carregar_chave()
    arquivos = encontrar_arquivos(pasta_alvo)
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)

    nota = os.path.join(pasta_alvo, "LEIA ISSO.txt")
    if os.path.exists(nota):
        os.remove(nota)

    print("Arquivos restaurados com sucesso!")

if __name__ == "__main__":
    main()

