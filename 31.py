import random
opcoes = ["Pedra", "Papel", "Tesoura"]
jogador = input("Escolha Pedra, Papel ou Tesoura: ").strip().capitalize()
if jogador not in opcoes:
    print("Opção inválida! Tente novamente digitando Pedra, Papel ou Tesoura.")
else:
    computador = random.choice(opcoes)
    print(f"Você escolheu: {jogador}")
    print(f"O computador escolheu: {computador}")
    if jogador == computador:
        print("Resultado: EMPATE!")
    elif (jogador == "Pedra" and computador == "Tesoura") or (jogador == "Papel" and computador == "Pedra") or (jogador == "Tesoura" and computador == "Papel"):
        print("Resultado: VOCÊ VENCEU!")
    else:
        print("Resultado: O COMPUTADOR VENCEU!")