c = float(input("DIGITE SUA TEMPERATURA EM CELSIUS: "))
f = (c * 9/5) + 32

if f >= 100 : 
    print("ESTÁ MUITO QUENTE")
elif f <= 50 :
    print("ESTÁ FRIO")
else : 
    print("TEMPERATURA NORMAL")
    
print("EM Fahrenheit: ", f)