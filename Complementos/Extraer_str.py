#Este script sirve para extraer los .str del script Extraer_big.py y dejarlos de manera individual organizados en carpetas
#Es útil para escuchar todos los .str con foobar ya que los .str que extrae el Extraer_big.py contienen mas .str
from pathlib import Path

# ========== CONFIG FIJA ==========
INPUT_DIR = r"C:\Users\ZARF\Documents\CARBONO_GAME_CUBE\most_wanted_ori_esp\SPEECH\EXTRACT"# <-- Carpeta con los.str
OUTPUT_DIR = r"C:\Users\ZARF\Documents\CARBONO_GAME_CUBE\most_wanted_ori_esp\SPEECH\STR_EXTRACT"# <-- Carpeta para guardar los .srt individuales

# Lista de headers. Agrega aquí más si salen
HEADERS = [
    b'\x53\x43\x48\x6C\x24\x00\x00\x00\x50\x54',
    b'\x53\x43\x48\x6C\x20\x00\x00\x00\x50\x54', # SCHl$...PT
    b'\x53\x43\x48\x6C\x28\x00\x00\x00\x50\x54' # SCHl(...PT
]

def extract_audios_from_str(str_path: Path, output_base: Path):
    with open(str_path, 'rb') as f:
        data = f.read()

    folder_name = str_path.stem # 0689
    output_folder = output_base / folder_name
    output_folder.mkdir(parents=True, exist_ok=True)

    # 1. Buscar todas las posiciones de todos los headers
    header_positions = []
    for header in HEADERS:
        start = 0
        while True:
            pos = data.find(header, start)
            if pos == -1:
                break
            header_positions.append(pos)
            start = pos + 1 # seguir buscando

    if not header_positions:
        print(f"[VACIO] {str_path.name} - No se encontraron headers")
        return

    # 2. Ordenar posiciones y quitar duplicados
    header_positions = sorted(list(set(header_positions)))
    print(f"[INFO] {str_path.name} - Encontrados {len(header_positions)} audios")

    # 3. Cortar de header[i] hasta header[i+1]
    audios_guardados = 0
    for i, start_pos in enumerate(header_positions):
        if i + 1 < len(header_positions):
            end_pos = header_positions[i + 1]
        else:
            end_pos = len(data) # ultimo audio va hasta el final

        audio_data = data[start_pos:end_pos]

        # Nombre 0000.str, 0001.str...
        audio_filename = f"{audios_guardados:04d}.str"
        audio_path = output_folder / audio_filename

        with open(audio_path, 'wb') as f:
            f.write(audio_data)

        print(f" [EXTRAIDO] {audio_filename} | Offset: {start_pos:08X} - {end_pos:08X} | Tamaño: {len(audio_data)} bytes")
        audios_guardados += 1

def main():
    input_dir = Path(INPUT_DIR)
    output_dir = Path(OUTPUT_DIR)
    str_files = list(input_dir.glob("*.str"))

    print(f"Procesando {len(str_files)} archivos.str")
    print(f"Salida: {OUTPUT_DIR}\n")

    for str_file in str_files:
        extract_audios_from_str(str_file, output_dir)

    print("\nTerminado. Revisa la carpeta de salida.")

if __name__ == "__main__":
    main()