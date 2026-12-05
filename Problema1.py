
# PROBLEMA 1: CLASIFICACION DEL COMPROMISO DE CLIENTES

# Matriz con los datos de las sesiones de los clientes
# [ID del cliente, Duracion en segundos, Numero de clics]

sesiones = [
    [101, 200, 10],
    [102, 45, 2],
    [103, 120, 5],
    [104, 190, 6],
    [105, 80, 9]
]


# Funcion para clasificar el compromiso de cada cliente
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Mostrar el informe de resultados
print("======================================")
print(" CLASIFICACION DEL COMPROMISO")
print("======================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Clasificacion:", clasificacion)
    print("--------------------------------------")
