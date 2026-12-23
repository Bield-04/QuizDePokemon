def QI():
    while True:
        qi = input(": ").strip().lower()

        if qi == "d":
            print("Certa resposta")
            break
        elif qi in ("a", "b", "c"):
            print("Você deve se sentir humilhado por não saber uma pergunta tão simples")
            break
        else:
            print("Para de ir na resenha e responde direito")


def QII(resposta_correta):
    while True:
        resposta = input(": ").strip().lower()

        if resposta == "a":
            print("Certa resposta")
            break
        elif resposta in ("b", "c", "d"):
            print("Você deve se sentir humilhado por não saber uma pergunta tão simples")
            break
        else:
            print("Para de ir na resenha e responde direito")
