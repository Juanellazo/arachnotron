# Arachnotron

Interfaz gráfica para generar **diagramas geoquímicos tipo aracnigrámas** (Elementos mayores, menores y trazas),
construida con **PySide6** y **matplotlib**.

Este proyecto nació en una clase de yacimientos minerales en donde se les pidio a los estudiantes
generar código para graficar, y pues al profe le salió mejor.
El código de esas clases fue mejorado y se le agregó una interfaz gráfica.


La base de datos se introduce o modifica directamente en una tabla editable
dentro del programa, o se carga desde un archivo (Excel, CSV, JSON o texto);
el diagrama se recalcula al instante.


![Vista previa de la GUI](img/vista_previa_gui.png)

## Diagrama Spider (REE normalizadas a condrita)

`spider_gui.py` — diagrama spider de tierras raras (La–Lu, normalización
Rock/Condríta, eje logarítmico).

Características:

- **Base de datos editable** en la propia ventana (doble clic para editar).
- **Carga/guardado**: `.xlsx`, `.csv`, `.json`, `.txt` (tab/s/coma).
- **Desacer / Rehacer** (50 pasos) y **agrupar/desagrupar** filas por grupo.
- **Diálogo de estilo**: tipo y color de línea, marcadores y tamaños
  (o automáticos por grupo).
- **12 bases de normalización** incluidas (Boynton 1984 por defecto; McDonough and Sun (1995),
  Anders and Grevesse (1989), Anders and Grevesse (1989), Lodders et al. (2009), Purmand et al. (2012)
  Barrat et al. (2012), Evensen et al. (1978), Wakita et al. (1971), Haskin et al. (1968), Taylor and McLennan (2009), Taylor and McLennan (1985) y Korotev (1996)).

- **Una línea media por grupo**, con leyenda.
- **Exportación a PNG** a 300 dpi.

![Diálogo de estilo](img/vista_previa_estilo.png)

## Formato de los datos

- Filas: una por muestra (o grupo).
- Columnas: elementos de tierras raras `La, Ce, Pr, Nd, Sm, Eu, Gd, Tb, Dy,
  Ho, Er, Tm, Yb, Lu` (los reconocidos; el resto se ignoran).
- Indexación: si existe una columna `Muestra`/`Sample`/`Id`/`Nombre`/`Rock`
  se usa como índice y las filas se agrupan por la columna `Grupo`; si no,
  la primera columna se toma como `Grupo`.

Un archivo de ejemplo (`data/muestras_trazas.xlsx`) se carga automáticamente
al abrir el programa.

**Manual de Usuario:** guía paso a paso para principiantes en [TUTORIAL.md](TUTORIAL.md).

## Uso desde el código fuente

Requiere Python 3.10+ :

```bash
pip install -r requirements.txt
python spider_gui.py
```

## Archivo ejecutable para Windows (.exe)

Descarga `Arachnotron.exe` desde la sección *Releases* (o desde los artifacts
del workflow **Build .exe (Windows)** en la pestaña *Actions*). No requiere
Python instalado: viene, en teoría, con todo incluido, con los datos de ejemplo.

Para compilarlo tú mismo (en Windows):

```bat
build_exe.bat
```

o manualmente:

```bat
pip install -r requirements.txt pyinstaller
pyinstaller Arachnotron.spec --noconfirm
```

El resultado queda en `dist\Arachnotron.exe`. El .exe busca los datos de
ejemplo en `data\muestras_trazas.xlsx` (junto al ejecutable) y, si no los
encuentra, usa la copia incluida.

## Estructura del repositorio

```
├── spider_gui.py              GUI del diagrama spider
├── Diagrama Spider.py         script original (referencia)
├── data/                      datos de ejemplo
├── img/                       capturas
├── Arachnotron.spec           spec de PyInstaller (.exe)
├── build_exe.bat / .sh        scripts de compilación
└── .github/workflows/         compilación del .exe en Windows (Actions)
```

## Licencia y créditos

MIT — basado en *Diagrama Spider.py* de JMHC (abr 2025).
Responsable: Juan Manuel Hernandez Cazares
Departamento de Geología.
Universidad de Sonora.
Contacto: juan.hernandez@unison.mx
