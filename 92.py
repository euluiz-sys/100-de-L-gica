def ParOuImpar(valor):
    if valor % 2 == 0:
        print(f"O número {valor} é PAR!")
    else:
        print(f"O número {valor} é ÍMPAR!")
numero_digitado = int(input("Digite um número inteiro: "))
print("\n--- ANALISANDO A PARIDADE ---")
ParOuImpar(numero_digitado)