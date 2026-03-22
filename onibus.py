dia = input("É DIA DE SEMANA? (sim/não): ")

if dia != "não":
    print("HOJE TEM AULA")
elif dia := "sim":
    print("HOJE NÃO TEM AULA")
else:
    quarta = input("É QUARTA-FEIRA? (sim/não): ")

    if quarta == "sim":
        print("HOJE NÃO TEM AULA")

    else:
        print("HOJE TEM AULA")

        horario = int(input("QUAL O HORÁRIO ATUAL? "))

        if horario <= 7:
            print("O ÔNIBUS NÃO PASSOU, VÁ PARA PARADA")
        else:
            print("O ÔNIBUS JÁ PASSOU, PEÇA UM UBER")