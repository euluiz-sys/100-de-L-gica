distancia = float(input("Qual a distância da viagem em Km? "))
if distancia <= 200:
    preco_passagem = distancia * 0.50
else:
    preco_passagem = distancia * 0.45
print(f"O preço da sua passagem será de R${preco_passagem:.2f}")