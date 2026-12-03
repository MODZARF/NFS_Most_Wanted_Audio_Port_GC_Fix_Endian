import os

# ======================================
# CONFIG - Solo edita esto
# ======================================
RUTA_CARPETA_STR = r"C:\Users\ZARF\Documents\CARBONO_GAME_CUBE\pruebas_big\extract_prueba" # <-- Carpeta con los.str
RUTA_BIG_SALIDA = r"C:\Users\ZARF\Documents\CARBONO_GAME_CUBE\pruebas_big\sonidos_nuevo.big" # <-- Aquí se guardará el .big
RUTA_LOG_SALIDA = r"C:\Users\ZARF\Documents\CARBONO_GAME_CUBE\pruebas_big\\offsets_nuevo.txt" # <-- Aquí se guardará el log de offsets
# ======================================

def armar_big(carpeta_str, ruta_salida_big, ruta_salida_log):
    print(f"[1/4] Buscando archivos .str en: {carpeta_str}")

    # Ordenamos alfabéticamente para que el orden sea el mismo siempre
    lista_str = sorted([f for f in os.listdir(carpeta_str) if f.lower().endswith(".str")])

    if not lista_str:
        print("Error: No se encontraron archivos .str en la carpeta")
        return

    print(f"    Encontrados: {len(lista_str)} archivos")
    print(f"[2/4] Creando .big y calculando offsets...")

    offset_actual = 0
    total_bytes = 0
    log_lineas = []
    log_lineas.append(f"{'Nombre':<40} {'Offset':<12} {'Tamaño':<12}")

    with open(ruta_salida_big, "wb") as f_salida:
        for i, nombre in enumerate(lista_str):
            ruta_str = os.path.join(carpeta_str, nombre)
            tamano = os.path.getsize(ruta_str)
            
            # Guardar el offset ANTES de escribir
            offset_inicio = offset_actual

            # Escribir el archivo
            with open(ruta_str, "rb") as f_entrada:
                f_salida.write(f_entrada.read())
            
            # Actualizar offset para el siguiente
            offset_actual += tamano
            total_bytes += tamano

            # Guardar línea para el log
            log_lineas.append(f"{nombre:<40} {offset_inicio:<12} {tamano:<12}")

            if (i + 1) % 50 == 0:
                print(f"    Pegados: {i+1}/{len(lista_str)} | Offset: {offset_actual}")

    print(f"[3/4] Guardando log de offsets en: {ruta_salida_log}")
    with open(ruta_salida_log, "w", encoding="utf-8") as f_log:
        f_log.write("\n".join(log_lineas))

    print(f"[4/4] Terminado!")
    print(f"========== RESUMEN ==========")
    print(f"Archivo .big creado: {ruta_salida_big}")
    print(f"Log de offsets: {ruta_salida_log}")
    print(f"Total de archivos: {len(lista_str)}")
    print(f"Tamaño total: {total_bytes} bytes / {total_bytes / 1024 / 1024:.2f} MB")
    print(f"=============================")
    print(f"\nHecho por ZARF")

if __name__ == "__main__":
    armar_big(RUTA_CARPETA_STR, RUTA_BIG_SALIDA, RUTA_LOG_SALIDA)