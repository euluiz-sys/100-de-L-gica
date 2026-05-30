def SuperSomador(valor1, valor2):
    menor = min(valor1, valor2)
    maior = max(valor1, valor2)
    soma_acumulada = 0
    for numero in range(menor, maior + 1):
        soma_acumulada += numero
    return soma_acumulada
primeiro_numero = int(input("Digite o primeiro valor do intervalo: "))
segundo_numero = int(input("Digite o segundo valor do intervalo: "))
print("\n--- PROCESSANDO O SUPER SOMADOR ---")
resultado_final = SuperSomador(primeiro_numero, segundo_numero)
print(f"A soma de todos os valores no intervalo fechado é igual a: {resultado_final}")