valor_inicial = int(input("Digite o primeiro Valor: "))
valor_final = int(input("Digite o último Valor: "))
incremento = int(input("Digite o incremento: "))
if incremento <= 0:
    incremento = 1
print("Contagem: ", end="")
contador = valor_inicial
if valor_inicial <= valor_final:
    while contador <= valor_final:
        print(f"{contador} ", end="")
        contador += incremento
else:
    while contador >= valor_final:
        print(f"{contador} ", end="")
        contador -= incremento
print("Acabou!")