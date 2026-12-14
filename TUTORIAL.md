# Tutorial de Arachnotron

Guía paso a paso para usar el programa, pensada para quien no es muy versado
con las computadoras. No necesitas saber programar ni instalar nada en Windows.

---

## 1. ¿Qué es Arachnotron?

Arachnotron es un programa que dibuja **diagramas spider o aragnigramas**: gráficas de
tierras raras (los elementos Lantánidos, del Lantano Lutecio) muy usadas
en geología para comparar la composición de las rocas. El proyecto nacio en una clase de yacimientos minerales
en donde se les pidio a los estudiantes generar código para graficar, y pues al profe le salió mejor.

Usar el programa es bastante sencillo:

1. Escribes (o abres) los datos químico de tus muestras en una **tabla**.
2. El programa calcula y dibuja la gráfica **automáticamente**.
3. Guardas la tabla o exportas la gráfica como imagen (PNG).

![Vista general del programa](img/vista_previa_gui.png)

---

## 2. Instalar y abrir el programa (Windows)

1. Descarga el archivo **Arachnotron.exe** (desde la sección *Releases*
   del repositorio en GitHub, o pídeselo a quien te lo compartió).
2. Crea una carpeta donde lo vayas a guardar, por ejemplo
   `Documentos\Arachnotron`, y copia el archivo ahí.
   *El programa busca una carpeta llamada `data` con un archivo de
   ejemplo justo al lado del .exe; si no la encuentra, usa una copia
   que viene embebida. Es decir: puedes mover el .exe a donde quieras.*
3. Haz **doble clic** en `Arachnotron.exe`.
4. **La primera vez**, Windows puede mostrar un pantallazo azul que dice
   *"Windows protegió tu PC"* (se llama SmartScreen; es normal, el
   programa no está firmado digitalmente). Para abrirlo de todas formas:
   haz clic en **"Más información"** y luego en **"Ejecutar de todos
   modos"**.
5. Espera unos segundos: la primera apertura es un poco más lenta porque
   el programa se "descomprime" a sí mismo. Las siguientes abre más rápido.

> **Truco:** clic derecho sobre `Arachnotron.exe` → *Enviar a* →
> *Escritorio (crear acceso directo)* y lo abres con doble clic desde
> donde más te acomode.

### Linux y macOS (opcional, desde el código fuente)

Solo si ya tienes Python 3.10 o más nuevo:

```bash
pip install -r requirements.txt
python spider_gui.py
```

---

## 3. Conozcamos la ventana

Al abrirlo verás tres zonas:

- **Arriba: los menús** — Archivo, Edicion, Opciones y Ayuda.
- **A la izquierda: "Base de Datos"** — la tabla donde viven tus datos.
  Puedes editarla directamente con la computadora.
- **A la derecha: "Visualización de datos"** — la gráfica. Se actualiza
  sola cada vez que cambias algo en la tabla.

Al abrir por primera vez, el programa carga un **archivo de ejemplo** con
10 muestras, para que puedas jugar con él sin riesgo: si lo desordenas,
solo vuelve a abrir el programa.

---

## 4. Escribir tus datos en la tabla

### El formato que espera el programa

- **Cada fila es una muestra** (o un grupo de muestras).
- **Las columnas son los elementos químicos.** Los que reconoce el
  programa son exactamente estos (ojo, así, con mayúscula y minúscula):

  `La` `Ce` `Pr` `Nd` `Sm` `Eu` `Gd` `Tb` `Dy` `Ho` `Er` `Tm` `Yb` `Lu`

  (las que no reconozca simplemente se ignoran).
- **Decimales con punto**, no con coma: `12.5` y no `12,5`.
- Los valores pueden ser concentraciones en cualquier unidad (ppm, por
  ejemplo), **siempre y cuando todas las muestras usen la misma unidad**.
  El programa normaliza, así que la unidad no cambia la forma de la gráfica.

### Si tus datos tienen columna "Grupo"

Cuando varias muestras son del mismo tipo (por ejemplo, 3 basaltos y
4 andesitas), agrega una columna llamada **Grupo** y escríbele el mismo
nombre a las filas del mismo tipo:

| Grupo | Muestra | La | Ce | ... |
|-------|---------|-----|-----|-----|
| Basalto | P-01 | 15.2 | 32.1 | ... |
| Basalto | P-02 | 14.8 | 31.5 | ... |
| Andesita | P-03 | 22.4 | 45.0 | ... |

El programa dibuja **una línea promediada por cada grupo** (Basalto =
promedio de P-01 y P-02; Andesita = P-03) con su propio color y marcador.

### Editar una celda

1. Haz **doble clic** sobre la celda (o selecciónala y presiona una tecla).
2. Escribe el valor.
3. Presiona **Enter**. La gráfica se actualiza al instante.

### Agregar filas (más muestras)

Menú **Edicion → Agregar fila**. Se crea una fila al final de la tabla;
llénala como las demás.

### Agregar columnas (más elementos)

