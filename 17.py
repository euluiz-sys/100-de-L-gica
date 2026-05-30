velocidade = float(input("Qual é a velocidade do carro em Km/h? "))
if velocidade > 80:
    km_excedente = velocidade - 80
    valor_multa = km_excedente * 5
    print("ATENÇÃO: Você foi multado por excesso de velocidade!")
    print(f"O valor da sua multa é de R${valor_multa:.2f}")
print("Tenha uma excelente viagem e dirija com segurança!")