valor_casa = float(input("Digite o valor da casa: R$"))
salario = float(input("Digite o salário do comprador: R$"))
anos = int(input("Em quantos anos você vai pagar? "))
meses = anos * 12
prestacao = valor_casa / meses
limite = salario * 0.30
print(f"Para pagar uma casa de R${valor_casa:.2f} em {anos} anos, a prestação será de R${prestacao:.2f}")
if prestacao <= limite:
    print("Empréstimo APROVADO!")
else:
    print("Empréstimo NEGADO! A prestação excede 30% do seu salário.")