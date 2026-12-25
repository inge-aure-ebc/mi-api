# Divide la cuenta de un restaurante entre varias personas
def calcularPropina(consumo, porcentaje):
    return consumo * porcentaje / 100

# Esta función llama a otra para reutilizar su resultado
def calcularTotal(consumo, porcentaje):
    propina = calcularPropina(consumo, porcentaje)
    return consumo + propina

def dividirCuenta(total, personas):
    return total / personas

consumo = float(input("Consumo: "))

propina = calcularPropina(consumo, 15)
print("Propina:", propina)

total = calcularTotal(consumo, 15)
print("Total:", total)

print("Cada persona paga:", dividirCuenta(total, 4))
