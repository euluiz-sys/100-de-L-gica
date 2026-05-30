ano_nascimento = int(input("Digite o ano do seu nascimento: "))
ano_atual = 2026
idade = ano_atual - ano_nascimento
print(f"Quem nasceu em {ano_nascimento} tem {idade} anos em {ano_atual}.")
if idade < 18:
    tempo_falta = 18 - idade
    ano_alistamento = ano_atual + tempo_falta
    print(f"Ainda faltam {tempo_falta} anos para o alistamento.")
    print(f"Seu alistamento será em {ano_alistamento}.")
elif idade == 18:
    print("Você tem que se alistar IMEDIATAMENTE este ano!")
else:
    tempo_passou = idade - 18
    ano_alistamento = ano_atual - tempo_passou
    print(f"Você já deveria ter se alistado há {tempo_passou} anos.")
    print(f"Seu alistamento foi em {ano_alistamento}.")