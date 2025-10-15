import numpy as np
import pandas as pd
from ucimlrepo import fetch_ucirepo

iris_repo = fetch_ucirepo(id=53)
iris_df = iris_repo.data.features
iris_setosa, iris_versicolor, iris_virginica = np.split(iris_df, 3)

forest_repo = fetch_ucirepo(id=162)

features = forest_repo.data.features


target = forest_repo.data.targets


forest_df = pd.concat([features, target], axis=1)
print(forest_df.columns)
forest_df = forest_df[['temp', 'RH', 'wind', 'rain', 'area']]


def calcular_abajo_SST(Matriz, y):
    sumay = Matriz[y].sum()
    primedioY = sumay / len(Matriz)
    SST = ((Matriz[y] - primedioY)**2).sum()
    return SST

def calcular_arriba_LOOCV(Matriz, x, y):
    lista_de_errores_cuadrados = []
    
    for i in range(len(Matriz)):
        Matriz_entrenamiento = Matriz.drop(Matriz.index[i])
        fila_prueba = Matriz.iloc[i]
        
        sumax = Matriz_entrenamiento[x].sum()
        sumay = Matriz_entrenamiento[y].sum()
        n = len(Matriz_entrenamiento)
        primedioX = sumax / n
        primedioY = sumay / n
        
        B1 = (n * ((Matriz_entrenamiento[x] * Matriz_entrenamiento[y]).sum()) - (sumax * sumay)) / (n * ((Matriz_entrenamiento[x]**2).sum()) - (sumax**2))
        B0 = primedioY - (B1 * primedioX)
        
        x_prueba = fila_prueba[x]
        y_real = fila_prueba[y]
        Y_predicha = B0 + B1 * x_prueba
        
        error_cuadrado = (y_real - Y_predicha)**2
        lista_de_errores_cuadrados.append(error_cuadrado)
        
    suma_total_de_errores = np.sum(lista_de_errores_cuadrados)
    return suma_total_de_errores

def calcular_e_interpretar_r2(SSR, SST, dataset_name, x, y):
    if SST == 0:
        r2 = 0
    else:
        r2 = 1 - (SSR / SST)
    
    print("\n" + "="*50)
    print("RESULTADO FINAL DEL ANÁLISIS")
    print("="*50)
    print(f"Dataset Analizado: {dataset_name}")
    print(f"Variable X (entrada): '{x}'")
    print(f"Variable Y (salida): '{y}'")
    print(f"\nCoeficiente de Determinación R²: {r2:.4f}")

    print("\n--- Interpretación ---")
    if r2 >= 0.7:
        print(f"Un valor de R² de {r2:.2%} indica una correlación lineal fuerte.")
        print("Regresión Lineal SÍ es una técnica que ofrece alta precisión en la predicción para este par de atributos.")
    elif r2 >= 0.4:
        print(f"Un valor de R² de {r2:.2%} indica una correlación lineal moderada.")
        print("Regresión Lineal es una técnica con precisión MODERADA para este par de atributos.")
    else:
        print(f"Un valor de R² de {r2:.2%} indica una correlación lineal débil o nula.")
        print("Regresión Lineal NO es una técnica que ofrezca buena precisión en la predicción para este par de atributos.")
    print("="*50)

def mostrar_opciones_columnas(dataframe):
    print("\nAtributos disponibles:")
    for col in dataframe.columns:
        print(f" - {col}")

def main():
    print("--- ANÁLISIS DE PRECISIÓN CON REGRESIÓN LINEAL ---")
    opcion_dataset = input("Seleccione el dataset a analizar:\n 1.- IRIS\n 2.- FOREST FIRES\nOpción: ")
    
    M = None
    nombre_df = ""
    
    match opcion_dataset:
        case "1":
            opciones_iris = {
                "1": ("Iris Setosa", iris_setosa),
                "2": ("Iris Versicolor", iris_versicolor),
                "3": ("Iris Virginica", iris_virginica)
            }
            opcion_iris_str = input("\nSeleccione el tipo de lirio:\n 1.- Iris Setosa\n 2.- Iris Versicolor\n 3.- Iris Virginica\nOpción: ")
            if opcion_iris_str in opciones_iris:
                nombre_df, M = opciones_iris[opcion_iris_str]
            else:
                print("Opción de lirio no válida.")
        case "2":
            nombre_df = "Forest Fires"
            M = forest_df
        case _:
            print("Opción de dataset no válida.")
    
    if M is not None:
        print(f"\nHa seleccionado el dataset: {nombre_df}")
        mostrar_opciones_columnas(M)
        
        X = input("\nEscriba el nombre del atributo para la variable 'x' (entrada): ").strip()
        Y = input("Escriba el nombre del atributo para la variable 'y' (salida): ").strip()

        if X in M.columns and Y in M.columns:
            if X == Y:
                print("\nError: Las variables 'x' y 'y' no pueden ser las mismas.")
                return

            print("\nCalculando... Por favor espere.")
            SST = calcular_abajo_SST(M, Y)
            SSR = calcular_arriba_LOOCV(M, X, Y)
            calcular_e_interpretar_r2(SSR, SST, nombre_df, X, Y)
        else:
            print(f"\nError: Uno o ambos atributos ('{X}', '{Y}') no existen. Verifique la escritura.")

if __name__ == "__main__":
    main()

    



        









