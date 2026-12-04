#codigo desarrollado por andres felipe ortiz brand con el apoyo de gemini de google 
import csv
import math
import statistics

# Lista global en donde se almacenaran las mediciones de las tulpas (L, T)
mediciones = []
ARCHIVO_CSV = "datos_pendulo.csv"


def solicitar_positivo(mensaje):
    """Pide un numero real positivo por consola. validando la entrada"""
    while True:
        try:
            valor = float(input(mensaje))
            if valor <= 0:
                print("Error: El valor que usted digito deberia ser mayor positivo  a 0")
            else:
                return valor
        except ValueError:
            print("Error: Entrada no válida. Por favor ingrese un número.")


def calcular_g_individual(L, T):
    """Calcula la aceleración de la gravedad g = (4 * pi^2 * L) / T^2."""
    return (4 * (math.pi**2) * L) / (T**2)


def obtener_lista_g():
    """Devuelve una lista con los valores de g calculados para cada medición."""
    return [calcular_g_individual(L, T) for L, T in mediciones]


def agregar_medicion():
    """Opción 1: Pide L y T, valida y agrega la tupla (L, T) a mediciones."""
    print("\n--- Agregar nueva medición ---")
    L = solicitar_positivo("Longitud L (m): ")
    T = solicitar_positivo("Periodo T (s): ")
    mediciones.append((L, T))
    print("Medición agregada correctamente.")


def mostrar_tabla():
    """Opción 2: Muestra todas las mediciones y su g calculado en forma de  tabla."""
    print("\n--- Tabla de datos ---")
    if not mediciones:
        print("No hay mediciones registradas.")
        return

    print(f"{'N°':<5} | {'Longitud L (m)':<16} | {'Periodo T (s)':<15} | {'g (m/s^2)':<12}")
    print("-" * 56)
    for i, (L, T) in enumerate(mediciones, start=1):
        g = calcular_g_individual(L, T)
        print(f"{i:<5} | {L:<16.4f} | {T:<15.4f} | {g:<12.4f}")


def calcular_g_promedio():
    """Opción 3: Calcula media, desviación estándar muestral e incertidumbre."""
    print("\n--- Cálculo de g promedio e incertidumbre ---")
    n = len(mediciones)
    if n < 2:
        print("Error: Se requieren por lo menos  2 mediciones para este cálculo.")
        return

    valores_g = obtener_lista_g()
    media = statistics.mean(valores_g)
    desviacion = statistics.stdev(valores_g)  # Desviación estándar muestral (n - 1)
    incertidumbre = desviacion / math.sqrt(n)

    print(f"Número de mediciones: {n}")
    print(f"g promedio: {media:.4f} m/s^2")
    print(f"Desviación estándar: {desviacion:.4f} m/s^2")
    print(f"Incertidumbre estándar: {incertidumbre:.4f} m/s^2")
    print(f"Resultado: g = {media:.4f} +/- {incertidumbre:.4f} m/s^2")


def ajuste_lineal():
    """Opción 4: Regresión lineal por mínimos cuadrados de T^2 vs L."""
    print("\n--- Ajuste lineal T^2 vs L ---")
    n = len(mediciones)
    if n < 2:
        print("Error: Se requieren al menos 2 mediciones para realizar el ajuste.")
        return

    # Variable independiente x = L, variable dependiente y = T^2
    x = [L for L, _ in mediciones]
    y = [T**2 for _, T in mediciones]

    media_x = statistics.mean(x)
    media_y = statistics.mean(y)

    # Cálculo de la pendiente m y el intercepto b por mínimos cuadrados
    numerador = sum((xi - media_x) * (yi - media_y) for xi, yi in zip(x, y))
    denominador = sum((xi - media_x) ** 2 for xi in x)

    if math.isclose(denominador, 0.0, abs_tol=1e-12):
        print("Error: Todas las longitudes L son iguales; no hay una forma de calcular la pendiente.")
        return

    m = numerador / denominador
    b = media_y - m * media_x

    print(f"Ecuación ajustada: T^2 = {m:.4f} * L + {b:.4f}")

    if math.isclose(m, 0.0, abs_tol=1e-9):
        print("Aviso: La pendiente se aproxima a  cero; no se puede estimar g.")
    else:
        g_ajuste = (4 * (math.pi**2)) / m
        print(f"Gravedad estimada (g_ajuste): {g_ajuste:.4f} m/s^2")


