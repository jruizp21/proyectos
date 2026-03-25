# Clasificador de Fotos con IA (CLIP)
Organiza automáticamente tus fotos en carpetas según su contenido.
Funciona 100% local en tu computador, sin internet ni nube.

---

## Archivos incluidos

| Archivo          | Qué hace                                      |
|------------------|-----------------------------------------------|
| `instalar.bat`   | Instala Python y las librerías necesarias      |
| `config.py`      | Configura carpetas, categorías y opciones      |
| `clasificar.py`  | El script principal de clasificación           |
| `clasificar.bat` | Doble clic para ejecutar fácilmente            |

---

## Instalación (solo la primera vez)

1. Asegúrate de tener **Python 3.9+** instalado  
   → https://www.python.org/downloads/  
   → Durante la instalación, marca **"Add Python to PATH"**

2. Doble clic en **`instalar.bat`**  
   (Descarga PyTorch y CLIP, puede tardar 5-10 minutos)

---

## Uso

### Opción 1 — Doble clic (fácil)
1. Edita `config.py` con tus carpetas
2. Doble clic en `clasificar.bat`

### Opción 2 — Línea de comandos
```
python clasificar.py
python clasificar.py --modo copiar
python clasificar.py --entrada D:\MisDescargas --salida D:\Organizadas
```

---

## Configuración (config.py)

```python
CARPETA_ENTRADA = r"D:\canon\Nuevas"       # Fotos a clasificar
CARPETA_SALIDA  = r"D:\canon\Clasificadas" # Dónde guardar el resultado
MODO = "copiar"   # "copiar" deja originales intactos / "mover" los mueve
UMBRAL_CONFIANZA = 0.45  # 0.0-1.0, qué tan seguro debe estar el modelo
```

### Agregar o quitar categorías
En `config.py`, edita el diccionario `CATEGORIAS`:
```python
CATEGORIAS = {
    "aves":     "a photo of a bird or flying animal",
    "paisajes": "a landscape photo with mountains or nature",
    # Agrega las tuyas aquí...
}
```
**Nota:** Las descripciones deben estar en inglés para que CLIP funcione bien.

---

## Resultado
Las fotos se organizan así:
```
D:\Fotos\Clasificadas\
    aves\
        pajaro1.jpg
        tucan.jpg
    paisajes\
        montana.jpg
    personas\
        familia.jpg
    sin_clasificar\
        imagen_confusa.jpg   ← baja confianza
```

---

## Velocidad estimada (GTX 1050 laptop)
- Con GPU (CUDA): ~2-5 fotos por segundo
- Con CPU: ~0.3-1 foto por segundo

---

## Solución de problemas

**"No se encontró config.py"**  
→ Asegúrate de ejecutar desde la carpeta del proyecto.

**"CUDA no disponible"**  
→ El script funciona igual en CPU, solo más lento. Para activar CUDA verifica que tengas los drivers NVIDIA actualizados.

**Imágenes en "sin_clasificar"**  
→ Baja el `UMBRAL_CONFIANZA` en config.py (ej: de 0.45 a 0.30) o mejora la descripción de la categoría en inglés.

**Error al instalar CLIP**  
→ Asegúrate de tener `git` instalado: https://git-scm.com/download/win
