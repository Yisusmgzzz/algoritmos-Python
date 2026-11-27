#/*
# * Escribe un programa que muestre por consola (con un print) los
# * números de 1 a 100 (ambos incluidos y con un salto de línea entre
# * cada impresión), sustituyendo los siguientes:
# * - Múltiplos de 3 por la palabra "fizz".
# * - Múltiplos de 5 por la palabra "buzz".
# * - Múltiplos de 3 y de 5 a la vez por la palabra "fizzbuzz".
# */



for i in range(1, 101):
    if i%3 and i%5:
        print("fizzbuzz")
    elif i%3:
        print("fizz")
    elif i%5:
        print("buzz")
    else:
        print("error")

#saludos = {
#    "Manana":"good morning",
#    "Tarde":"good afternoon",
#    "Noche":"good night"
#}

#week = {
#    "Weekdays":"Lunes" "Martes" "Miercoles" "Jueves" "Viernes",
#    "Weekends":"Sabado" "Domingo"
#}

#response = None
#
#for i in saludos:
#    response = input("Ingresa un saludo de preferencia: ")
#    match response:
#        case "dia":
#            print(saludos["Manana"].upper())
#        case "tarde":
#            print(saludos["Tarde"].upper())
#        case "noche":
#            print(saludos["Noche"].upper())
