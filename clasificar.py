"""
clasificar.py - Clasificador de fotos con CLIP
Usa multiples descripciones por categoria y vota por mayoria.
"""

import sys
import shutil
import argparse
import numpy as np
from pathlib import Path
from datetime import datetime

try:
    from config import CARPETA_ENTRADA, CARPETA_SALIDA, CATEGORIAS, UMBRAL_SIMILITUD, MODO
except ImportError:
    print("[ERROR] No se encontro config.py en la misma carpeta.")
    sys.exit(1)


def cargar_modelo():
    try:
        import torch
    except ImportError:
        print("[ERROR] PyTorch no instalado.")
        sys.exit(1)

    from PIL import Image as PILImage
    dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[INFO] Dispositivo: {dispositivo.upper()}", end="")
    if dispositivo == "cuda":
        print(f" ({torch.cuda.get_device_name(0)})")
    else:
        print()

    # Intentar cargar el mejor modelo disponible
    modelos_a_probar = [
        ("ViT-L-14", "openai"),        # El mejor, mas preciso
        ("ViT-B-16", "openai"),        # Bueno y rapido
        ("ViT-B-32", "openai"),        # Fallback
        ("ViT-B-32", "laion400m_e32"), # Lo que teniamos antes
    ]

    try:
        import open_clip
        for modelo, pretrained in modelos_a_probar:
            try:
                print(f"[INFO] Intentando cargar {modelo} ({pretrained})...")
                model, _, preprocess = open_clip.create_model_and_transforms(
                    modelo, pretrained=pretrained, device=dispositivo
                )
                tokenizer = open_clip.get_tokenizer(modelo)
                model.eval()
                print(f"[INFO] Modelo cargado: {modelo} / {pretrained}\n")
                return model, preprocess, dispositivo, tokenizer, PILImage
            except Exception as e:
                print(f"         No disponible: {e}")
                continue

        print("[ERROR] No se pudo cargar ningun modelo de open_clip.")
        sys.exit(1)

    except ImportError:
        print("[ERROR] open-clip-torch no instalado. Ejecuta: pip install open-clip-torch")
        sys.exit(1)


def clasificar_imagen(ruta, model, preprocess, dispositivo, tokenizer, Image):
    """
    Para cada categoria, promedia la similitud coseno de TODAS sus frases.
    Gana la categoria con mayor similitud promedio.
    """
    import torch

    nombres = list(CATEGORIAS.keys())
    grupos_frases = list(CATEGORIAS.values())  # Cada valor es una lista de frases

    try:
        img = preprocess(Image.open(ruta).convert("RGB")).unsqueeze(0).to(dispositivo)

        with torch.no_grad():
            img_f = model.encode_image(img)
            img_f = img_f / img_f.norm(dim=-1, keepdim=True)

            similitudes_por_cat = []
            for frases in grupos_frases:
                if isinstance(frases, str):
                    frases = [frases]
                tokens = tokenizer(frases).to(dispositivo)
                txt_f = model.encode_text(tokens)
                txt_f = txt_f / txt_f.norm(dim=-1, keepdim=True)
                sims = (img_f @ txt_f.T).cpu().numpy()[0]
                similitudes_por_cat.append(float(np.max(sims)))  # Mejor frase de la categoria

        mejor_idx = int(np.argmax(similitudes_por_cat))
        return nombres[mejor_idx], float(similitudes_por_cat[mejor_idx]), similitudes_por_cat

    except Exception as e:
        print(f"(error: {e})", end=" ")
        return None, -1.0, []


def procesar_carpeta(modo_operacion=None):
    if modo_operacion is None:
        modo_operacion = MODO

    entrada = Path(CARPETA_ENTRADA)
    salida = Path(CARPETA_SALIDA)

    if not entrada.exists():
        print(f"[ERROR] Carpeta no existe: {entrada}")
        sys.exit(1)

    extensiones = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff", ".tif", ".heic"}
    imagenes = [f for f in entrada.iterdir() if f.suffix.lower() in extensiones]

    if not imagenes:
        print(f"[INFO] No hay imagenes en: {entrada}")
        return

    print(f"[INFO] {len(imagenes)} imagenes | Modo: {'COPIAR' if modo_operacion == 'copiar' else 'MOVER'} | Umbral: {UMBRAL_SIMILITUD}")
    print("-" * 70)

    model, preprocess, dispositivo, tokenizer, Image = cargar_modelo()

    for nombre in list(CATEGORIAS.keys()) + ["sin_clasificar"]:
        (salida / nombre).mkdir(parents=True, exist_ok=True)

    resultados = []
    errores = []

    for i, ruta in enumerate(imagenes, 1):
        print(f"[{i:3}/{len(imagenes)}] {ruta.name[:42]:<42} ", end="", flush=True)

        categoria, similitud, todas = clasificar_imagen(
            ruta, model, preprocess, dispositivo, tokenizer, Image
        )

        if categoria is None:
            print("ERROR")
            errores.append(ruta.name)
            continue

        etiqueta = categoria if similitud >= UMBRAL_SIMILITUD else "sin_clasificar"
        destino = salida / etiqueta / ruta.name

        if destino.exists():
            ts = datetime.now().strftime("%H%M%S")
            destino = salida / etiqueta / f"{ruta.stem}_{ts}{ruta.suffix}"

        try:
            if modo_operacion == "copiar":
                shutil.copy2(ruta, destino)
            else:
                shutil.move(str(ruta), destino)
            print(f"-> {etiqueta:<20} (cos={similitud:.3f})")
            resultados.append((ruta.name, etiqueta, similitud))
        except Exception as e:
            print(f"ERROR mover: {e}")
            errores.append(ruta.name)

    print("\n" + "-" * 70)
    conteos = {}
    for _, cat, _ in resultados:
        conteos[cat] = conteos.get(cat, 0) + 1
    for cat, n in sorted(conteos.items(), key=lambda x: -x[1]):
        print(f"  {cat:<28} {n:>4}")
    print(f"\n  Total: {len(resultados)}  |  Salida: {salida.resolve()}")
    print("-" * 70)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--modo", choices=["mover", "copiar"])
    parser.add_argument("--entrada")
    parser.add_argument("--salida")
    args = parser.parse_args()
    if args.entrada:
        import config; config.CARPETA_ENTRADA = args.entrada
    if args.salida:
        import config; config.CARPETA_SALIDA = args.salida
    procesar_carpeta(modo_operacion=args.modo)


if __name__ == "__main__":
    main()