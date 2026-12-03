# 🎮 NFSMW PS2 ➜ GameCube - Port de Audios

Conjunto de scripts en Python para invertir los **Endianness** de los archivos de audio de **Need for Speed: Most Wanted de PS2** para que funcionen correctamente en **GameCube**.

Básicamente, esto te permite **portear los audios de PS2 a GC**.

> ✅ Ya fue testeado con los archivos del idioma **Español**.
> Funciona con cualquier otro idioma, siempre y cuando uses los archivos de ese idioma.

---

## 📋 Requisitos

* Tener una copia **original** del juego de PS2
* Tener una copia **original** del juego de GameCube
* Tener extraídos de la ISO de PS2 los archivos:
    * `.BIG`
    * `.IDX`
* Tener **Python** instalado

---

## 🚀 Cómo usarlo

1. Mete en la carpeta **`entrada`** los archivos originales `.BIG` y `.IDX` del idioma que quieras de la versión de PS2.

Ejemplo:
COPSPEECH_SP.BIG
COPSPEECH_SP.IDX


2. Ejecuta el script **`iniciar.py`**

Espera unos minutos a que se complete el proceso automáticamente.


3. Una vez termine, los archivos nuevos quedarán guardados en la carpeta **`salida`** con el nombre de **`_prueba`** al final.

Ejemplo:
COPSPEECH_SP_prueba.BIG
COPSPEECH_SP_prueba.IDX


¡Y listo! 🎉 Esos archivos ya quedan listos para ser reemplazados en el juego de la versión de GameCube.

---

> ⚠️ **Nota importante:**
> Para reemplazar los archivos en la versión de GameCube es necesario extraer el contenido de una **ISO original de GameCube** con herramientas de terceros como **GameCube ISO Tool**.
>
> Y a su vez es necesario extraer los `.bin` del juego con herramientas como **NFS.BIN.TOOL de Ekey**.

---

## 📢 Nota sobre los audios de policía con megáfono

> ⚠️ **Puede haber conflictos con los audios de policía que hablan por megáfono provocando que el juego se congele.**

Debido a que esos audios varían entre idiomas el proceso toca hacerlo manual.
Para solucionarlo, haz esto:

### 1.
Extrae el `.BIG` nuevo "_prueba" y el .Big original, con el script `extraer_big.py` que está en la carpeta **`complementos`** (para usarlo debe editar las variables de las rutas).

### 2.
Busca entre los archivos del .Big original los que contengan los audios de megáfono. Para ello puedes usar herramientas como **foobar con vgmstream** para escuchar los audios y ubicarlos.

### 3.
Una vez ubicados, sepáralos en otra carpeta y ejecuta el script `invertir_endianes_megafono.py` (para usarlo debe editar las variables de las rutas)..

### 4.
Luego reemplaza los archivos en el contenido extraido del .BIG _prueba con las ya convertidas y empaqueta un nuevo `.BIG` con el script `crear_big.py`.

¡Y listo! 🔊

---

## 🙏 Créditos y agradecimientos

* **ZARF** - Por la investigación y desarrollo para crear la lógica de los scripts.
* **Meta AI** - Por la programación de los scripts.

---

## ⚖️ Aviso legal

Este proyecto es con fines educativos y de investigación. Utiliza únicamente copias originales de los juegos que poseas legalmente.
