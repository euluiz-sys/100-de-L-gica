peso = float(input("Digite o seu peso em Kg: "))
altura = float(input("Digite a sua altura em metros: "))
imc = peso / (altura ** 2)
print(f"O seu IMC é de {imc:.1f}")
if imc < 18.5:
    print("Classificação: Abaixo do peso")
elif imc < 25:
    print("Classificação: Peso ideal")
elif imc < 30:
    print("Classificação: Sobrepeso")
elif imc < 40:
    print("Classificação: Obesidade")
else:
    print("Classificação: Obesidade mórbida")