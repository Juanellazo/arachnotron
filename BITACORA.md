# BITÁCORA — Proyecto Diagramas Geoquímicos con GUI (JMHC_)

> Log de retomada de conversación. Última actualización: 2026-12-12 (sesión Vela/Hermes).
> Leer esto primero para retomar el trabajo sin perder contexto.

## 1. Objetivo general

Portar la suite de 6 scripts de diagramas geoquímicos de rochas ígneas
(escritos para Windows, rutas `C:\Doctorado\articulo maestría\...`) a un
programa con **interfaz gráfica en español**, y eventualmente subirlo a
**GitHub** (quizá con README).

Scripts originales (en `/home/dayli/Descargas/Shared_Win/scripts/`, cada uno
en su subcarpeta o suelto):

| Script | Estado GUI |
|---|---|
| **Diagrama Spider** (`Diagrama Spider/Diagrama Spider.py`) | **HECHO** (`spider_gui.py`) |
| TAS | pendiente |
| AFM (usa mpltern + scipy) | pendiente |
| ACNK | pendiente |
| Harker | pendiente |
| Saccani (usa Ellipse) | pendiente |

Datos: `muestras_mayores.xlsx` (10×13, mayores) y `muestras_trazas.xlsx`
(10×31, trazas, índice Muestra + columna Grupo) en la carpeta scripts.
Referencias condritos: Sun_McDonough_1989, **Boynton_1984** (default),
McDonough_Sun_1995, Anders_Grevesse_1989 (embebidas en el código; también
`referencias.xlsx` en la carpeta del Spider).

## 2. Entorno

- **conda** 26.10.0 en `/home/dayli/miniconda3` (base py3.14); `~/.condarc`
  apunta `envs_dirs: [/opt/python-envs]` (carpeta compartida root:SharedApps,
  dayli está en grupo SharedApps gid 1005). ToS de anaconda aceptados
  (`conda tos accept --override-channels --channel https://repo.anaconda.com/pkgs/{main,r}`).
- **docto_env** en `/opt/python-envs/docto_env`: python 3.12.16,
  numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, mpltern 1.0.5,
  openpyxl 3.1.5, **PySide6 6.12.1**.
- Ejecutar: `conda activate docto_env && python spider_gui.py`
- Pruebas sin pantalla: `QT_QPA_PLATFORM=offscreen`.
- Verificación visual: `~/.local/bin/vision_analyze <img> [pregunta]`
  (modelo local Qwen4 35B A3B vía Magnitude en 127.0.0.1:10100 — 100% local).
- `gh` CLI **no instalado** (para el repo de GitHub hará falta).
- Skill de trabajo: `script-to-gui` (skills de Hermes) + `python-environments` + `magnitude`.

## 3. Estado de spider_gui.py (versión 2026-12-12, ~870 líneas)

