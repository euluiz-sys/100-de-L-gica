t1 = 1
t2 = 1
print("Os 10 primeiros elementos de Fibonacci: ", end="")
for contador in range(1, 11):
    print(f"{t1} ", end="")
    proximo = t1 + t2
    t1 = t2
    t2 = proximo
print("...")