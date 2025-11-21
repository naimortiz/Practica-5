from nombres import *


datos = leer_frecuencias_nombres('data/frecuencias_nombres.csv')

def leer_frecuencias_nombres_test(datos):
    
    print(f'Mostrando {len(datos)} datos.')
    print('Mostrando los 3 primeros datos: ')
    print(datos[:3])
    print('Mostrando los 3 últimos datos',datos[-3:])
    
def test_filtrar_por_genero(datos,genero):
    print("\nTEST de 'filtrar_por_genero'")
    lista_filtrada = filtrar_por_genero(datos,genero)
    print(f"- Número de registros para {genero}: {len(lista_filtrada)}")

def test_calcular_top_nombres_de_año(datos):
    año = 2008
    limite = 10
    generos = [None, "Hombre", "Mujer"]
    print(f'\nTEST de "calcular_top_nombres_de_año" para {año}')

    for g in generos:
        lista= calcular_top_nombres_de_año(datos,año,limite,g)
        print('-',g,':' , lista)
    return generos

def test_calcular_nombres_ambos_generos(registro):
    print('Test de "calcular_nombres_ambos_generos')
    nombres = calcular_nombres_ambos_generos(datos)
    print(nombres)

    



if __name__ == '__main__':

    leer_frecuencias_nombres_test(datos)
    test_filtrar_por_genero(datos,'Hombre')
    test_filtrar_por_genero(datos,'Mujer')
    test_calcular_top_nombres_de_año(datos)
    test_calcular_nombres_ambos_generos(registro)




