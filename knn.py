import pandas as pd
import numpy as np
import random
import math


datos = np.random.randint(1, 11, size=(500, 5))
columnas = ['Batman', 'Titanic', 'La vida es bella', 'Cars', 'Openjaimer']
BaseDeDatos = pd.DataFrame(data=datos, columns=columnas)


generos = ['Animacion', 'Drama', 'Supereroes', 'Romance', 'Suspenso']
BaseDeDatos['Generos'] = [random.choice(generos) for _ in range(500)]

BaseDeDatos.to_csv('calificaciones_peliculas.csv', index=False)
print("--- Base de Datos Generada (primeras 5 filas) ---")
print(BaseDeDatos.head())
print("\n✅ La base de datos se ha guardado como 'calificaciones_peliculas.csv'")



print("\n--- Por favor, califica las siguientes películas (1-10) ---")

Batman = int(input("Que calificacion le das a la pelicula Batman: "))
Titanic = int(input("Que calificacion le das a la pelicula Titanic: "))
LaVidaEsBella = int(input("Que calificacion le das a la pelicula La Vida Es Bella: "))
Cars = int(input("Que calificacion le das a la pelicula Cars: "))
Openjaimer = int(input("Que calificacion le das a la pelicula Openjaimer: "))
Genero = None


K = int(input("\nIngrese el valor de K (número de vecinos): "))


RNuevo = [Batman, Titanic, LaVidaEsBella, Cars, Openjaimer, Genero]

BaseDeDatos.loc[len(BaseDeDatos)] = RNuevo


def cal_dic_eu(fila1, fila2):
    distancia = 0.0

    for i in range(len(fila1) - 1):
        distancia += (fila1[i] - fila2[i])**2
    return math.sqrt(distancia)

datos_entrenamiento_lista = BaseDeDatos.values.tolist()
distancias = []


for fila in datos_entrenamiento_lista:
 
    dis = cal_dic_eu(RNuevo, fila)

    distancias.append((dis, fila))


distancias.sort(key=lambda tup: tup[0])


print("\n" + "="*50)
print(f"✅ Los {K} vecinos más cercanos son:")
print("="*50)


vecinos_cercanos_datos = []
    

conteo_generos = {
    'Animacion': 0,
    'Drama': 0,
    'Supereroes': 0,
    'Romance': 0,
    'Suspenso': 0
}

for i in range(1, K + 1):

    vecino = distancias[i][1]
    vecinos_cercanos_datos.append(vecino)
    print(vecino) 

    genero_vecino = vecino[-1]


    if genero_vecino in conteo_generos:
        conteo_generos[genero_vecino] += 1
          
        
        
        
        
        
df_vecinos = pd.DataFrame(vecinos_cercanos_datos, columns=BaseDeDatos.columns)
print(df_vecinos)


recomendaciones = {
    'Animacion': 'Shrek',
    'Drama': 'Forrest Gump',
    'Supereroes': 'Avengers: Endgame',
    'Romance': 'Diario de una Pasión',
    'Suspenso': 'El Silencio de los Inocentes'
}


generos_vecinos = df_vecinos['Generos'].unique()

print("\n" + "="*50)
print(" Recomendaciones para ti:")
print("="*50)
print("Basado en tus vecinos más cercanos, te podría gustar:")

for genero in generos_vecinos:
    if genero in recomendaciones:
        print(f"- Película de '{genero}': **{recomendaciones[genero]}**")
        
genero_clasificado = max(conteo_generos, key=conteo_generos.get)

# 4. Mostramos el resultado final de la clasificación
print(f"\n🏆 **Clasificación final:** El género más probable para tus gustos es **'{genero_clasificado}'**.")

    
    

