import itertools

def fuerza_bruta(dist):

    n = len(dist)

    mejor_costo = float('inf')
    mejor_ruta = []

    for permutacion in itertools.permutations(range(1, n)):

        ruta = [0] + list(permutacion) + [0]

        costo = 0

        for i in range(len(ruta) - 1):
            costo += dist[ruta[i]][ruta[i + 1]]

        if costo < mejor_costo:

            mejor_costo = costo
            mejor_ruta = ruta

    return mejor_ruta, mejor_costo

print("TSP - FUERZA BRUTA")

n = int(input("Ingrese numero de ciudades: "))

if n < 2:
    print("Cantidad de ciudades no valida")

else:

    dist = []
    print("Ingrese la matriz de distancias:")

    for i in range(n):
        fila = list(map(int, input().split()))
        while len(fila) != n or any(x < 0 for x in fila):
            print("Fila incorrecta. Ingrese nuevamente:")
            fila = list(map(int, input().split()))

        dist.append(fila)

    ruta, costo = fuerza_bruta(dist)

    print("\nRUTA OPTIMA:")
    print(" -> ".join(map(str, ruta)))

    print("COSTO MINIMO:", costo)