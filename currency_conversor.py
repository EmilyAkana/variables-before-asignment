"""Program that converts different currency's"""

import sys

# Get the type of currency you have
# And the one to convert -

print(
    """Escoge la moneda que estas usando: 
1. Dolares
2. Pesos Mexicanos
3. Pesos Argentinos"""
)

chosen_currency = input("-> ")
chosen_currency = int(chosen_currency)

if chosen_currency == 1:
    print("Escoge la cantidad de dolares:")
    dolares = float(input("-> "))
elif chosen_currency == 2:
    print("Escoge la cantidad de pesos mexicanos:")
    pesos_mexicanos = float(input("-> "))
elif chosen_currency == 3:
    print("Escoge la cantidad de pesos argentinos:")
    pesos_argentinos = float(input("-> "))
else:
    print("Parece que esa no es una opción...")
    sys.exit()

print(
    """Escoge la moneda a la que quieres convertir: 
1. Dolares
2. Pesos Mexicanos
3. Pesos Argentinos"""
)

conversion = input("-> ").lower().strip()
conversion = int(conversion)

if chosen_currency == 1:
    if conversion == 2:
        response = pesos_mexicanos * 18.68
    elif conversion == 3:
        response = pesos_argentinos * 1376.76

if chosen_currency == 2:
    if conversion == 1:
        response = dolares / 0.054
    elif conversion == 3:
        response = pesos_argentinos * 73.73

if chosen_currency == 3:
    if conversion == 1:
        response = dolares / 0.00073
    elif conversion == 2:
        response = pesos_mexicanos / 0.014

if conversion >= 4:
    print("Eso no es una opcion valida...")
    sys.exit()

print(f"The total is:\n{response}")
