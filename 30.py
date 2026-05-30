reta1 = float(input("Digite o comprimento do primeiro segmento: "))
reta2 = float(input("Digite o comprimento do segundo segmento: "))
reta3 = float(input("Digite o comprimento do terceiro segmento: "))
if reta1 < reta2 + reta3 and reta2 < reta1 + reta3 and reta3 < reta1 + reta2:
    print("Os segmentos informados PODEM formar um triângulo!")
    if reta1 == reta2 and reta2 == reta3:
        print("Tipo de triângulo: EQUILÁTERO")
    elif reta1 != reta2 and reta1 != reta3 and reta2 != reta3:
        print("Tipo de triângulo: ESCALENO")
    else:
        print("Tipo de triângulo: ISÓSCELES")
else:
    print("Os segmentos informados NÃO PODEM formar um triângulo.")