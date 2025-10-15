# -*- coding: utf-8 -*-
import re
import unicodedata
import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem.snowball import SnowballStemmer
from nltk.stem import WordNetLemmatizer


try:
    stopwords.words('spanish')
except LookupError:
    print("Descargando recursos de NLTK...")
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')
    nltk.download('omw-1.4')
    print("Recursos descargados.")

texto_original = "Los estudiantes están aprendiendo el procesamiento del lenguaje natural. El objetivo es limpiar y preparar los datos para que una computadora los comprenda mejor."

print("PASO 0: TEXTO ORIGINAL")
print(texto_original)
print("-" * 50)




def estandarizar_texto(texto):
    """
    Función para limpiar y estandarizar el texto:
    1. Convierte a minúsculas.
    2. Elimina acentos.
    3. Elimina puntuación, números y caracteres especiales.
    """

    texto = texto.lower()

    texto = ''.join(c for c in unicodedata.normalize('NFD', texto) 
                    if unicodedata.category(c) != 'Mn')

    texto = re.sub(r'[^a-zñ\s]', '', texto)
    
    return texto

texto_estandarizado = estandarizar_texto(texto_original)

print("PASO 1: TEXTO ESTANDARIZADO")
print(texto_estandarizado)
print("-" * 50)


tokens = word_tokenize(texto_estandarizado, language='spanish')

print("PASO 2: TOKENIZACIÓN")
print(tokens)
print("-" * 50)



stop_words = set(stopwords.words('spanish'))

tokens_sin_stopwords = [palabra for palabra in tokens if palabra not in stop_words]

print("PASO 3: ELIMINACIÓN DE PALABRAS VACÍAS")
print(tokens_sin_stopwords)
print("-" * 50)



stemmer = SnowballStemmer('spanish')
tokens_stemming = [stemmer.stem(palabra) for palabra in tokens_sin_stopwords]

print("PASO 4.1: DERIVACIÓN (STEMMING)")
print(tokens_stemming)
print("-" * 50)


lemmatizer = WordNetLemmatizer()
tokens_lematizacion = [lemmatizer.lemmatize(palabra) for palabra in tokens_sin_stopwords]

print("PASO 4.2: LEMATIZACIÓN (NLTK - resultado limitado)")
print(tokens_lematizacion)
print("-" * 50)



tabla_comparativa = pd.DataFrame({
    'Palabra Original': tokens_sin_stopwords,
    'Derivación (Stem)': tokens_stemming,
    'Lematización (Lemma)': tokens_lematizacion
})

print("PASO 5: TABLA COMPARATIVA")

print(tabla_comparativa.to_string())
print("-" * 50)