Menú **Edicion → Agregar columna**. Te pide un nombre: escribe el símbolo
del elemento **exactamente igual** que en la lista de arriba (por ejemplo
`Y` para Itrio, si tus datos lo traen) y presiona Aceptar. Luego
escribe los valores en la columna nueva.

---

## 5. Empezar desde cero (sin archivo de ejemplo)

Menú **Archivo → Nueva base de datos (vacía)** (o `Ctrl+N`). La tabla se
limpia y queda una fila lista para ti, con las 15 columnas de elementos
ya creadas. Solo escribe el nombre del grupo en la primera columna y los
valores.

---

## 6. Abrir tus propios archivos

Menú **Archivo → Abrir datos...** (o `Ctrl+O`). Formatos aceptados:

| Extensión | Ejemplo |
|-----------|---------|
| `.xlsx` / `.xls` | Excel |
| `.csv` | CSV separado por comas |
| `.txt` / `.tsv` / `.dat` | texto separado por comas, tabs o espacios |
| `.json` | JSON |

Lo ideal es un archivo con las filas = muestras y las columnas de
elementos, como se explica en la sección 4.

---

## 7. Guardar tu trabajo

Menú **Archivo → Guardar tabla como...** (o `Ctrl+S`). Eliges nombre,
carpeta y formato (Excel, CSV, JSON o texto). Se guarda también la
columna de Grupo/Muestra.

> **Consejo:** guarda tu base de datos en `.xlsx` o `.csv` de vez en
> cuando. El .exe por sí solo no guarda nada: si apagas la computadora
> sin guardar, los cambios de la tabla se pierden.

---

## 8. Cambiar la base de normalización

El diagrama compara tus rocas contra un "valor de referencia" (condrita
primordial o solar). Por defecto usa **Boynton (1984)**.

Para cambiarla: menú **Opciones → Base de normalización** y elige otra
de las 12 incluidas (Sun & McDonough, Taylor & McLennan, Korotev, etc.).
La gráfica se recalcula al momento y el título indica contra cuál vas.

---

## 9. Darle estilo a la gráfica

Menú **Edicion → Estilo...** (o `Ctrl+E`). En la ventana puedes cambiar:

- **Líneas:** estilo (sólida, punteada…), color y grosor.
- **Marcadores:** la figurita de cada punto (círculo, triángulo, rombo…),
  su color y tamaño.

Todo en "Automático" deja que el programa asigne un color y marcador
distinto a cada grupo. **Aplicar** para ver los cambios.

![Diálogo de estilo](img/vista_previa_estilo.png)

---

## 10. Ordenar por grupos

Si tus filas están revueltas y quieres verlas juntas por grupo:
menú **Edicion → Agrupar datos** (ordena las filas por grupo, sin
cambiar los valores). **Edicion → Desagrupar** regresa al orden original.

---

## 11. Exportar la gráfica como imagen

Menú **Opciones → Exportar figura (PNG...)**. Eliges nombre y carpeta, y
guardas la gráfica en **300 dpi** (calidad de publicación, lista para
Word, PowerPoint o un artículo).

---

## 12. Si te equivocas

- **Deshacer / Rehacer:** `Ctrl+Z` y `Ctrl+Y` (o menú Edicion). Guardan
  hasta 50 pasos: cambios en celdas, filas, columnas y agrupamientos.
- **Acerca de:** menú Ayuda → Acerca de... (versión y contacto).

---

## 13. Atajos de teclado

| Tecla | Acción |
|-------|--------|
| `Ctrl+N` | Nueva base de datos vacía |
| `Ctrl+O` | Abrir datos |
| `Ctrl+S` | Guardar tabla como… |
| `Ctrl+R` | Recalcular diagrama |
| `Ctrl+Z` / `Ctrl+Y` | Deshacer / Rehacer |
| `Ctrl+E` | Diálogo de estilo |
| `Ctrl+Q` | Salir |

---

## 14. Problemas frecuentes

**"Windows protegió tu PC" al abrir el .exe**
Es el SmartScreen (ver sección 2, paso 4): *Más información → Ejecutar
de todos modos*. Solo pasa en los primeros arranques.

**La gráfica dice "Sin datos para graficar" o sale vacía**
- Revisa que las columnas de elementos se escriban **exactamente** `La`,
  `Ce`, `Pr`… (sin espacios de más, con esa mayúscula/minúscula).
- Revisa que haya al menos un número escrito en la tabla.

**Los números no se reconocen**
Casi siempre es el separador decimal: usa **punto** (`12.5`), no coma
(`12,5`). Si exportaste desde Excel en español, revisa el CSV.

**El programa abre lento**
Normal la primera vez (se descomprime). Cierra la ventana y ábrelo de
nuevo si algo se traba.

**Perdí mis datos al cerrar**
El .exe no autoguarda: usa **Archivo → Guardar tabla como…** antes de
cerrar (`Ctrl+S`).

**Quiero empezar de cero**
Cierra y vuelve a abrir el programa (recarga el ejemplo), o usa
`Ctrl+N` para una base vacía.

---

*¿Dudas o reportes? juan.hernandez@unison.mx*
