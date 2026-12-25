# Este programa se ejecuta, pero su resultado no siempre es correcto (sesión 10).
# Pruébalo con 8, con 0 y con -3.
num = int(input("Ingrese un número: "))

if num != 0:
    print("El número es positivo.")
elif num < 0:
    print("El número es negativo.")
elif num == 0:
    print("El número es cero.")
