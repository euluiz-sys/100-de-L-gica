def Contador(inicio, fim, incremento):
    passo = abs(incremento)
    if passo == 0:
        passo = 1
    if inicio <= fim:
        for contador in range(inicio, fim + 1, passo):
            print(f"{contador} >> ", end="")
    else:
        for contador in range(inicio, fim - 1, -passo):
            print(f"{contador} >> ", end="")
    print("FIM")
inicio_usuario = int(input("Digite o valor de INÍCIO: "))
fim_usuario = int(input("Digite o valor de FIM: "))
incremento_usuario = int(input("Digite o valor do INCREMENTO (salto): "))
print("\n--- RESULTADO DA CONTAGEM ---")
Contador(inicio_usuario, fim_usuario, incremento_usuario)