### Estructura
- Barra de menú **gris** (#8c8c8c): Archivo | Edicion | Opciones | Ayuda.
- Toolbar: solo la etiqueta del archivo cargado (los botones se movieron a menús).
- QSplitter [460, 740]: izq "Base de Datos (editable)" (QTableWidget,
  **fondo blanco**, col Grupo en negrita), der "Visualización de datos"
  (fondo gris #d9d9d9, canvas matplotlib con constrained_layout + Expanding).

### Menús (verificado offscreen)
- **Archivo**: Nueva base de datos (vacía) Ctrl+N | Abrir datos... Ctrl+O |
  Guardar tabla como... Ctrl+S | — | Recalcular diagrama Ctrl+R | — | Salir Ctrl+Q
- **Edicion**: Deshacer Ctrl+Z | Rehacer Ctrl+Y | — | Agrupar datos |
  Desagrupar | — | Agregar fila | Agregar columna | — | Estilo... Ctrl+E
- **Opciones**: Base de normalización ▸ (4 condritos, radio checkable) | — |
  Exportar figura (PNG)...
- **Ayuda**: Acerca de...

### Modelos clave
- `ESTILO_DEF`: dict con line_style/line_color/line_width/marker/
  marker_color/marker_size ('auto' = ciclo por grupo). `EstiloDialog`
  (QDialog con QGroupBox Líneas + Marcadores, combos + spinboxes, botón
  Aplicar) → `MainWindow.abrir_estilo()` → `recalcular()`.
- Undo/Redo: pilas de snapshots `copy(deep=True)` del DataFrame
  (`_push_undo` en cada edición/fila/columna/agrupar; `MAX_UNDO=50`;
  `_nuevo_documento()` limpia pilas al cargar/nueva base).
- Agrupar datos: ordena filas por Grupo (orden de primera aparición,
  estable); guarda `_pre_agrupar`; Desagrupar restaura ese orden exacto.
- Tabla ↔ DataFrame (ESPEJO, no tocar a la ligera):
  - col 0 = Grupo (editable; si el df tiene índice Muestra, el valor viene
    de la columna Grupo; si no, del índice).
  - col 1 = Muestra solo si `df.index.name != 'Grupo'`.
  - `_columnas_tabla()` excluye Grupo de las columnas de datos cuando se
    muestra como col 0. `_llenar_tabla` y `_tabla_a_dataframe` derivan el
    esquema de la misma regla. Síntoma de espejo roto: header "Grupo"
    duplicado o `ValueError: N columns passed, N-1 data`.
- `plot_spider(ax, data_base, ref_name, estilo)`: una línea por grupo
  (promedio de sus muestras), grupos desde la columna Grupo (o el índice si
  no hay columna Muestra), orden de primera aparición, leyenda 'Grupos'
  lower-left, ylim(1,100) log, grid punteada, ylabel "Rock/Chondrite".
- Formatos: .xlsx/.xls/.csv/.txt/.tsv/.dat/.tab (detecta sep tab→coma→
  espacios)/.json. Guardar preserva el índice (to_csv/to_excel index=True;
  json con reset_index).
- Grupo/Muestra en carga (`leer_archivo`): detecta Grupo (case-insensitive);
  si hay Muestra/Sample/Id/Nombre/Rock → índice=Muestra, Grupo como dato;
  si no → índice=Grupo; sin Grupo → primera columna se renombraba Grupo.

### Verificación (suite offscreen v6, 2026-12-12, todo verde)
1. Menús + submenú de refs (Boynton checked) 2. Toolbar 0 botones
3. Undo/Redo (19.9→55→19.9→55) 4. Agrupar agrupa y Desagrupar restaura
5. Estilo: dialog valores + línea -- roja lw2.5 marcador o verde ms10
6. Radio de refs cambia título y check único 7. Roundtrip csv 55→55
8. Capturas revisadas con vision_analyze: tabla blanca, menú gris, sin glitches.

Capturas: `vista_previa_gui.png` (default) y `vista_previa_estilo.png`
(estilo custom) junto al script. Suite de prueba:
`~/.hermes/cache/scratch/test_spider_gui_v6.py` (puede borrarse; se
reescribe fácil).

## 4. Decisiones/prioridades del usuario (resumen)

- UI **en español**; "Edicion" sin tilde a propósito (así en el boceto y
  así lo escribe el usuario).
- Ritmo: el usuario dirige — verificar capacidad, reportar, y ESPERAR
  "prosigue". Un diagrama a la vez.
- Boceto UI: `programa simple.png` (title bar con nombre + Minimizar
  amarillo/Maximizar cian/Cerrar rojo; panel izq Base de Datos ~45%,
  der Visualización ~55%). La barra de título personalizada del boceto
  aún NO se implementó (usa frame nativo) — pendiente si el usuario lo pide.
- 2026-12-12: menú gris (no amarillo), viz panel gris, tabla editable,
  grupos por usuario/archivo, formatos múltiples; luego menús ampliados
  (toolbar reducida), undo/redo, agrupar/desagrupar, Estilo..., base de
  normalización en Opciones, tabla blanca.
- Apagado de la PC: requiere sudo → el usuario lo hace a mano (Vela no
  puede sin contraseña).

## 5. Pendientes / siguientes pasos

1. **GitHub**: instalar gh CLI o git+web; crear repo (nombre por definir),
   .gitignore (pycache), README (pendiente confirmación del usuario),
   subir scripts + GUIs.
2. **Otros 5 GUIs** (TAS, AFM, ACNK, Harker, Saccani) — mismo patrón:
   leer script original → portar plot → ventana con la plantilla
   (skill script-to-gui, references/gui-template.md). Rep ath de rutas
   Windows → `SCRIPTS_DIR`.
3. Barra de título personalizada del boceto (Minimizar/Maximizar/Cerrar) —
   opcional, solo si el usuario lo pide.
4. Detalles menores conocidos: leyenda en orden de aparición del archivo
   (I, III, II, IV con los datos actuales — intencional); "Agrupar datos"
   interpreta "agrupar" como ordenar filas por grupo (si el usuario quería
   fusionar filas en promedio, se ajusta); Desagrupar restaura la foto
   previa al agrupar (ediciones hechas estando agrupado se pierden al
   desagrupar — documentado).

## 6. Cómo retomar

- Leer este archivo + `spider_gui.py` + skill `script-to-gui`.
- Probar rápido: `QT_QPA_PLATFORM=offscreen` con la suite v6 (sección 3).
- Captura → `vision_analyze` para revisar cambios visuales.
- El usuario habla español informal; respuestas en español; el agente se
  llama Vela.

## 7. Bitácora de fixes

- **2026-12-13 — ventana fantasma "Figure 1".** Al ejecutar dentro de
  Spyder aparecía una segunda ventana llamada "Figure 1": `plt.subplots()`
  registra la figura en el Gcf de pyplot y el manager Qt crea un canvas
  huérfano (top-level sin padre) que Spyder mostraba. Fix: construir la
  figura con `matplotlib.figure.Figure(...)` + `add_subplot(111)` y quitar
  el import de pyplot. Verificado offscreen: `Gcf.get_all_fig_managers()`
  vacío, un solo top-level ('Arachnotron'), captura revisada por vision.

- **2026-12-13 — título cortado al exportar.** Con referencias largas
  ("Taylor & McLennan (2009)"), el título de UNA línea centrado en los axes
  desbordaba el borde derecho de la figura y se cortaba (en pantalla y en
  exportación; constrained_layout no fija el desborde horizontal). Fix:
  título en dos líneas, `ax.set_title(f"Diagrama Spider\nnormalizado a
  {ref_name}")`. Verificado offscreen con la referencia larga: bbox del
  título dentro del canvas y vision revisó GUI + export PNG sin cortes.

## 8. Publicación en GitHub y .exe (2026-12-13)

- Esta carpeta ES la raíz del repo git (`main`, commit inicial 0f9b0b7):
  README (español, con capturas en `img/`), LICENSE MIT, `.gitignore`,
  `requirements.txt`, datos de ejemplo en `data/`, spec `Arachnotron.spec`
  (onefile, windowed, datos embebidos), `build_exe.bat` / `build_exe.sh`
  y workflow `.github/workflows/build-exe.yml` (runner windows-latest,
  se dispara a mano o con tag `v*`).
- Rutas del script repathed: `APP_DIR` congelado-aware (`sys.frozen` →
  carpeta del ejecutable; si no → carpeta del script) y `datos_iniciales()`
  que busca `data/muestras_trazas.xlsx` junto al programa o dentro de
  `_MEIPASS`. Ya no hay rutas `/home/dayli/...` hardcodeadas.
- PyInstaller 6.22.3 (en docto_env): build Linux onefile 185 MB, smoke
  test offscreen del binario (arranca, evento Qt vivo, `data/` embebida
  dentro de `_MEI*`). Build Windows con `build_exe.bat` en la laptop del
  usuario (Win 11, carpeta Shared_Win sincronizada en tiempo real):
  `dist/Arachnotron.exe` PE32+ x64 GUI, 87.5 MB — **verificado por el
  usuario: corre bien**.
- Pendiente: `gh auth login` (gh instalado, sin auth) → crear repo y
  push; opcional tag `v1.0.0` para que Actions compile el .exe.