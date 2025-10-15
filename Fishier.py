import pandas as pd
import numpy as np


archivo = pd.read_csv("C:/Users/Jair/Downloads/wdbc.csv")
archivo = archivo.drop(columns="ID")


X1 = archivo[archivo["Diagnosis"] == "B"]
X2 = archivo[archivo["Diagnosis"] == "M"]


X1 = X1.drop(columns="Diagnosis")
X2 = X2.drop(columns="Diagnosis")


vector_media_x1 = X1.mean(numeric_only=True)
vector_media_x2 = X2.mean(numeric_only=True)


nombres_colums = X1.columns
nombres_filas = X1.ffill

X1_centrado = X1 - vector_media_x1

X2_centrado = X2 - vector_media_x2


tamaño = X1.shape[1] 


S1 = np.zeros((tamaño, tamaño))

S2 = np.zeros((tamaño, tamaño))

n = X1.shape[0]
m = X2.shape[0]

for i in range(tamaño):
    for j in range(tamaño):
        columnaI = X1_centrado.iloc[:, i]
        columnaJ = X1_centrado.iloc[:, j]
        
        if i == j:
            resultado = np.sum(columnaI ** 2)
            S1[i,j] = resultado
        else:
            resultado = np.sum(columnaI * columnaJ)
            S1[i,j] = resultado

for i in range(tamaño):
    for j in range(tamaño):
        columnaI = X2_centrado.iloc[:, i]
        columnaJ = X2_centrado.iloc[:, j]
        
        if i == j:
            resultado = np.sum(columnaI ** 2)
            S2[i,j] = resultado
        else:
            resultado = np.sum(columnaI * columnaJ)
            S2[i,j] = resultado
            


Sp = (n*S1) + (m*S2) / ((n + m) -2)


SpMenosUno = np.linalg.inv(Sp)

RadiusMean = float(input("RadiusMean: "))
TextureMean = float(input("TextureMean: "))
PerimeterMean = float(input("PerimeterMean: "))
AreaMean = float(input("AreaMean: "))
SmoothnesMean = float(input("SmoothnesMean: "))
CompactnessMean = float(input("CompactnessMean: "))
ConcavityMean = float(input("ConcavityMean: "))
ConcavePointsMean = float(input("ConcavePointsMean: "))
SymmetryMean = float(input("SymmetryMean: "))
FractaldimMean = float(input("FractaldimMean: "))
RadiusSE = float(input("RadiusSE: "))
TextureSE = float(input("TextureSE: "))
PerimeterSE = float(input("PerimeterSE: "))
AreaSE = float(input("AreaSE: "))
SmoothnesSE = float(input("SmoothnesSE: "))
CompactnessSE = float(input("CompactnessSE: "))
ConcavitySE = float(input("ConcavitySE: "))
ConcavePointsSE = float(input("ConcavePointsSE: "))
SymmetrySE = float(input("SymmetrySE: "))
FractaldimSE = float(input("FractaldimSE: "))
RadiusWorst = float(input("RadiusWorst: "))
TextureWorst = float(input("TextureWorst: "))
PerimeterWorst = float(input("PerimeterWorst: "))
AreaWorst = float(input("AreaWorst: "))
SmoothnesWorst = float(input("SmoothnesWorst: "))
CompactnessWorst = float(input("CompactnessWorst: "))
ConcavityWorst = float(input("ConcavityWorst: "))
ConcavePointsWorst = float(input("ConcavePointsWorst: "))
SymmetryWorst = float(input("SymmetryWorst: "))
FractaldimWorst = float(input("FractaldimWorst: "))


XNueva = {
    "RadiusMean": RadiusMean,
    "TextureMean": TextureMean,
    "PerimeterMean": PerimeterMean,
    "AreaMean": AreaMean,
    "SmoothnesMean": SmoothnesMean,
    "CompactnessMean": CompactnessMean,
    "ConcavityMean": ConcavityMean,
    "ConcavePointsMean": ConcavePointsMean,
    "SymmetryMean": SymmetryMean,
    "FractaldimMean": FractaldimMean,
    "RadiusSE": RadiusSE,
    "TextureSE": TextureSE,
    "PerimeterSE": PerimeterSE,
    "AreaSE": AreaSE,
    "SmoothnesSE": SmoothnesSE,
    "CompactnessSE": CompactnessSE,
    "ConcavitySE": ConcavitySE,
    "ConcavePointsSE": ConcavePointsSE,
    "SymmetrySE": SymmetrySE,
    "FractaldimSE": FractaldimSE,
    "RadiusWorst": RadiusWorst,
    "TextureWorst": TextureWorst,
    "PerimeterWorst": PerimeterWorst,
    "AreaWorst": AreaWorst,
    "SmoothnesWorst": SmoothnesWorst,
    "CompactnessWorst": CompactnessWorst,
    "ConcavityWorst": ConcavityWorst,
    "ConcavePointsWorst": ConcavePointsWorst,
    "SymmetryWorst": SymmetryWorst,
    "FractaldimWorst": FractaldimWorst
}

x_nuevo = np.array(list(XNueva.values()))


Dos = SpMenosUno@(vector_media_x1 - vector_media_x2).T


vectorMedia = (vector_media_x1 + vector_media_x2) / 2

Uno = x_nuevo - vectorMedia
LDeEquis = Uno @ Dos


print(LDeEquis)

if LDeEquis >0 :
    print("El nuevo registro pertenece a un diagnostico bueno")
else:
    print("El nuevo registro pertenece a un diagnostico malo")




