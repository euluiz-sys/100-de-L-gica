valor = int(input("Digite um valor: "))
print("Contagem: ", end="")
for contador in range(valor + 1):
    print(f"{contador}, ", end="")
print("FIM!")