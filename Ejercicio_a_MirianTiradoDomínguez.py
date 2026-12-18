import math


def area_triangulo(base, altura):
  return (base * altura) / 2


def area_circulo(radio):
  return math.pi * (radio**2)


# Cálculo del triángulo
base = float(input("Introduce la base del triángulo: "))
altura = float(input("Introduce la altura del triángulo: "))
print(f"El área del triángulo es: {area_triangulo(base, altura):.2f}\n")

# Cálculo del círculo
radio = float(input("Introduce el radio del círculo: "))
print(f"El área del círculo es: {area_circulo(radio):.2f}")
