from pathlib import Path

# ========== CONFIG ==========
# Aquí pon la ruta de los .str extraídos con el script Extraer_big.py
INPUT_DIR = r"C:\Users\ZARF\Documents\CARBONO_GAME_CUBE\py_mw\GITHUB\prueba_megafono"
# ====================================

def swap_u32(data: bytearray, offset: int):
    """Invierte 4 bytes en endian desde offset"""
    if offset + 4 > len(data):
        return
    original = data[offset:offset+4]
    data[offset:offset+4] = original[::-1]

def patch_str_file(file_path: Path):
    with open(file_path, 'rb') as f:
        data = bytearray(f.read())

    modificado = False
    offset = 0

    while True:
        # Solo buscar SCDl, ya no SCCl
        idx_scdl = data.find(b'SCDl', offset)

        # Si no hay ninguno más, salimos
        if idx_scdl == -1:
            break

        print(f" [FOUND] SCDl en {idx_scdl:04X} en {file_path.name}")

        pos_valor = idx_scdl + 4 + 12
        print(f"  [PATCH] Invirtiendo 4 bytes en {pos_valor:04X}")
        swap_u32(data, pos_valor)
        modificado = True

        offset = pos_valor + 4  # seguir buscando después

    if modificado:
        # Sobrescribir el original
        with open(file_path, 'wb') as f:
            f.write(data)
        print(f" [GUARDADO] {file_path.name} modificado")
    else:
        print(f" [SKIP] {file_path.name} no tiene SCDl")

def main():
    input_dir = Path(INPUT_DIR)
    str_files = sorted(input_dir.rglob("*.str"))

    print(f"Procesando {len(str_files)} archivos .str en:")
    print(f"{INPUT_DIR}\n")
    print("ADVERTENCIA: Este script SOBRESCRIBE los archivos originales\n")
    print("-" * 40)

    for str_file in str_files:
        patch_str_file(str_file)

    print("-" * 40)
    print("Terminado con éxito :)")

if __name__ == "__main__":
    main()