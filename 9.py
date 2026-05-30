carteira = float(input("Quanto dinheiro você tem na carteira? R$"))
cotacao_dolar = 3.45
dolares = carteira / cotacao_dolar
print(f"Com R${carteira:.2f} você pode comprar US${dolares:.2f}")