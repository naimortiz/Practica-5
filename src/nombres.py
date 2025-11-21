import csv
from collections import namedtuple 
FrecuenciaNombre = namedtuple('Registro', 'año,nombre,frecuencia,genero')


def leer_frecuencias_nombres(ruta_csv):
    with open(ruta_csv, encoding ='utf-8') as f:
        lector = csv.reader(f)
        next(lector)
        frecuencias = []
        for año, nombre, frecuencia, genero in lector:
            año = int(año)
            frecuencia = int(frecuencia)
            tupla = FrecuenciaNombre(año, nombre, frecuencia, genero)
            frecuencias.append(tupla)

        return frecuencias
    
    
def filtrar_por_genero(registro, genero):
    lista = []
    for i in registro:
        if i.genero == genero:
            lista.append(i)

    return lista

def calcular_nombres(registro,genero=None):
    lista = set()
    for i in registro:
        if i.genero == genero or genero == None: 
            lista.add(i.nombre)
    
    return lista

def calcular_top_nombres_de_año(registro,año,num_lim=10,genero=None):
    lista = []
    for i in registro:
        if i.año == año and (i.genero == genero or genero == None):
            lista.append((i.nombre,i.frecuencia))
        

    l_ordenada = sorted(lista, key= lambda i:i[1], reverse=True)

    return l_ordenada[:num_lim]

def calcular_nombres_ambos_generos(registro):
    lista= set()
    for n in registro:
        if n.genero == None:
            lista.add(n.nombre)
    return lista

