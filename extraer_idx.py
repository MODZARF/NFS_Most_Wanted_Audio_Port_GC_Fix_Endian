import os

# ================= CONFIGURACIÓN =================
# Pon tus .IDX en la carpeta "entrada" al lado del script
# Los bloques salen en "PARTES / NOMBRE_DEL_IDX / bloque_entrada_XXXX.bin"
CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_ENTRADA = os.path.join(CARPETA_BASE, "entrada")
CARPETA_SALIDA = os.path.join(CARPETA_BASE, "PARTES")
# =================================================

def leer_u32_cantidad(bytes4):
    # Esto si lo dejamos igual para saber cuantas entradas leer
    if bytes4[2] == 0x00 and bytes4[3] == 0x00:
        bytes4 = bytes4[::-1]
    bytes_valor = bytes([b for b in bytes4 if b != 0x00])
    if len(bytes_valor) == 0:
        return 0
    return int.from_bytes(bytes_valor, byteorder='big')

def obtener_offsets(data):
    """
    Lógica del primer script, pero en memoria:
    1. Salta 84 bytes
    2. Lee 4 bytes para la cantidad de audios
    3. Lee bloques de 16 bytes
    4. De cada bloque saca la parte 3 (bytes 8 al 12), la invierte
       y la convierte a entero. Ese es el offset.
    """
    if len(data) < 88:  # 84 + 4
        print("  Archivo muy pequeño, no se puede leer.")
        return []

    pos = 84
    count_bytes = data[pos:pos+4]
    pos += 4
    cantidad_audios = leer_u32_cantidad(count_bytes)

    print(f"  Cantidad de audios detectada: {cantidad_audios}")

    offsets = []
    for i in range(cantidad_audios):
        bloque = data[pos:pos+16]
        pos += 16

        if len(bloque) < 16:
            print(f"  Se acabó el archivo en el bloque {i}")
            break

        parte3_puntero = bloque[8:12]
        parte3_invertida = parte3_puntero[::-1]

        # Esto es lo que antes imprimías en hex para el txt
        # Ahora lo convertimos directo a int
        offset = int.from_bytes(parte3_invertida, byteorder='big')
        offsets.append(offset)

    return offsets

def cortar_bloques(ruta_idx, carpeta_salida_idx):
    os.makedirs(carpeta_salida_idx, exist_ok=True)

    print(f"\n[1/3] Leyendo IDX: {os.path.basename(ruta_idx)}")
    with open(ruta_idx, "rb") as f:
        data = f.read()

    tamano_total = len(data)
    print(f"  Tamaño total: {tamano_total} bytes")

    print(f"[2/3] Calculando offsets desde el IDX...")
    offsets = obtener_offsets(data)

    if not offsets:
        print("  No se encontraron offsets, se omite este archivo.")
        return 0

    # Agregamos el final del archivo para el ultimo bloque
    offsets.append(tamano_total)

    print(f"  Se encontraron {len(offsets)-1} offsets validos")

    print(f"[3/3] Cortando y guardando en: {carpeta_salida_idx}")
    bloques_guardados = 0

    for i in range(len(offsets) - 1):
        inicio = offsets[i]
        fin = offsets[i+1] - 1  # Restar 1 como pediste

        if inicio >= tamano_total or fin > tamano_total or inicio >= fin:
            print(f"  Saltando bloque {i}: Rango invalido 0x{inicio:X} a 0x{fin:X}")
            continue

        bloque_data = data[inicio:fin+1]  # +1 porque python corta antes del fin

        nombre = f"bloque_entrada_{i+1:04d}.bin"
        with open(os.path.join(carpeta_salida_idx, nombre), "wb") as f:
            f.write(bloque_data)

        print(f"  Bloque {i}: 0x{inicio:04X} a 0x{fin:04X} = {len(bloque_data)} bytes")
        bloques_guardados += 1

    print(f"  -> Guardados {bloques_guardados} bloques")
    return bloques_guardados

def main():
    os.makedirs(CARPETA_ENTRADA, exist_ok=True)
    os.makedirs(CARPETA_SALIDA, exist_ok=True)

    archivos = [a for a in os.listdir(CARPETA_ENTRADA) if a.lower().endswith(".idx")]

    if not archivos:
        print(f"No hay archivos .IDX en la carpeta 'entrada'.")
        print(f"Pon tus .IDX en: {CARPETA_ENTRADA}")
        return

    total = 0
    for archivo in archivos:
        ruta_idx = os.path.join(CARPETA_ENTRADA, archivo)
        nombre_base, _ = os.path.splitext(archivo)
        # Una subcarpeta por cada IDX para que no se mezclen los bloques
        carpeta_salida_idx = os.path.join(CARPETA_SALIDA, nombre_base)
        total += cortar_bloques(ruta_idx, carpeta_salida_idx)

    print(f"\nListo! Total bloques extraídos: {total}")
    print(f"Salida: {CARPETA_SALIDA}")

if __name__ == "__main__":
    main()