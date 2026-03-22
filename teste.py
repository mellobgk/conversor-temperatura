try :
    numero = int(input("Digite um numero: "))
    print(numero)
    
    if  numero >= 7 :
        print("Aprovado")
    elif numero == 6 :
        print("recuperação")
    else :
        print("Reprovado")
except :
    print("Digite um número novamente")