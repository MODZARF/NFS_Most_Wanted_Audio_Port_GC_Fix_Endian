import os
import re

# ================= CONFIGURACIÓN =================
# Estructura que espera el script:
# /entrada/  -> aquí va el .IDX original
# /PARTES/   -> aquí van los bloque_entrada_XXXX.bin del paso anterior
# /salida/   -> aquí sale el .IDX nuevo con _prueba
CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_ENTRADA = os.path.join(CARPETA_BASE, "entrada")
CARPETA_PARTES = os.path.join(CARPETA_BASE, "PARTES")
CARPETA_SALIDA = os.path.join(CARPETA_BASE, "salida")

TAMANO_MAQUETA = 9032  # Primeros 9032 bytes del IDX original
# =================================================

def clave_orden_natural(texto):
    """'bloque_entrada_11.bin' -> ordena el 11 como número, no como texto"""
    return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', texto)]

def crear_maqueta(data_idx):

    if len(data_idx) < TAMANO_MAQUETA:
        raise ValueError(f"El IDX tiene {len(data_idx)} bytes, se esperaban al menos {TAMANO_MAQUETA} para la maqueta.")

    maqueta = bytearray(data_idx[:TAMANO_MAQUETA])

    # Invertir cada bloque de 4 bytes
    for i in range(0, len(maqueta), 4):
        bloque = bytes(maqueta[i:i+4])
        maqueta[i:i+4] = bloque[::-1]

    return bytes(maqueta)

def buscar_bins():
    """Busca todos los .bin en PARTES, recursivo y ordenado naturalmente."""
    lista_bins = []
    for root, dirs, files in os.walk(CARPETA_PARTES):
        for nombre in files:
            if nombre.lower().endswith(".bin"):
                ruta_completa = os.path.join(root, nombre)
                nombre_relativo = os.path.relpath(ruta_completa, CARPETA_PARTES).replace("\\", "/")
                lista_bins.append((nombre_relativo, ruta_completa))

    lista_bins.sort(key=lambda x: clave_orden_natural(x[0]))
    return lista_bins

def procesar_idx(ruta_idx):
    nombre_idx = os.path.basename(ruta_idx)
    nombre_base, ext = os.path.splitext(nombre_idx)

    print(f"\n[+] Procesando: {nombre_idx}")

    with open(ruta_idx, "rb") as f:
        data_idx = f.read()

    print(f"[+] Creando maqueta de {TAMANO_MAQUETA} bytes con endianes invertidos cada 4 bytes...")
    data_maqueta = crear_maqueta(data_idx)

    lista_bins = buscar_bins()
    if not lista_bins:
        print(f"[!] No hay .bin en la carpeta 'PARTES'. No se puede crear el IDX.")
        return

    print(f"[+] Encontrados {len(lista_bins)} archivos .bin en PARTES - Ordenados naturalmente")

    os.makedirs(CARPETA_SALIDA, exist_ok=True)
    ruta_salida = os.path.join(CARPETA_SALIDA, f"{nombre_base}_prueba{ext}")

    offset_actual = len(data_maqueta)
    entradas = []

    with open(ruta_salida, "wb") as f_out:
        f_out.write(data_maqueta)

        for nombre, ruta_bin in lista_bins:
            with open(ruta_bin, "rb") as f_bin:
                data_bin = f_bin.read()

            tamaño = len(data_bin)
            entradas.append({
                "nombre": nombre,
                "offset": offset_actual,
                "tamaño": tamaño
            })

            f_out.write(data_bin)
            offset_actual += tamaño

    # Tabla en consola
    print("\n" + "="*80)
    print(f"{'NOMBRE':<50} | {'OFFSET':<10} | {'TAMAÑO':<10}")
    print("="*80)
    for e in entradas:
        print(f"{e['nombre']:<50} | 0x{e['offset']:08X} | 0x{e['tamaño']:08X} | {e['tamaño']} bytes")
    print("="*80)
    print(f"[OK] IDX final guardado en: {ruta_salida}")

    # Tabla txt al lado del IDX
    ruta_txt = ruta_salida + "_tabla.txt"
    with open(ruta_txt, "w", encoding="utf-8") as f_txt:
        f_txt.write("NOMBRE|OFFSET|TAMAÑO\n")
        for e in entradas:
            f_txt.write(f"{e['nombre']}|0x{e['offset']:08X}|0x{e['tamaño']:08X}\n")
    print(f"[OK] Tabla guardada en: {ruta_txt}")

def main():
    os.makedirs(CARPETA_ENTRADA, exist_ok=True)
    os.makedirs(CARPETA_PARTES, exist_ok=True)
    os.makedirs(CARPETA_SALIDA, exist_ok=True)

    archivos_idx = [a for a in os.listdir(CARPETA_ENTRADA) if a.lower().endswith(".idx")]

    if not archivos_idx:
        print(f"No hay archivos .IDX en la carpeta 'entrada'.")
        print(f"Pon tu .IDX en: {CARPETA_ENTRADA}")
        return

    for archivo in archivos_idx:
        procesar_idx(os.path.join(CARPETA_ENTRADA, archivo))

    print("\nListo!")

if __name__ == "__main__":
    main()