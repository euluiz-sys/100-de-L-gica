contador = 0
while True:
    print(f"{contador} ", end="")
    contador += 3
    if contador > 30:
        break
print("Acabou!")