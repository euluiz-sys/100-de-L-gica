def Somador(valor1, valor2):
    resultado = valor1 + valor2
    return resultado
numero_a = float(input("Digite o primeiro valor: "))
numero_b = float(input("Digite o segundo valor: "))
print("\n--- PROCESSANDO A SOMA ---")
soma_total = Somador(numero_a, numero_b)
print(f"A soma entre {numero_a} e {numero_b} é igual a {soma_total}.")