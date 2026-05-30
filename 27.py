nota1 = float(input("Digite a primeira nota do aluno: "))
nota2 = float(input("Digite a segunda nota do aluno: "))
media = (nota1 + nota2) / 2
print(f"A média do aluno é {media:.1f}")
if media < 5.0:
    print("Situação: REPROVADO")
elif media < 7.0:
    print("Situação: RECUPERAÇÃO")
else:
    print("Situação: APROVADO")