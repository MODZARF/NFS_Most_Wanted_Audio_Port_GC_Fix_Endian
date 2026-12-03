import os
import subprocess
import sys


CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))

PIPELINE = [
    ("1/4 - Invirtiendo endianes del .BIG", "invertir_endianes_big.py"),
    ("2/4 - Extrayendo IDX en PARTES", "extraer_idx.py"),
    ("3/4 - Invirtiendo endianes de PARTES", "invertir_endianes_partes.py"),
    ("4/4 - Generando IDX nuevo", "generar_idx.py"),
]

def main():
    print("=" * 60)
    print("  PIPELINE NFSMW PS2 -> GAMECUBE")
    print("  Administrador automático")
    print("=" * 60)
    print()

    for titulo, nombre_script in PIPELINE:
        ruta_script = os.path.join(CARPETA_BASE, nombre_script)

        print("\n" + "-" * 60)
        print(f"  {titulo}")
        print(f"  Ejecutando: {nombre_script}")
        print("-" * 60)

        if not os.path.exists(ruta_script):
            print(f"\n[ERROR] No se encontró el script: {nombre_script}")
            print(f"Buscado en: {ruta_script}")
            print("\nVerifica que los 4 scripts estén en la misma carpeta que este administrador.")
            input("\nPresiona Enter para cerrar...")
            return

        # Ejecuta el script con el mismo Python que está corriendo este administrador
        resultado = subprocess.run([sys.executable, ruta_script])

        if resultado.returncode != 0:
            print(f"\n[ERROR] El script {nombre_script} terminó con error (código {resultado.returncode}).")
            print("Se detiene el pipeline para que revises qué pasó.")
            input("\nPresiona Enter para cerrar...")
            return

        print(f"\n[OK] {nombre_script} terminó correctamente.")

    print("\n" + "=" * 60)
    print("  ¡ÉXITO! Hecho por ZARF :)")
    print("  Revisa la carpeta 'salida' con tu .BIG y .IDX ya convertidos.")
    print("=" * 60)

    input("\nPresiona Enter para cerrar...")

if __name__ == "__main__":
    main()