salario = float(input("Digite o salário atual: R$"))
genero = input("Digite o gênero (M para Masculino / F para Feminino): ").strip().upper()
anos = int(input("Há quantos anos trabalha na empresa? "))
if genero == 'F':
    if anos < 15:
        aumento = salario * 0.05
    elif anos <= 20:
        aumento = salario * 0.12
    else:
        aumento = salario * 0.23
elif genero == 'M':
    if anos < 20:
        aumento = salario * 0.03
    elif anos <= 30:
        aumento = salario * 0.13
    else:
        aumento = salario * 0.25
else:
    aumento = 0
    print("Opção de gênero inválida.")
novo_salario = salario + aumento
if genero == 'F' or genero == 'M':
    print(f"O novo salário reajustado será de R${novo_salario:.2f}")