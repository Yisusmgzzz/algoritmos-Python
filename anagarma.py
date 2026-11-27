#/*
# * Escribe una función que reciba dos palabras (String) y retorne
# * verdadero o falso (Bool) según sean o no anagramas.
# * - Un Anagrama consiste en formar una palabra reordenando TODAS
# *   las letras de otra palabra inicial.
# * - NO hace falta comprobar que ambas palabras existan.
# * - Dos palabras exactamente iguales no son anagrama.

#def isAnagrama(word:str, word2:str):
#    if sorted(word) == sorted(word2):
#        return True
#
#def main():
#    cantidad = int(input("ingresa cuantas palabras deseas anadir: "))
#
#    for _ in range(cantidad):
#        w1 = input("Ingresa la primera palabra: ")
#        w2 = input("Ingresa la segunda palabra: ")
#        print("==="*40)
#
#        isAnagrama(w1, w2)
#
#resultado = main()
#print(resultado)


#Centinela
#while number != counter:
#    number = int(input("ingresa un numero: "))
#
#    if number == counter:
#        break


def contador(inicio, contador):
    while inicio<contador:
        inicio = inicio+1
        print(f"CONTEO: {inicio}")
    return f"NUMERO FINAL FUE: {contador}, y termino satisfactoriamente en {inicio}"

#organizamos

counter = contador(0, 100000)
print(counter)



#for i in range(1, counter):
#    print("repitiendo")
#    print(counter-i)
