def Media(nota1, nota2):
    resultado = (nota1 + nota2) / 2
    return resultado
primeira_nota = float(input("Digite a primeira nota do aluno: "))
segunda_nota = float(input("Digite a segunda nota do aluno: "))
print("\n--- CALCULANDO O BOLETIM ---")
media_final = Media(primeira_nota, segunda_nota)
print(f"A média final do aluno é: {media_final:.2f}")