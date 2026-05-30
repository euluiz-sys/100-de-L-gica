soma_alturas = 0
mais_90kg = 0
menos_50kg_e_160m = 0
mais_190m_e_100kg = 0
for contador in range(1, 8):
    peso = float(input(f"Digite o peso da {contador}ª pessoa em Kg: "))
    altura = float(input(f"Digite a altura da {contador}ª pessoa em metros: "))
    soma_alturas += altura
    if peso > 90:
        mais_90kg += 1
    if peso < 50 and altura < 1.60:
        menos_50kg_e_160m += 1
    if altura > 1.90 and peso > 100:
        mais_190m_e_100kg += 1
media_altura = soma_alturas / 7
print(f"a) A média de altura do grupo é de {media_altura:.2f}m")
print(f"b) Quantidade de pessoas que pesam mais de 90Kg: {mais_90kg}")
print(f"c) Pessoas que pesam menos de 50Kg e medem menos de 1.60m: {menos_50kg_e_160m}")
print(f"d) Pessoas que medem mais de 1.90m e pesam mais de 100Kg: {mais_190m_e_100kg}")