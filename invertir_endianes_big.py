import os

# ================= CONFIGURACIÓN =================
# El script busca la carpeta "entrada" al lado del .py
# y deja los resultados en "salida"
CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_ENTRADA = os.path.join(CARPETA_BASE, "entrada")
CARPETA_SALIDA = os.path.join(CARPETA_BASE, "salida")
# =================================================

def invertir_bloque(data, patron):
    """
    Para SCCl / SCDl:
    Salta 4 bytes después del patrón, e invierte los siguientes 4 bytes.
    """
    contador = 0
    i = 0
    data = bytearray(data)
    patron_bytes = patron.encode('ascii')

    while True:
        pos = data.find(patron_bytes, i)
        if pos == -1:
            break

        inicio_bloque = pos + len(patron_bytes) + 4
        fin_bloque = inicio_bloque + 4

        if fin_bloque <= len(data):
            bloque_original = bytes(data[inicio_bloque:fin_bloque])
            bloque_invertido = bloque_original[::-1]

            data[inicio_bloque:fin_bloque] = bloque_invertido
            print(f"[{patron}] En 0x{pos:08X} | Bloque 0x{inicio_bloque:08X}: {bloque_original.hex()} -> {bloque_invertido.hex()}")
            contador += 1
        else:
            print(f"[{patron}] En 0x{pos:08X} pero no hay 4 bytes completos, se omite.")

        i = pos + 1

    return data, contador

def invertir_hrin(data):
    """
    Para HrIn:
    1. Invierte los 2 bytes siguientes al string.
    2. Salta 6 bytes después de esos 2 bytes invertidos.
    3. Invierte los siguientes 2 bytes después de ese salto.
    """
    contador = 0
    i = 0
    data = bytearray(data)
    patron_bytes = b"HrIn"

    while True:
        pos = data.find(patron_bytes, i)
        if pos == -1:
            break

        # Primer bloque: justo después de "HrIn" (pos + 4), 2 bytes
        inicio1 = pos + len(patron_bytes)
        fin1 = inicio1 + 2

        # Segundo bloque: después de los 2 primeros + salto de 6
        # pos + 4 + 2 + 6 = pos + 12
        inicio2 = fin1 + 6
        fin2 = inicio2 + 2

        if fin2 <= len(data):
            bloque1 = bytes(data[inicio1:fin1])
            bloque1_inv = bloque1[::-1]
            data[inicio1:fin1] = bloque1_inv

            bloque2 = bytes(data[inicio2:fin2])
            bloque2_inv = bloque2[::-1]
            data[inicio2:fin2] = bloque2_inv

            print(f"[HrIn] En 0x{pos:08X} | Bloque1 0x{inicio1:08X}: {bloque1.hex()} -> {bloque1_inv.hex()} | Bloque2 0x{inicio2:08X}: {bloque2.hex()} -> {bloque2_inv.hex()}")
            contador += 1
        else:
            print(f"[HrIn] En 0x{pos:08X} pero no hay bytes suficientes, se omite.")

        i = pos + 1

    return data, contador

def procesar_archivo(ruta_archivo, ruta_salida):
    with open(ruta_archivo, 'rb') as f:
        datos = f.read()

    print(f"\nArchivo: {os.path.basename(ruta_archivo)} ({len(datos)} bytes)")

    datos, c1 = invertir_bloque(datos, "SCCl")
    datos, c2 = invertir_bloque(datos, "SCDl")
    datos, c3 = invertir_hrin(datos)

    with open(ruta_salida, 'wb') as f:
        f.write(datos)

    print(f"-> SCCl: {c1} | SCDl: {c2} | HrIn: {c3} | Guardado en: {os.path.basename(ruta_salida)}")
    return c1, c2, c3

def main():
    os.makedirs(CARPETA_ENTRADA, exist_ok=True)
    os.makedirs(CARPETA_SALIDA, exist_ok=True)

    archivos = [a for a in os.listdir(CARPETA_ENTRADA) if a.lower().endswith(".big")]

    if not archivos:
        print(f"No hay archivos .BIG en la carpeta 'entrada'.")
        print(f"Pon tus .BIG en: {CARPETA_ENTRADA}")
        return

    total_sccl = total_scdl = total_hrin = 0

    for archivo in archivos:
        ruta_in = os.path.join(CARPETA_ENTRADA, archivo)
        nombre, ext = os.path.splitext(archivo)
        ruta_out = os.path.join(CARPETA_SALIDA, f"{nombre}_prueba{ext}")
        c1, c2, c3 = procesar_archivo(ruta_in, ruta_out)
        total_sccl += c1
        total_scdl += c2
        total_hrin += c3

    print(f"\nListo!")
    print(f"Total SCCl: {total_sccl}")
    print(f"Total SCDl: {total_scdl}")
    print(f"Total HrIn: {total_hrin}")

if __name__ == "__main__":
    main()