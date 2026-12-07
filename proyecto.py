import random
print("=== JUEGO DEL AHORCADO ===") 
# Lista de palabras
lista_palabras = [
"PYTHON",
"PROGRAMACION",
"ALGORITMO",
"DEPURAR",
"DIAGRAMA",
"COMPUTADORA",
"PROBLEMA",
"SOFTWARE",
"INTERFAZ",
"DATOS",
"INTELIGENCIA",
"SISTEMA"
]

ahorcado = [
"",
"O",
"  O\n|",
"O\n/|",
"O\n/|\\",
"O\n/|\\\n/",
"O\n/|\\\n/ \\",
"[O]\n/|\\\n/ \\"
]
#Iniciar partida
while True:
    print("\n1. Iniciar partida")
    print("2. Salir")
    opcion = input("Seleccione una opción: ").strip()
#Interaz del juego
    if opcion == "1":
        # Generar palabra aleatoria(siempre en mayuscula)
        palabra = random.choice(lista_palabras).upper()
        # Establecer número de intentos
        intentos = 7
        letras_correctas = []
        print("\nIntentos disponibles:", intentos)

# Ingresar letra
        while intentos > 0:
    #Dibuja los guiones y las letras acertadas 
           palabra_oculta = "" 
           for letra in palabra:
              if letra in letras_correctas:
                palabra_oculta += letra + " "
              else:
                palabra_oculta += "_ "
                
           print("\nPalabra a descubrir:", palabra_oculta)
           print("Intentos disponibles:", intentos)

    
           letra_ingresada = input("Ingrese una letra: ").upper()
           print("Letra:",letra_ingresada)


#¿LA LETRA PERTENECE A LA PALABRA?
# condicional si,revisa si es correcta guarda y mostrar letra en posición
           if letra_ingresada in palabra:
              print("correcta")
              if letra_ingresada not in letras_correctas:
                 letras_correctas.append(letra_ingresada)
              
           else:
    
              print("incorrecta")
        # CONDICIONAL NO: se disminuye el numero de intentos  
              intentos-= 1  
              print("Intentos restantes:", intentos)
          # se actualiza el dibujo del ahorcado
              print(ahorcado[7 - intentos])

  
   
