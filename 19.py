nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
print(f"A média de {nome} é {media:.1f}")
if media > 7.0:
    print("O aluno teve um BOM aproveitamento!")
else:
    print("O aluno NÃO teve um bom aproveitamento.")