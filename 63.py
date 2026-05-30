soma_total = 0
menor_valor = 0
total_numeros = 0
valores_pares = 0
while True:
    numero = int(input("Digite um número inteiro: "))
    soma_total += numero
    total_numeros += 1
    if total_numeros == 1:
        menor_valor = numero
    else:
        if numero < menor_valor:
            menor_valor = numero
    if numero % 2 == 0:
        valores_pares += 1
    continuar = input("Deseja continuar digitando valores? (S/N): ").strip().upper()
    if continuar == 'N':
        break
if total_numeros > 0:
    media = soma_total / total_numeros
    print("\n--- RELATÓRIO FINAL ---")
    print(f"a) O somatório entre todos os valores é: {soma_total}")
    print(f"b) O menor valor digitado foi: {menor_valor}")
    print(f"c) A média entre todos os valores é: {media:.2f}")
    print(f"d) Quantidade de valores pares: {valores_pares}")
else:
    print("Nenhum dado válido foi registrado no sistema.")