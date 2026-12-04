import math
import statistics

mediciones = []


def agregar_medicion():
    L = float(input("Longitud L (m): "))
    T = float(input("Periodo T (s): "))
    if L > 0 and T > 0:
        mediciones.append((L, T))
        print("Medicion agregada.")
    else:
        print("Error: los valores deben ser positivos.")


def mostrar_tabla():
    if not mediciones:
        print("No hay datos.")
        return
    for i, (L, T) in enumerate(mediciones, start=1):
        g = (4 * math.pi**2 * L) / (T**2)
        print(f"{i}. L = {L:.4f} m | T = {T:.4f} s | g = {g:.4f} m/s^2")


def calcular_promedio():
    if len(mediciones) < 2:
        print("Se necesitan al menos 2 mediciones.")
        return
    valores_g = [(4 * math.pi**2 * L) / (T**2) for L, T in mediciones]
    media = statistics.mean(valores_g)
    print(f"g promedio: {media:.4f} m/s^2")


while True:
    print("\n--- LABORATORIO DEL PENDULO (v1) ---")
    print("1. Agregar medicion")
    print("2. Mostrar tabla")
    print("3. Calcular g promedio")
    print("4. Salir")
    op = input("Opcion: ")

    if op == "1":
        agregar_medicion()
    elif op == "2":
        mostrar_tabla()
    elif op == "3":
        calcular_promedio()
    elif op == "4":
        break
    else:
        print("Opcion invalida.")