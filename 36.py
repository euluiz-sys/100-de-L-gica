horas = float(input("Quantas horas de atividade física você fez no mês? "))
if horas <= 10:
    pontos = horas * 2
elif horas <= 20:
    pontos = horas * 5
else:
    pontos = horas * 10
faturamento = pontos * 0.05
print(f"Você acumulou {pontos:.1f} pontos no mês.")
print(f"O total em dinheiro que você conseguiu ganhar foi: R${faturamento:.2f}")