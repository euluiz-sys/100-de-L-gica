nome = input("Digite o nome do funcionário: ")
salario = float(input("Digite o salário atual: R$"))
anos = int(input("Quantos anos o funcionário trabalha na empresa? "))
if anos <= 3:
    aumento = salario * 0.03
elif anos < 10:
    aumento = salario * 0.125
else:
    aumento = salario * 0.20
novo_salario = salario + aumento
print(f"O funcionário {nome} terá um novo salário de R${novo_salario:.2f}")