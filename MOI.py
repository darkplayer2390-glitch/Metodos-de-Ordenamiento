
def pedir_arreglo() -> list[int]:
    """Solicita una lista de números enteros al usuario o usa datos de prueba."""
    print("\nIntroduce los números separados por espacios (o presiona Enter para usar un ejemplo):")
    entrada = input("> ").strip()
    if not entrada:
        return [64, 25, 12, 22, 11, 90, 3, 45]
    return [int(x) for x in entrada.split()]


# 1. Método de la Burbuja
def ordenamiento_burbuja(arr: list[int]) -> list[int]:
    datos = arr.copy()
    n = len(datos)
    for i in range(n - 1):
        intercambio = False
        for j in range(n - 1 - i):
            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]
                intercambio = True
        if not intercambio:
            break
    return datos


# 2. Quick Sort
def quick_sort(arr: list[int]) -> list[int]:
    if len(arr) <= 1:
        return arr.copy()
    pivote = arr[len(arr) // 2]
    menores = [x for x in arr if x < pivote]
    iguales = [x for x in arr if x == pivote]
    mayores = [x for x in arr if x > pivote]
    return quick_sort(menores) + iguales + quick_sort(mayores)


# 3. Shell Sort
def shell_sort(arr: list[int]) -> list[int]:
    datos = arr.copy()
    n = len(datos)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = datos[i]
            j = i
            while j >= gap and datos[j - gap] > temp:
                datos[j] = datos[j - gap]
                j -= gap
            datos[j] = temp
        gap //= 2
    return datos


# 4. Radix Sort (base 10 para enteros no negativos)
def radix_sort(arr: list[int]) -> list[int]:
    if not arr:
        return []
    if any(x < 0 for x in arr):
        raise ValueError("Este Radix Sort está configurado para enteros no negativos.")

    datos = arr.copy()
    max_num = max(datos)
    exp = 1  # Posición decimal: 1 (unidades), 10 (decenas), 100 (centenas)...

    while max_num // exp > 0:
        cubetas = [[] for _ in range(10)]
        for num in datos:
            digito = (num // exp) % 10
            cubetas[digito].append(num)
        datos = [num for cubeta in cubetas for num in cubeta]
        exp *= 10

    return datos


# 5. Método nuevo: Merge Sort (Ordenamiento por mezcla)
def merge_sort(arr: list[int]) -> list[int]:
    if len(arr) <= 1:
        return arr.copy()

    medio = len(arr) // 2
    izquierda = merge_sort(arr[:medio])
    derecha = merge_sort(arr[medio:])
    return _mezclar(izquierda, derecha)


def _mezclar(izq: list[int], der: list[int]) -> list[int]:
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado

def mostrar_menu() -> None:
    print("\n" + "=" * 45)
    print("     MÉTODOS DE ORDENAMIENTO INTERNO")
    print("=" * 45)
    print("1. Burbuja")
    print("2. Quick Sort")
    print("3. Shell Sort")
    print("4. Radix Sort")
    print("5. Merge Sort (Método nuevo)")
    print("6. Cambiar lista de números")
    print("0. Salir")
    print("=" * 45)


def main() -> None:
    arreglo = pedir_arreglo()

    while True:
        mostrar_menu()
        print(f"Lista actual: {arreglo}")
        opcion = input("Elige una opción: ").strip()

        match opcion:
            case "1":
                print("\n[Burbuja] Ordenado:", ordenamiento_burbuja(arreglo))
            case "2":
                print("\n[Quick Sort] Ordenado:", quick_sort(arreglo))
            case "3":
                print("\n[Shell Sort] Ordenado:", shell_sort(arreglo))
            case "4":
                try:
                    print("\n[Radix Sort] Ordenado:", radix_sort(arreglo))
                except ValueError as e:
                    print(f"\nError: {e}")
            case "5":
                print("\n[Merge Sort] Ordenado:", merge_sort(arreglo))
            case "6":
                try:
                    arreglo = pedir_arreglo()
                except ValueError:
                    print("\nEntrada inválida. Asegúrate de ingresar solo números enteros.")
            case "0":
                print("\n¡Hasta luego!")
                break
            case _:
                print("\nOpción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()