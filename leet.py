LEET = {
    "A": "4",  "B": "8",   "C": "[",  "D": "|)", "E": "3",
        "F": "|=", "G": "&",   "H": "#",  "I": "1",  "J": ",_|",
        "K": ">|", "L": "1",   "M": "/\\/\\", "N": "^/", "O": "0",
        "P": "|*", "Q": "(_,)", "R": "|2", "S": "5",  "T": "7",
        "U": "(_)", "V": "\\/", "W": "\\/\\/", "X": "><", "Y": "j",
        "Z": "2",
}

def leet_speak(texto:str) -> str:
    resultado = []
    for caracter in texto.upper():
        resultado.append(LEET.get(caracter, caracter))
    return "".join(texto)

if __name__ == "__main__":
    palabra = input("Ingresa palabra: ")
    print(leet_speak(palabra))
