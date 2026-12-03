# Este script sólo funciona con .IDX de GameCube
import os
import struct

# ======================================
# CONFIG
# ======================================
#Aquí pon la ruta del archivo .BIG _prueba no el original 
Ruta_big_prueba = r"\salida\COPSPEECH_GE_prueba.BIG"
#Aquí pon la carpeta donde se extraerá los archivos de audio
Ruta_salida = r"carpeta_a_extraer"
# ======================================

def main():
    print(f"[+] Leyendo BIG: {Ruta_big_prueba}")

    # 1. Buscar el IDX con el mismo nombre del BIG
    carpeta_big = os.path.dirname(Ruta_big_prueba)
    nombre_base = os.path.splitext(os.path.basename(Ruta_big_prueba))[0]
    ruta_idx = os.path.join(carpeta_big, nombre_base + ".IDX")

    # También probar .idx en minúscula por si acaso
    if not os.path.exists(ruta_idx):
        ruta_idx_minus = os.path.join(carpeta_big, nombre_base + ".idx")
        if os.path.exists(ruta_idx_minus):
            ruta_idx = ruta_idx_minus

    if not os.path.exists(ruta_idx):
        print("¡error! No existe el idx")
        print(f"Se buscó: {ruta_idx}")
        input("\nPresiona Enter para cerrar...")
        return

    if not os.path.exists(Ruta_big_prueba):
        print("¡error! No existe el .BIG")
        print(f"Se buscó: {Ruta_big_prueba}")
        input("\nPresiona Enter para cerrar...")
        return

    print(f"[+] IDX encontrado: {ruta_idx}")

    with open(ruta_idx, "rb") as f:
        data_idx = f.read()

    with open(Ruta_big_prueba, "rb") as f:
        data_big = f.read()

    print(f"[+] IDX: {len(data_idx)} bytes | BIG: {len(data_big)} bytes")

    # 2. Leer los offsets del IDX
    # Empieza en 100, lee 4 bytes Big Endian, salta 12, repite...

    offsets = []
    pos = 100

    while pos <= 0x2344:
        if pos + 4 > len(data_idx):
            print("¡Error! idx incompatible")
            print(f"El IDX se acabó en 0x{pos:04X}, no se pudo leer el offset.")
            input("\nPresiona Enter para cerrar...")
            return

        offset = struct.unpack(">I", data_idx[pos:pos+4])[0]
        offsets.append(offset)
        print(f"  [OFFSET] IDX 0x{pos:04X} -> BIG 0x{offset:08X}")
        pos += 16  # 4 leídos + 12 de salto

    print(f"[+] Se leyeron {len(offsets)} offsets")

    # 3. Validar que los offsets existan dentro del BIG
    for i, off in enumerate(offsets):
        if off > len(data_big):
            print("¡Error! idx incompatible")
            print(f"El offset {i+1} (0x{off:08X}) está fuera del BIG ({len(data_big)} bytes).")
            input("\nPresiona Enter para cerrar...")
            return

    # Validar que vayan en orden creciente
    for i in range(len(offsets) - 1):
        if offsets[i] >= offsets[i+1]:
            print("¡Error! idx incompatible")
            print(f"Offset {i+1} (0x{offsets[i]:08X}) no es menor que el siguiente (0x{offsets[i+1]:08X}).")
            input("\nPresiona Enter para cerrar...")
            return

    # 4. Extraer cada audio
    os.makedirs(Ruta_salida, exist_ok=True)

    for i, inicio in enumerate(offsets):
        # Si es el último, termina al final del BIG
        # Si no, termina donde empieza el siguiente
        if i == len(offsets) - 1:
            fin = len(data_big)
        else:
            fin = offsets[i+1]

        tamaño = fin - inicio
        nombre_audio = f"audio_{i+1:03d}.str"
        ruta_audio = os.path.join(Ruta_salida, nombre_audio)

        with open(ruta_audio, "wb") as f_out:
            f_out.write(data_big[inicio:fin])

        print(f"[+] {nombre_audio} | 0x{inicio:08X} - 0x{fin:08X} | {tamaño} bytes")

    print(f"\nExtracción exitosa, hecho por ZARF :)")
    print(f"Se extrajeron {len(offsets)} audios en: {Ruta_salida}")
    input("\nPresiona Enter para cerrar...")

if __name__ == "__main__":
    main()