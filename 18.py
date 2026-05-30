ano_nascimento = int(input("Digite o ano do seu nascimento: "))
idade = 2026 - ano_nascimento
if idade >= 16:
    print(f"Você tem {idade} anos. Você JÁ PODE votar!")
else:
    print(f"Você tem {idade} anos. Você AINDA NÃO PODE votar!")