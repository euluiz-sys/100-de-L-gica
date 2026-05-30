contador = 30
while contador >= 1:
    if contador % 4 == 0:
        print(f"[{contador}] ", end="")
    else:
        print(f"{contador} ", end="")
    contador -= 1