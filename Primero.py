import tkinter as tk
from tkinter import filedialog
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

root = tk.Tk()
root.withdraw()

def abrir_archivo():
    archivo = filedialog.askopenfilename(
        title="Selecciona un archivo Excel",
        filetypes=[("Archivos Excel", "*.xlsx"), ("Todos los archivos", "*.*")]
    )

    if not archivo:
        print("No se seleccionó ningún archivo.")
    else:
        try:
            df = pd.read_excel(archivo)

            lista = df.iloc[:, 0].tolist()

            print("Datos cargados:")
            print(lista)


        except Exception as e:
            print(f"Error al leer el archivo: {e}")
        return lista




def c_media(datos):
    suma = 0
    for x in datos:
        suma += x
    media = suma/len(datos)
    return media


def c_desviacion_estandar(datos):
    des_est = 0
 
    sumatoria = 0
    varianza = 0


    for z in datos:
        sumatoria += (z - c_media(datos))*(z -c_media(datos))
    varianza = sumatoria / (len(datos)-1)
    des_est = varianza ** 0.5
        
    return des_est


def primer_criterio(datos):
    porcentaje = ((len(datos) * 64)/100)
    datos = sorted(datos)
    suma = 0
    for x in datos:
        suma += x
    media = suma/len(datos)
    
    rango1 = media - c_desviacion_estandar(datos)
    rango2 = media + c_desviacion_estandar(datos)
    
    final = [x for x in datos if rango1 <= x <= rango2]
    
    print("==============================================================================================")
    
    if len(final) >= porcentaje: 
        
        print("Cumple el primer criterio (68%)")
        print(f"El rango para cumplir el primer criterio es:  [{rango1},{rango2}]" )
        return 1
    else:
        print("No cumple el primer criterio")
   
    
    print(f"Los valores que entran en el rango son: {final}")
    return 0


    
    
def segundo_criterio(datos):
    
    porcentaje = ((len(datos) * 95)/100)
    datos = sorted(datos)
    suma = 0
    
    for x in datos:
        suma += x
    media = suma/len(datos)
    
    rango1 = media - (c_desviacion_estandar(datos))*2
    rango2 = media + (c_desviacion_estandar(datos))*2
    
    final = [x for x in datos if rango1 <= x <= rango2]
    print("==============================================================================================") 
    if len(final) >= porcentaje: 
        
        print("Cumple el segundo criterio (95%)")
        print(f"El rango para cumplir el segundo criterio es:  [{rango1},{rango2}]" )
        return 1
    else:
        print("No cumple el segundo criterio")
   
    
    print(f"Los valores que entran en el rango son: {final}")
    return 0
    

    
    
def tercer_criterio(datos):
    
    porcentaje = ((len(datos) * 99)/100)
    datos = sorted(datos)
    suma = 0
    
    for x in datos:
        suma += x
    media = suma/len(datos)
    
    rango1 = media - (c_desviacion_estandar(datos))*3
    rango2 = media + (c_desviacion_estandar(datos))*3
    
    final = [x for x in datos if rango1 <= x <= rango2]
    print("==============================================================================================")
    if len(final) >= porcentaje: 
        
        print("Cumple el tercer criterio (99%)")
        print(f"El rango para cumplir el tercer criterio es:  [{rango1},{rango2}]" )
        return 1
    else:
        print("No cumple el tercer criterio")
   
    
    print(f"Los valores que entran en el rango son: {final}")
    print("==============================================================================================")

    return 0

    
    


def graficar_histograma(datos):
    mu = c_media(datos)
    sigma = c_desviacion_estandar(datos)

    # Histograma
    plt.hist(datos, bins=10, density=True, 
             color="#4CAF50", edgecolor="black", alpha=0.7)

    # Curva Gauss
    x = np.linspace(min(datos)-10, max(datos)+10, 500)
    y = (1/(sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu)/sigma)**2)
    plt.plot(x, y, color="navy", linewidth=2, label="Campana de Gauss")

    # Línea de la media
    plt.axvline(mu, color="orange", linestyle="--", linewidth=2, label=f"Media = {mu:.2f}")

    # Etiquetas
    plt.title("Histograma con Campana de Gauss", fontsize=14, fontweight="bold")
    plt.xlabel("Valores", fontsize=12)
    plt.ylabel("Densidad", fontsize=12)
    plt.legend()
    plt.show()

def main():
    datosClase = [75, 97, 71, 65, 84, 27, 108, 91, 122, 82, 96, 58, 94, 43, 116, 123, 
         91, 120, 94, 43, 74, 73, 68, 54, 50, 49, 81, 128, 103, 76, 120, 94,
         79, 80, 82, 71, 88, 88, 47, 73, 71, 106, 86, 108, 84, 93, 77, 107, 44, 127] 
    print("1- Datos vistos en clase")
    print("2- Selecciona archivo excel")
    numero = input("Selecciona una opcion: ")

    match numero:
        case "1":
            datos = datosClase
            formula(datos)
            return
        case "2": 
            datos = abrir_archivo()
            formula(datos)
def formula(datos):
    if (primer_criterio(datos) + segundo_criterio(datos) + tercer_criterio(datos)) == 3:
        print("Corresponde a una distribucion normal")
        print(f"La desviacion estandar es {c_desviacion_estandar(datos)}")
        print(f"La media es:  {c_media(datos)}")
        graficar_histograma(datos)
    else:
        print("No corresponde a una distribucion normal")
        print(f"La desviacion estandar es {c_desviacion_estandar(datos)}")
        print(f"La media es:  {c_media(datos)}")
        graficar_histograma(datos)
        
    
if __name__ == "__main__":
    main()



