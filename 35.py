tipo_carro = input("Qual o tipo de carro alugado (P para Popular / L para Luxo)? ").strip().upper()
dias = int(input("Quantos dias de aluguel? "))
km = float(input("Quantos Km foram percorridos? "))
if tipo_carro == 'P':
    custo_dias = dias * 90
    if km <= 100:
        custo_km = km * 0.20
    else:
        custo_km = km * 0.10
elif tipo_carro == 'L':
    custo_dias = dias * 150
    if km <= 200:
        custo_km = km * 0.30
    else:
        custo_km = km * 0.25
else:
    custo_dias = 0
    custo_km = 0
    print("Opção de carro inválida.")
preco_total = custo_dias + custo_km
if tipo_carro == 'P' or tipo_carro == 'L':
    print(f"O preço total a pagar é de R${preco_total:.2f}")