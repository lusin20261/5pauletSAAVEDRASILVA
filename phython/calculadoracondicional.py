print("=================")
print("  MI CALCULADORA")
print("=================")

while True:
    print("")
    print("¿que operacion deseas realizar?")
    print("1. sumar")
    print("2.restar")
    print("3. salir")
    print("------------------------------")

    opcion=input("elige una opcion:")

    if opcion=="1":
        num1 = input("imgresa el primer numero:")
        num1=(num1)
        num2=input("ingresa el segundo numero")
        num2=(num2)
        print("el resultado de la suma es:",num1-num2)

    elif opcion =="2":
        num1= input("ingresa el primer numero")
        num1=(num1)
        num2=input("ingresa el segundo numero")
        num2=("el resultado de la resta es:",num1-num2)

    elif opcion == "3":
        print("opcion incorrecta.intanta nueva mente")
        
