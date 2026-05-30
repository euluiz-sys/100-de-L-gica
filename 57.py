total_homens = 0.0
total_mulheres = 0.0
while True:
    salario = float(input("Digite o salário do funcionário: R$"))
    sexo = input("Digite o sexo do funcionário (M/F): ").strip().upper()
    if sexo == 'M':
        total_homens += salario
    elif sexo == 'F':
        total_mulheres += salario
    else:
        print("Sexo inválido. O valor não foi contabilizado.")
    continuar = input("Deseja continuar cadastrando? (S/N): ").strip().upper()
    if continuar == 'N':
        break
print(f"O total de salários pagos aos HOMENS é: R${total_homens:.2f}")
print(f"O total de salários pagos às MULHERES é: R${total_mulheres:.2f}")