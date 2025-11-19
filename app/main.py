import unicodedata
from collections import Counter

def removedor_de_acento (texto):
    # Remove os acentos
    texto_norm = unicodedata.normalize("NFD",texto)
    texto_sem_acento = "".join(char for char in texto_norm if unicodedata.category(char) != "Mn")
    return texto_sem_acento


# Aqui são os dados que vão ser retirados do formulario para enviar na função
'''entrada_usuario01 = input("Digite uma frase ou palavra: ")
entrada_usuario02 = input("Digite um frase ou palavra:")'''



def comparador (entrada_usuario01,entrada_usuario02):
    entrada_usuario01_form = removedor_de_acento(entrada_usuario01.lower())
    entrada_usuario02_form = removedor_de_acento(entrada_usuario02.lower())
    if Counter(entrada_usuario01) == Counter(entrada_usuario02):
        print("Deu certo!!")
        return "São anagramas! ✔"
    else:
        return "Não são anagramas ❌"


