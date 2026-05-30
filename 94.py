def Fibonacci(quantidade):
    t1 = 1
    t2 = 1
    for contador in range(quantidade):
        print(f"{t1} >> ", end="")
        proximo = t1 + t2
        t1 = t2
        t2 = proximo
    print("FIM")
termos_solicitados = int(input("Quantos termos da sequência de Fibonacci você quer exibir? "))
print("\n--- GERANDO A SEQUÊNCIA ---")
Fibonacci(termos_solicitados)