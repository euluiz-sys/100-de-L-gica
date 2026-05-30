dias_alugados = int(input("Quantos dias o carro foi alugado? "))
km_percorridos = float(input("Quantos Km foram percorridos? "))
custo_dias = dias_alugados * 90
custo_km = km_percorridos * 0.20
preco_total = custo_dias + custo_km
print(f"O total a pagar é de R${preco_total:.2f}")