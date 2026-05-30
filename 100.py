def Media(nota1, nota2):
    resultado = (nota1 + nota2) / 2
    return resultado
def Situacao(media):
    if media >= 7.0:
        return "APROVADO"
    elif media >= 5.0:
        return "RECUPERAÇÃO"
    else:
        return "REPROVADO"
primeira_nota = float(input("Digite a primeira nota do aluno: "))
segunda_nota = float(input("Digite a segunda nota do aluno: "))
print("\n--- BOLETIM ESCOLAR COMPLETO ---")
media_final = Media(primeira_nota, segunda_nota)
status_aluno = Situacao(media_final)
print(f"Média calculada: {media_final:.2f}")
print(f"Situação final do aluno: {status_aluno}")