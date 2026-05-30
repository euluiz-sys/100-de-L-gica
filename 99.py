def Potencia(base, expoente):
    resultado = base ** expoente
    return resultado
valor_base = float(input("Digite o valor da base: "))
valor_expoente = float(input("Digite o valor do expoente: "))
print("\n--- CALCULANDO A EXPONENCIAÇÃO ---")
resultado_final = Potencia(valor_base, valor_expoente)
print(f"O resultado de {valor_base} elevado a {valor_expoente} é igual a: {resultado_final}")