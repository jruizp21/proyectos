# config.py - Configuracion del clasificador de fotos

CARPETA_ENTRADA = r"D:\canon\Nuevas"
CARPETA_SALIDA  = r"D:\canon\Clasificadas"
MODO = "copiar"

# Umbral de similitud coseno. Con ViT-L-14 valores tipicos:
#   0.20 = clasificacion generosa (casi todo se clasifica)
#   0.23 = equilibrado
#   0.27 = estricto
UMBRAL_SIMILITUD = 0.20

# CATEGORIAS: cada categoria tiene una LISTA de frases en ingles.
# El modelo elige la frase mas parecida a la foto dentro de cada categoria,
# y gana la categoria con mayor puntuacion.
CATEGORIAS = {
    "aves": [
        "a photo of a bird",
        "a parrot, eagle, hummingbird or sparrow",
        "a wild bird in nature",
        "a bird perched on a branch",
        "birds flying in the sky",
    ],
    "paisajes": [
        "a landscape photo",
        "mountains, hills or valleys in nature",
        "a beach, ocean or sea view",
        "a forest, jungle or trees",
        "a sunset or sunrise over nature",
        "a river, lake or waterfall",
        "a wide open field or countryside",
    ],
    "personas": [
        "a photo of a person",
        "a portrait of a human face",
        "a group of people together",
        "a selfie or close-up of a person",
        "people at an outdoor location",
        "a man or woman smiling",
    ],
    "mascotas": [
        "a photo of a dog",
        "a photo of a cat",
        "a domestic pet animal",
        "a puppy or kitten",
        "a rabbit, hamster or guinea pig",
        "a pet playing or resting at home",
    ],
    "comida": [
        "a photo of food",
        "a plate of cooked meal",
        "fruits and vegetables",
        "a dessert, cake or sweet",
        "a restaurant dish or homemade food",
        "a drink, coffee or juice",
    ],
    "documentos": [
        "a photo of a document with text",
        "a receipt, invoice or form",
        "a page of a book or notebook",
        "a screenshot of text on screen",
        "a whiteboard with writing",
        "printed paper or handwritten notes",
    ],
    "arquitectura": [
        "a photo of a building",
        "a house, apartment or urban structure",
        "a church, museum or historic building",
        "an interior room, hallway or office",
        "a bridge, tower or skyscraper",
        "a street or city view",
    ],
    "vehiculos": [
        "a photo of a car",
        "a motorcycle, bicycle or scooter",
        "a bus, truck or van",
        "an airplane or helicopter",
        "a boat or ship",
        "a vehicle on the road",
    ],
    "plantas": [
        "a photo of a flower",
        "a plant, bush or tree",
        "a garden or greenhouse",
        "leaves, grass or moss",
        "a tropical plant or cactus",
        "botanical nature close-up",
    ],
    "eventos": [
        "a photo of a party or celebration",
        "a birthday, wedding or graduation",
        "a concert, festival or show",
        "people gathered at an event",
        "a sports game or competition",
        "fireworks or decorations at an event",
    ],
}