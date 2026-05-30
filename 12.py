preco_original = float(input("Digite o preço do produto: R$"))
valor_desconto = preco_original * 0.05
preco_promocional = preco_original - valor_desconto
print(f"Com 5% de desconto, o preço promocional é R${preco_promocional:.2f}")