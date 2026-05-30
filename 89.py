def Gerador(mensagem, quantidade, tipo_borda):
    if tipo_borda == 1:
        borda = "+-------=======------+"
    elif tipo_borda == 2:
        borda = "~~~~~~~~:::::::~~~~~~~"
    elif tipo_borda == 3:
        borda = "<<<<<<<<------->>>>>>>"
    else:
        borda = "+-------=======------+"
    print(borda)
    for contador in range(quantidade):
        print(mensagem)
    print(borda)
Gerador("Portugol Studio", 3, 2)