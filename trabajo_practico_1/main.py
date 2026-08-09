from impresiones import declarar_comida_preferida
# import impresiones
import time

def iniciar_ejercicio(numero):
    print("")
    print("="*15)
    print(f"Ejercicio N°{numero}:")
    print("")


# Ejercicio N°1:
def realizar_calculo():
    
    while True: 
        operacion = int(input("Seleccionar una operación matemática:\n" 
        "1. Suma\n"
        "2. Resta\n"
        "3. Multiplicación\n"
        "4. División\n"))
        if operacion in [1, 2, 3, 4]:
            num1 = float(input("Ingrese el primer número: "))
            num2 = float(input("Ingrese el segundo número: "))

            match operacion:
                case 1:
                    print(f"El resultado de la suma es: {num1 + num2}")
                    break
                case 2:
                    print(f"El resultado de la resta es: {num1 - num2}")
                    break
                case 3:
                    print(f"El resultado de la multiplicación es: {num1 * num2}")
                    break
                case 4:
                    print(f"El resultado de la división es: {num1 / num2}")
                    break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese 1, 2, 3 o 4.")

iniciar_ejercicio(1)
realizar_calculo()


#Ejercicio N°2:
def numero_en_orden_ascendente(numero):
    numberList = str(numero)
    for i in range(len(numberList) - 1):
        if numberList[i] > numberList[i+1]:
            return False
    return True 

iniciar_ejercicio(2)
print(numero_en_orden_ascendente(52759))
print(numero_en_orden_ascendente(14679))
print(numero_en_orden_ascendente(-679))


# Ejercicio N°3:
def numeros_impares_juntos(entrada):
    lista_nueva = []
    for numero in entrada:
        if (numero %2 == 1):
            lista_nueva.append(str(numero))
    return ",".join(lista_nueva)

iniciar_ejercicio(3)
print(numeros_impares_juntos([1, 3, 5, 7, 2, 2, 4, 56, 8, 9, 3333]))
print(numeros_impares_juntos([2, 4, 6, 8, 88, 44, 32, 12]))


#Ejercicio N°4:
def lista_elementos_en_comun(lista1, lista2):
    lista_duplicados = []
    for numero_lista1 in lista1:
        for numero_lista2 in lista2:
            if (numero_lista1 == numero_lista2) and numero_lista1 not in lista_duplicados:
                lista_duplicados.append(numero_lista1)
    print(lista_duplicados)

iniciar_ejercicio(4)
lista_elementos_en_comun([2, 4, 6, 8, 10, 12, 6, 8, "tralala"], [3, 4, 5, 6, 6, 7, 8, 8, "tralala"])
lista_elementos_en_comun([2, 4, 6, True, 8, 10, "piripipi", " ",  12, 6, 8, "tralala"], [3, 4, 5, 6, 6, 7, 8, 8, True, "tralala"])


# Ejercicio N°5:
def clave_valida(clave):
    if not (6 <= len(clave) <= 20):
        return False
    
    if (" ") in clave:
        return False
        
    tiene_numero = False
    for caracter in clave:
        if caracter in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]:
            tiene_numero = True
            break
        
    return tiene_numero

iniciar_ejercicio(5)
print(clave_valida("ariel1234"))
print(clave_valida("ariel1 234"))
print(clave_valida("ar34"))
print(clave_valida("arjfhwefjh"))
print(clave_valida("arjfhwefjhñkfh23o4723ohdqlkwkdfh"))
print(clave_valida("ar3345dqlkwkdfh"))


# Ejercicio N°6:
def persona_mayor_de_edad(edad):
    return edad >= 18

iniciar_ejercicio(6)
print(persona_mayor_de_edad(24))
print(persona_mayor_de_edad(16))


# Ejercicio N°7:
def declarar_comida_favorita(nombre_persona, nombre_comida):
    print(f"La comida favorita de {nombre_persona} se llama: {nombre_comida}.")

iniciar_ejercicio(7)
declarar_comida_favorita("Matías", "Asado")
declarar_comida_favorita("Gabriel", "Milanesa napolitana")


# Ejercicio N°8:
iniciar_ejercicio(8)
declarar_comida_preferida("Matias", "Asado")
declarar_comida_preferida("Gabriel", "Milanesa napolitana")


# Ejercicio N°9:
def cuenta_regresiva(entero_positivo):
    if entero_positivo == 0:
        print(0)
    else:
        print(entero_positivo)
        time.sleep(1)
        cuenta_regresiva(entero_positivo-1)
    return

iniciar_ejercicio(9)
cuenta_regresiva(10)


# Ejercicio N°10:
iniciar_ejercicio(10)
True