def Maior(v1, v2):
    if v1 > v2:
        print(f"O maior valor digitado foi o primeiro: {v1}")
    elif v2 > v1:
        print(f"O maior valor digitado foi o segundo: {v2}")
    else:
        print("Não há valor maior! Ambos os números são exatamente iguais.")
num1 = float(input("Digite o primeiro valor: "))
num2 = float(input("Digite o segundo valor: "))
print("\n--- ANALISANDO OS VALORES ---")
Maior(num1, num2)