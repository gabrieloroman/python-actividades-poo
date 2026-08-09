import cancion
import circulo


def iniciar_ejercicio(numero):
    print("")
    print("="*15)
    print(f"Ejercicio N°{numero}:")
    print("")


# Ejercicio N°2
kilometro_11 = cancion.Cancion("Kilómetro 11", 259, "Folclore")
la_nave_del_olvido = cancion.Cancion("La Nave del Olvido", 510, "Rock")
eterno_amor = cancion.Cancion("Eterno Amor", 342, "Folclore")


# Ejercico N°3
iniciar_ejercicio(3)
print(f'El género de la canción {kilometro_11.obtenerNombre()} es: {kilometro_11.obtenerGenero()}.')
print(f'El género de la canción {la_nave_del_olvido.obtenerNombre()} es: {la_nave_del_olvido.obtenerGenero()}.')
print(f'El género de la canción {eterno_amor.obtenerNombre()} es: {eterno_amor.obtenerGenero()}.')


# Ejercicio N°4
iniciar_ejercicio(4)
print(f'El género original de la canción {kilometro_11.obtenerNombre()} es: {kilometro_11.obtenerGenero()}.')
kilometro_11.establecerGenero("Rock")
print(f'El nuevo género de la canción {kilometro_11.obtenerNombre()} es: {kilometro_11.obtenerGenero()}')


# Ejercicio N°6
circulo_chico = circulo.Circulo(5)
circulo_mediano = circulo.Circulo(8)
circulo_grande = circulo.Circulo(12)

# Ejercicio N°7
iniciar_ejercicio(7)
print(f'El diámetro de circulo_chico es: {circulo_chico.obtenerDiametro()}.')
print(f'El diámetro de circulo_mediano es: {circulo_mediano.obtenerDiametro()}.')
print(f'El diámetro de circulo_grande es: {circulo_grande.obtenerDiametro()}.')

# Ejercicio N°8
iniciar_ejercicio(8)
print(f'El valor de PI en circulo_chico es: {circulo.Circulo.pi}.')
print(f'El valor de PI en circulo_mediano es: {circulo.Circulo.pi}.')
print(f'El valor de PI en circulo_grande es: {circulo.Circulo.pi}.')

# Ejercicio N°9
circulo_nuevo_uno = circulo.Circulo(6)
circulo_nuevo_dos = circulo.Circulo(6)

iniciar_ejercicio(9)
print(f'La comparación entre la instancias arroja: {circulo_nuevo_uno == circulo_nuevo_dos}.')

# Ejercicio N°10
iniciar_ejercicio(10)
print(f'La comparación de los perímetros de ambas instancias arroja: {circulo_nuevo_uno.obtenerPerimetro() == circulo_nuevo_dos.obtenerPerimetro()}.')