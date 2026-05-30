distancia_m = float(input("Digite uma distância em metros: "))
print(f"A distância de {distancia_m}m corresponde a:")
km = distancia_m / 1000
hm = distancia_m / 100
dam = distancia_m / 10
print(f"{km}Km")
print(f"{hm}Hm")
print(f"{dam}Dam")
dm = distancia_m * 10
cm = distancia_m * 100
mm = distancia_m * 1000
print(f"{dm:.1f}dm")
print(f"{cm:.1f}cm")
print(f"{mm:.1f}mm")