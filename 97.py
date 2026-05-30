def Maior(n1, n2, n3):
    maior_valor = n1
    if n2 > maior_valor:
        maior_valor = n2
    if n3 > maior_valor:
        maior_valor = n3
    return maior_valor
valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
valor3 = float(input("Digite o terceiro valor: "))
print("\n--- ANALISANDO OS VALORES ---")
resultado_final = Maior(valor1, valor2, valor3)
print(f"O maior valor digitado foi o: {resultado_final}")