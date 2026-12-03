from pathlib import Path

# ========== CONFIGURACIÓN ==========
# El script usa la carpeta "PARTES" al lado del .py

CARPETA_BASE = Path(__file__).resolve().parent
CARPETA_PARTES = CARPETA_BASE / "PARTES"
# ====================================

def invertir_rango(data: bytearray, start: int, end_exclusivo: int, nombre: str):
    tamano = end_exclusivo - start
    if tamano <= 0:
        print(f"  [ERROR] {nombre} Rango vacío {start:04X}-{end_exclusivo:04X}")
        return 0
    if tamano % 4 != 0:
        print(f"  [ERROR] {nombre} Rango {tamano} bytes NO es múltiplo de 4 ({start:04X}-{end_exclusivo:04X})")
        return -1

    bloques = tamano // 4
    for i in range(bloques):
        s = start + (i * 4)
        e = s + 4
        orig = bytes(data[s:e])
        data[s:e] = orig[::-1]
        print(f"  [BLOCK] {s:04X}-{e-1:04X} | {orig.hex()} -> {bytes(data[s:e]).hex()}")
    print(f"  [RANGO] Invertidos {bloques} bloques de 4 bytes")
    return bloques

def saltar_todos_los_70(data: bytearray, inicio_salto: int):

    inicio = inicio_salto
    cantidad_70 = 0

    while inicio < len(data) and data[inicio] == 0x70:
        inicio += 1
        cantidad_70 += 1

    if cantidad_70 == 0:
        print(f"[70] No hay 70 en 0x{inicio_salto:04X} (hay {data[inicio_salto:inicio_salto+1].hex()}), se sigue normal")
    else:
        print(f"[70] Encontrados {cantidad_70} x 70 en 0x{inicio_salto:04X}, se saltan todos")
        print(f"[70] Nuevo inicio = 0x{inicio:04X}")

    return inicio

def process_bin(file_path: Path):
    with open(file_path, 'rb') as f:
        data = bytearray(f.read())

    print(f"\n========== {file_path.name} ({len(data)} bytes) ==========")

    # BLOQUES FIJOS
    for start, end in [(0x00, 0x01), (0x02, 0x03), (0x08, 0x09)]:
        orig = bytes(data[start:end+1])
        data[start:end+1] = orig[::-1]
        print(f"  [FIJO] {start:02X}-{end:02X} | {orig.hex()} -> {bytes(data[start:end+1]).hex()}")

    # LEER HEADER
    byte_04 = data[0x04]  # tipo
    byte_05 = data[0x05]  # cantidad
    byte_06 = data[0x06]  # num_ff
    print(f"[HEADER] tipo(0x04)={byte_04:02X} | cantidad(0x05)={byte_05:02X} | num_ff(0x06)={byte_06:02X}")

    if byte_04 == 0x00:
        print("[SKIP] tipo 0x00 -> Solo fijos")
    else:
        mult = {0x01: 3, 0x02: 4, 0x03: 5}.get(byte_04)
        if mult is None:
            print(f"[WARN] tipo inesperado {byte_04:02X}")
        else:
            salto = byte_05 * mult
            inicio_salto = 0x0C + salto
            print(f"[CALC] {byte_05} * {mult} = {salto} | inicio_salto = 0x{inicio_salto:04X}")

            inicio = saltar_todos_los_70(data, inicio_salto)

            if inicio >= len(data):
                print(f"[ERROR] Inicio 0x{inicio:04X} fuera del archivo")
            elif byte_06 == 0x00:
                print("[RANGO] Sin FF, hasta EOF")
                invertir_rango(data, inicio, len(data), file_path.name)
            else:
                # Buscar FF desde el inicio ya corregido
                bloque_ff = b'\xFF' * byte_06
                ff_start = data.find(bloque_ff, inicio)
                if ff_start == -1:
                    print(f"[ERROR] No se encontró bloque de {byte_06} x FF")
                else:
                    limite = ff_start - 1
                    print(f"[FF] Bloque FF en 0x{ff_start:04X} | Límite = 0x{limite:04X}")

                    if inicio > limite:
                        print(f"[FIX] El salto cayó dentro del FF, se toman 8 bytes antes del FF")
                        inicio_real = limite - 8
                        invertir_rango(data, inicio_real, limite, file_path.name)
                    else:
                        invertir_rango(data, inicio, limite, file_path.name)

    # 4. GUARDAR
    with open(file_path, 'wb') as f:
        f.write(data)
    print(f"[GUARDADO] -> {file_path} (sobrescrito)")

def main():
    if not CARPETA_PARTES.exists():
        print(f"No existe la carpeta PARTES en: {CARPETA_PARTES}")
        print(f"Crea la carpeta PARTES y pon ahí tus .bin")
        return

    archivos = sorted(CARPETA_PARTES.rglob("*.bin"))
    print(f"Procesando {len(archivos)} archivos en PARTES (se sobrescribirán)")

    if not archivos:
        print(f"No hay .bin en: {CARPETA_PARTES}")
        return

    for archivo in archivos:
        process_bin(archivo)
    print("\nTerminado. Todos los .bin de PARTES ya quedaron convertidos.")

if __name__ == "__main__":
    main()