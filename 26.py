primeiro_valor = int(input("Digite o primeiro número inteiro: "))
segundo_valor = int(input("Digite o segundo número inteiro: "))
if primeiro_valor > segundo_valor:
    print("O primeiro valor é o maior")
elif segundo_valor > primeiro_valor:
    print("O segundo valor é o maior")
else:
    print("Não existe valor maior, os dois são iguais")