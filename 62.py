total_idades = 0
soma_idades = 0
maiores_21 = 0
while True:
    idade = int(input("Digite a idade da pessoa: "))
    total_idades += 1
    soma_idades += idade
    if idade >= 21:
        maiores_21 += 1
    continuar = input("Deseja continuar a digitar dados? (S/N): ").strip().upper()
    if continuar == 'N':
        break
if total_idades > 0:
    media = soma_idades / total_idades
    print("\n--- RELATÓRIO FINAL ---")
    print(f"a) Total de idades digitadas: {total_idades}")
    print(f"b) A média entre as idades digitadas é de {media:.1f} anos.")
    print(f"c) Quantidade de pessoas com 21 anos ou mais: {maiores_21}")
else:
    print("Nenhum dado válido foi registrado no sistema.")