def detectar_outliers():
    """Opción 5: Detecta mediciones atípicas usando puntuación estándar |z| > 2."""
    print("\n--- Detección de posibles outliers ---")
    n = len(mediciones)
    if n < 3:
        print("Error: Se requieren al menos 3 mediciones para detectar outliers.")
        return

    valores_g = obtener_lista_g()
    media = statistics.mean(valores_g)
    desviacion = statistics.stdev(valores_g)

    if math.isclose(desviacion, 0.0, abs_tol=1e-12):
        print("La desviación estándar es cero; no existen outliers.")
        return

    outliers_encontrados = False
    for i, ((L, T), g) in enumerate(zip(mediciones, valores_g), start=1):
        z = (g - media) / desviacion
        if abs(z) > 2:
            if not outliers_encontrados:
                print("Posibles outliers detectados (|z| > 2):")
                outliers_encontrados = True
            print(f"  Medición #{i}: L = {L:.4f} m, T = {T:.4f} s, g = {g:.4f} m/s^2, z = {z:.4f}")

    if not outliers_encontrados:
        print("No se detectaron outliers (ninguna medición tiene |z| > 2).")


def guardar_csv():
    """Opción 6: Guarda las mediciones actuales en datos_pendulo.csv."""
    print("\n--- Guardar datos en CSV ---")
    if not mediciones:
        print("No hay mediciones para guardar.")
        return

    try:
        with open(ARCHIVO_CSV, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["L_m", "T_s"])
            for L, T in mediciones:
                escritor.writerow([L, T])
        print(f"Se guardaron {len(mediciones)} mediciones en '{ARCHIVO_CSV}'.")
    except IOError as e:
        print(f"Error al escribir el archivo: {e}")


def cargar_csv():
    """Opción 7: Carga y valida mediciones desde datos_pendulo.csv."""
    global mediciones
    print("\n--- Cargar datos desde CSV ---")
    nuevas_mediciones = []

    try:
        with open(ARCHIVO_CSV, mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            encabezado = next(lector, None)

            if encabezado is None:
                print("Error: El archivo CSV está vacío.")
                return

            for num_fila, fila in enumerate(lector, start=2):
                if len(fila) != 2:
                    raise ValueError(f"Formato incorrecto en la fila {num_fila}.")
                L = float(fila[0])
                T = float(fila[1])
                if L <= 0 or T <= 0:
                    raise ValueError(f"Valores no positivos en la fila {num_fila}.")
                nuevas_mediciones.append((L, T))

        mediciones = nuevas_mediciones
        print(f"Se cargaron {len(mediciones)} mediciones correctamente desde '{ARCHIVO_CSV}'.")

    except FileNotFoundError:
        print(f"Error: El archivo '{ARCHIVO_CSV}' no existe.")
    except ValueError as e:
        print(f"Error de validación en los datos del CSV: {e}")
    except IOError as e:
        print(f"Error al leer el archivo: {e}")


def mostrar_menu():
    """Imprime las opciones del menú principal."""
    print("\n===== LABORATORIO VIRTUAL DEL PENDULO =====")
    print("1. Agregar medicion")
    print("2. Mostrar tabla de datos")
    print("3. Calcular g promedio e incertidumbre")
    print("4. Ajuste lineal T^2 vs L")
    print("5. Detectar posibles outliers")
    print("6. Guardar datos en CSV")
    print("7. Cargar datos desde CSV")
    print("8. Salir")


def main():
    """Ciclo principal de ejecución del programa."""
    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            agregar_medicion()
        elif opcion == "2":
            mostrar_tabla()
        elif opcion == "3":
            calcular_g_promedio()
        elif opcion == "4":
            ajuste_lineal()
        elif opcion == "5":
            detectar_outliers()
        elif opcion == "6":
            guardar_csv()
        elif opcion == "7":
            cargar_csv()
        elif opcion == "8":
            print("Saliendo del laboratorio virtual. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor ingresa un número del 1 al 8.")


if __name__ == "__main__":
    main()