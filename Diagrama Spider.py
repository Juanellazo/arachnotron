# -*- coding: utf-8 -*-
"""
Created on Thu Apr 10 11:01:19 2025

@author: JMHC_
"""
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# lista de elementos
elementos_cl = ['La', 'Ce', 'Pr', 'Nd', 'Sm', 'Eu', 'Gd', 'Tb', 'Dy', 'Ho', 'Er', 'Tm', 'Yb', 'Lu', 'Y']
# generar el daraframe vacio para referencias
df_ref_cl = pd.DataFrame(columns=elementos_cl)

# agregar referencias
df_ref_cl.loc['Sun_McDonough_1989'] = [0.237, 0.612, 0.095, 0.467, 0.153, 0.058, 0.2055, 0.0374, 0.254, 0.0566, 0.1655, 0.0255, 0.17, 0.0254, 1.57]
df_ref_cl.loc['Boynton_1984'] = [0.31, 0.808, 0.122, 0.6, 0.195, 0.0735, 0.259, 0.0474, 0.322, 0.0718, 0.21, 0.0324, 0.209, 0.0322, 'nd']
df_ref_cl.loc['McDonough_Sun_1995'] = [0.237, 0.613, 0.0928, 0.457, 0.148, 0.0563, 0.199, 0.0361, 0.246, 0.0546, 0.16, 0.0247, 0.161, 0.0246, 1.57]
df_ref_cl.loc['Anders_Grevesse_1989'] = [0.2347, 0.6032, 0.0891, 0.4524, 0.1471, 0.056, 0.1966, 0.0363, 0.2427, 0.0556, 0.1589, 0.0242, 0.1625, 0.0243, 1.56]

# Convertir valores no numéricos en NaN
df_ref_cl = df_ref_cl.apply(pd.to_numeric, errors='coerce')

# Eliminar filas con NaN
df_ref_cl = df_ref_cl.dropna(axis=1)

# importar datos
file_path = Path(r'C:\Doctorado\articulo maestría\muestras_trazas.xlsx')
data_base = pd.read_excel(file_path, index_col='Grupo')

# Generar nuevo dataframe
# copia solo las columnas de interés
df_elementos = data_base[elementos_cl].copy()
# Asegurar que el orden coincida con el de las referencias
df_elementos = df_elementos[df_ref_cl.columns]

# apartar datos para normalizar
val_ref = df_ref_cl.loc['Boynton_1984']

# Normalizar y mantener el índice
df_norm = df_elementos.divide(val_ref, axis='columns')
df_norm.index = data_base.index  # conservar el índice "Grupo"
elementos = df_norm.columns

# Definir colores y marcadores para cada grupo
colores = ['salmon', 'teal', 'purple', 'black']
marcadores = ['X', 'P', 'D', 'p']

# Obtener los grupos únicos
df_norm_sorted = df_norm.sort_index(ascending=True)
grupos = df_norm_sorted.index.unique()

# Crear figura
plt.figure(figsize=(8, 4))

# Recorrer cada grupo con su estilo
for idx, grupo in enumerate(grupos):
    subgrupo = df_norm_sorted.loc[grupo]
    
    if isinstance(subgrupo, pd.Series):
        subgrupo = subgrupo.to_frame().T  # Convertir a DataFrame si es solo una fila

    color = colores[idx % len(colores)]
    marcador = marcadores[idx % len(marcadores)]

    for index, row in subgrupo.iterrows():
        plt.plot(elementos, row.values, marker=marcador, color=color, label=grupo)

# Eliminar duplicados de la leyenda
handles, labels = (plt.gca().get_legend_handles_labels())
labels = ['I', 'I', 'I', 'II', 'II', 'II', 'II', 'III', 'III','IV']
unique = dict(zip(labels, handles))
plt.legend(unique.values(), unique.keys(), loc = 'lower left',title='Groups')

plt.ylim(1,100)
plt.ylabel("Rock/Chondrite")
plt.yscale('log')
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.tight_layout()
plt.show()