import os
import time
import sys
import random

# ==============================================================================
# LOGOS EN ASCII ART
# ==============================================================================

LOGO_HOLLOW_KNIGHT = """
  ██╗  ██╗ ██████╗ ██╗     ██╗      ██████╗ ██╗    ██╗
  ██║  ██║██╔═══██╗██║     ██║     ██╔═══██╗██║    ██║
  ███████║██║   ██║██║     ██║     ██║   ██║██║ █╗ ██║
  ██╔══██║██║   ██║██║     ██║     ██║   ██║██║███╗██║
  ██║  ██║╚██████╔╝███████╗███████╗╚██████╔╝╚███╔███╔╝
  ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚══════╝ ╚═════╝  ╚══╝╚══╝ 

  ██╗  ██╗███╗   ██╗██╗██████╗ ██╗  ██╗████████╗
  ██║ ██╔╝████╗  ██║██║██╔════╝ ██║  ██║╚══██╔══╝
  █████═╝ ██╔██╗ ██║██║██║  ███╗███████║   ██║   
  ██╔═██╗ ██║╚██╗██║██║██║   ██║██╔══██║   ██║   
  ██║  ██╗██║ ╚████║██║╚██████╔╝██║  ██║   ██║   
  ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝   
"""

LOGO_GOD_OF_WAR = """
  ██████╗  ██████╗ ██████╗      ██████╗ ███████╗
  ██╔════╝ ██╔═══██╗██╔══██╗    ██╔═══██╗██╔════╝
  ██║  ███╗██║   ██║██║  ██║    ██║   ██║█████╗  
  ██║   ██║██║   ██║██║  ██║    ██║   ██║██╔══╝  
  ╚██████╔╝╚██████╔╝██████╔╝    ╚██████╔╝██║     
   ╚═════╝  ╚═════╝ ╚═════╝      ╚═════╝ ╚═╝     

  ██╗    ██╗ █████╗ ██████╗ 
  ██║    ██║██╔══██╗██╔══██╗
  ██║ █╗ ██║███████║██████╔╝
  ██║███╗██║██╔══██║██╔══██╗
  ╚███╔███╔╝██║  ██║██║  ██║
   ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝  ╚═╝
"""

LOGO_GTA = """
  ██████╗ ████████╗██████╗ 
  ██╔════╝╚══██╔══╝██╔══██╗
  ██║  ███╗  ██║   ███████║
  ██║   ██║  ██║   ██╔══██║
  ╚██████╔╝  ██║   ██║  ██║
   ╚═════╝   ╚═╝   ╚═╝  ╚═╝
"""

LOGO_POKEMON = """
  ██████╗ ██████╗ ██╗  ██╗███████╗███╗   ███╗██████╗ ███╗   ██╗
  ██╔══██╗██╔═══██╗██║ ██╔╝██╔════╝████╗ ████║██╔═══██╗████╗  ██║
  ██████╔╝██║   ██║█████═╝ █████╗  ██╔████╔██║██║   ██║██╔██╗ ██║
  ██╔═══╝ ██║   ██║██╔═██╗ ██╔══╝  ██║╚██╔╝██║██║   ██║██║╚██╗██║
  ██║     ╚██████╔╝██║  ██╗███████╗██║ ╚═╝ ██║╚██████╔╝██║ ╚████║
  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝
"""

LOGO_ROBLOX = """
  ██████╗  ██████╗ ██████╗ ██╗      ██████╗ ██╗  ██╗
  ██╔══██╗██╔═══██╗██╔══██╗██║     ██╔═══██╗╚██╗██╔╝
  ██████╔╝██║   ██║██████╔╝██║     ██║   ██║ ╚███╔╝ 
  ██╔══██╗██║   ██║██╔══██╗██║     ██║   ██║ ██╔██╗ 
  ██║  ██║╚██████╔╝██████╔╝███████╗╚██████╔╝██╔╝ ██╗
  ╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═╝
"""

LOGO_MARIO = """
  ███╗   ███╗██████╗ ██████╗ ██╗██████╗ 
  ████╗ ████║██╔══██╗██╔══██╗██║██╔═══██╗
  ██╔████╔██║███████║██████╔╝██║██║   ██║
  ██║╚██╔╝██║██╔══██║██╔══██╗██║██║   ██║
  ██║ ╚═╝ ██║██║  ██║██║  ██║██║╚██████╔╝
  ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝ ╚═════╝ 
"""

# ==============================================================================
# SPRITES ASCII
# ==============================================================================

CABEZA_CABALLERO = """
              ████               ████
             ██████             ██████
            ████  ██           ██  ████
           ████   ██           ██   ████
          ████    ██           ██    ████
         ████    ██             ██    ████
        ████    ██               ██    ████
       ████    ██                 ██    ████
       ████   ██                   ██   ████
        ████ ██                     ██ ████
         ██████                     ██████
        ███████████████████████████████████
       █████████████████████████████████████
      ███████████████████████████████████████
      ███████████████████████████████████████
      ████████   ███████████████   ██████████
      ██████       ███████████       ████████
      ██████       ███████████       ████████
      ████████   ███████████████   ██████████
      ███████████████████████████████████████
       █████████████████████████████████████
        ███████████████████████████████████
          ███████████████████████████████
            ███████████████████████████
"""

EMBLEMA_OMEGA_ASCII = """
               ████████████████
            ██████████████████████
          ████████            ████████
        ██████                    ██████
       ██████                      ██████
      ██████                        ██████
      ██████                        ██████
      ██████                        ██████
       ██████                      ██████
        ████████                ████████
          ██████████        ██████████
        ████████████        ████████████
      ████████████            ████████████
      ██████████                ██████████
"""

AUTO_GTA_ASCII = """
                   ██████████████
               ██████████████████████
           ██████████████████████████████
       ████████████████████████████████████████
      ████████████████████████████████████████████
      ████████████████████████████████████████████
      ████    ████████████████████████    ████████
      ████    ████████████████████████    ████████
        ████████                    ████████
"""

POKEBOLA_ASCII = """
             ███████████████
          █████████████████████
        ████████           ████████
      ████████               ████████
     ████████                 ████████
    ████████                   ████████
    ███████████████████████████████████
    █████████████  █████  █████████████
    ████████████  ███████  ████████████
    █████████████  █████  █████████████
    ███████████████████████████████████
    ████████                   ████████
     ████████                 ████████
      ████████               ████████
        ████████           ████████
          █████████████████████
             ███████████████
"""

ROBLOX_R_SQUARE_ASCII = """
          ██████████████████████████
          ██                      ██
          ██   █████████╗         ██
          ██   ██╔════██╗         ██
          ██   ████████╔╝         ██
          ██   ██╔══██╗           ██
          ██   ██║  ██║           ██
          ██   ╚═╝  ╚═╝           ██
          ██                      ██
          ██████████████████████████
"""

MARIO_EMBLEM_ASCII = """
               ██████████████
             ██████████████████
           ████              ████
          ████  █████  █████  ████
          ████  ████████████  ████
          ████  ██  ████  ██  ████
          ████  ██  ████  ██  ████
          ████  ██        ██  ████
           ████              ████
             ██████████████████
               ██████████████
"""

# ==============================================================================
# FUNCIONES AUXILIARES GLOBALES
# ==============================================================================

def anim_limpiar_pantalla():
    """Limpia la terminal según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def anim_ocultar_cursor():
    """Oculta el cursor para que las animaciones se vean limpias."""
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

def anim_mostrar_cursor():
    """Restaura el cursor al finalizar."""
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

def anim_efecto_tipeado(texto):
    """Escribe el texto recibido carácter por carácter."""
    print("\n\t", end="")
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(0.03)
    print("\n")

# ==============================================================================
# ANIMACIÓN 1: HOLLOW KNIGHT
# ==============================================================================

def hollow_mostrar_cabeza(duracion=2.2):
    lineas = [linea for linea in CABEZA_CABALLERO.split("\n") if linea.strip()]
    for i in range(1, len(lineas) + 1):
        anim_limpiar_pantalla()
        print("\n\t       .  *   .   *   .  *   .   *   .\n")
        for linea in lineas[:i]:
            print(f"\t{linea}")
        time.sleep(0.04)
    time.sleep(0.2)
    
    marcos_niebla = [
        "   .  *   .   *   .  *   .   *   .   *   .",
        "   *   .  *   .   *   .  *   .   *   .  *",
        "   .   *   .  *   .   *  .   *   .   *   ."
    ]
    fin = time.time() + duracion
    i = 0
    while time.time() < fin:
        anim_limpiar_pantalla()
        niebla = marcos_niebla[i % len(marcos_niebla)]
        print(f"\n\t{niebla}\n")
        for linea in lineas:
            print(f"\t{linea}")
        print(f"\n\t{niebla}")
        time.sleep(0.15)
        i += 1

def hollow_mostrar_cartel():
    anim_limpiar_pantalla()
    for linea in LOGO_HOLLOW_KNIGHT.split("\n"):
        print(linea)
        time.sleep(0.03)
    time.sleep(0.2)
    borde = "✧ ✦ " * 14
    for _ in range(2):
        anim_limpiar_pantalla()
        print(borde)
        print(LOGO_HOLLOW_KNIGHT)
        print(borde)
        time.sleep(0.25)
        anim_limpiar_pantalla()
        print(f"\n{LOGO_HOLLOW_KNIGHT}\n")
        time.sleep(0.25)
    anim_limpiar_pantalla()
    print(borde)
    print(LOGO_HOLLOW_KNIGHT)
    print(borde)

def animacion_hollow_knight():
    """Ejecuta la animación de bienvenida de Hollow Knight."""
    try:
        anim_ocultar_cursor()
        hollow_mostrar_cabeza()
        hollow_mostrar_cartel()
        print("\n")
        for linea in CABEZA_CABALLERO.split("\n"):
            print(f"\t{linea}")
        anim_efecto_tipeado("DESCENDE A LAS PROFUNDIDADES... BIENVENIDO A HALLOWNEST.")
        time.sleep(1)
    finally:
        anim_mostrar_cursor()

# ==============================================================================
# ANIMACIÓN 2: GOD OF WAR (ÓMEGA)
# ==============================================================================

def gow_animacion_omega(duracion=2.2):
    lineas = [linea for linea in EMBLEMA_OMEGA_ASCII.split("\n") if linea.strip()]
    fin = time.time() + duracion
    marcos_fuego = [
        "       🔥 ⚡ 🔥 ⚡ 🔥 ⚡ 🔥 ⚡ 🔥",
        "       ⚡ 🔥 ⚡ 🔥 ⚡ 🔥 ⚡ 🔥 ⚡"
    ]
    i = 0
    while time.time() < fin:
        anim_limpiar_pantalla()
        fuego = marcos_fuego[i % len(marcos_fuego)]
        print(f"\n{fuego}\n")
        for linea in lineas:
            print(f"\t{linea}")
        print(f"\n{fuego}")
        time.sleep(0.15)
        i += 1

def gow_mostrar_cartel():
    anim_limpiar_pantalla()
    for linea in LOGO_GOD_OF_WAR.split("\n"):
        print(linea)
        time.sleep(0.03)
    time.sleep(0.2)
    borde = "🪓 ⚡ " * 10
    for _ in range(2):
        anim_limpiar_pantalla()
        print(borde)
        print(LOGO_GOD_OF_WAR)
        print(borde)
        time.sleep(0.25)
        anim_limpiar_pantalla()
        print(f"\n{LOGO_GOD_OF_WAR}\n")
        time.sleep(0.25)
    anim_limpiar_pantalla()
    print(borde)
    print(LOGO_GOD_OF_WAR)
    print(borde)

def animacion_god_of_war():
    """Ejecuta la animación de bienvenida de God of War."""
    try:
        anim_ocultar_cursor()
        gow_animacion_omega()
        gow_mostrar_cartel()
        anim_efecto_tipeado("SABES LO QUE DEBES HACER, BOY... BIENVENIDO A GOD OF WAR.")
        time.sleep(1)
    finally:
        anim_mostrar_cursor()

# ==============================================================================
# ANIMACIÓN 3: GTA
# ==============================================================================

def gta_animacion_auto(duracion=2.2):
    lineas = [linea for linea in AUTO_GTA_ASCII.split("\n") if linea.strip()]
    fin = time.time() + duracion
    estrellas = ["★☆☆☆☆", "██☆☆☆", "████☆", "█████"]
    i = 0
    while time.time() < fin:
        anim_limpiar_pantalla()
        nivel = estrellas[i % len(estrellas)]
        print(f"\n\t      NIVEL DE BÚSQUEDA: [ {nivel} ]\n")
        for linea in lineas:
            print(f"\t{linea}")
        time.sleep(0.15)
        i += 1

def gta_mostrar_cartel():
    anim_limpiar_pantalla()
    for linea in LOGO_GTA.split("\n"):
        print(linea)
        time.sleep(0.04)
    time.sleep(0.2)
    borde = "💲 🚗 " * 8
    for _ in range(2):
        anim_limpiar_pantalla()
        print(borde)
        print(LOGO_GTA)
        print(borde)
        time.sleep(0.25)
        anim_limpiar_pantalla()
        print(f"\n{LOGO_GTA}\n")
        time.sleep(0.25)
    anim_limpiar_pantalla()
    print(borde)
    print(LOGO_GTA)
    print(borde)

def animacion_gta():
    """Ejecuta la animación de bienvenida de Grand Theft Auto."""
    try:
        anim_ocultar_cursor()
        gta_animacion_auto()
        gta_mostrar_cartel()
        anim_efecto_tipeado("AH SHIT, HERE WE GO AGAIN... BIENVENIDO A GTA.")
        time.sleep(1)
    finally:
        anim_mostrar_cursor()

# ==============================================================================
# ANIMACIÓN 4: POKÉMON
# ==============================================================================

def pokemon_animacion_pokebola(duracion=2.2):
    lineas = [linea for linea in POKEBOLA_ASCII.split("\n") if linea.strip()]
    fin = time.time() + duracion
    marcos_vibracion = ["\t", "\t  ", "\t    ", "\t  "]
    i = 0
    while time.time() < fin:
        anim_limpiar_pantalla()
        tab = marcos_vibracion[i % len(marcos_vibracion)]
        print("\n\t         ¡UN POKÉMON SALVAJE HA APARECIDO!\n")
        for linea in lineas:
            print(f"{tab}{linea}")
        time.sleep(0.12)
        i += 1

def pokemon_mostrar_cartel():
    anim_limpiar_pantalla()
    for linea in LOGO_POKEMON.split("\n"):
        print(linea)
        time.sleep(0.03)
    time.sleep(0.2)
    borde = "◓ ◓ " * 15
    for _ in range(2):
        anim_limpiar_pantalla()
        print(borde)
        print(LOGO_POKEMON)
        print(borde)
        time.sleep(0.25)
        anim_limpiar_pantalla()
        print(f"\n{LOGO_POKEMON}\n")
        time.sleep(0.25)
    anim_limpiar_pantalla()
    print(borde)
    print(LOGO_POKEMON)
    print(borde)

def animacion_pokemon():
    """Ejecuta la animación de bienvenida de Pokémon."""
    try:
        anim_ocultar_cursor()
        pokemon_animacion_pokebola()
        pokemon_mostrar_cartel()
        anim_efecto_tipeado("¡ATRAPALOS A TODOS! BIENVENIDO AL MUNDO POKÉMON.")
        time.sleep(1)
    finally:
        anim_mostrar_cursor()

# ==============================================================================
# ANIMACIÓN 5: ROBLOX
# ==============================================================================

def roblox_animacion_r_square(duracion=2.2):
    lineas = [linea for linea in ROBLOX_R_SQUARE_ASCII.split("\n") if linea.strip()]
    fin = time.time() + duracion
    i = 0
    while time.time() < fin:
        anim_limpiar_pantalla()
        print("\n\t           CARGANDO ROBLOX STUDIO...\n")
        for linea in lineas:
            print(f"\t{linea}")
        time.sleep(0.12)
        i += 1

def roblox_mostrar_cartel():
    anim_limpiar_pantalla()
    for linea in LOGO_ROBLOX.split("\n"):
        print(linea)
        time.sleep(0.03)
    time.sleep(0.2)
    borde = "██ ░░ " * 12
    for _ in range(2):
        anim_limpiar_pantalla()
        print(borde)
        print(LOGO_ROBLOX)
        print(borde)
        time.sleep(0.25)
        anim_limpiar_pantalla()
        print(f"\n{LOGO_ROBLOX}\n")
        time.sleep(0.25)
    anim_limpiar_pantalla()
    print(borde)
    print(LOGO_ROBLOX)
    print(borde)

def animacion_roblox():
    """Ejecuta la animación de bienvenida de Roblox."""
    try:
        anim_ocultar_cursor()
        roblox_animacion_r_square()
        roblox_mostrar_cartel()
        anim_efecto_tipeado("POWERING IMAGINATION... BIENVENIDO A ROBLOX.")
        time.sleep(1)
    finally:
        anim_mostrar_cursor()

# ==============================================================================
# ANIMACIÓN 6: MARIO (EMBLEMA M)
# ==============================================================================

def mario_animacion_emblema(duracion=2.2):
    lineas = [linea for linea in MARIO_EMBLEM_ASCII.split("\n") if linea.strip()]
    fin = time.time() + duracion
    posiciones = ["\n\n\n", "\n\n", "\n", "\n\n"]
    i = 0
    while time.time() < fin:
        anim_limpiar_pantalla()
        espacio = posiciones[i % len(posiciones)]
        print(f"{espacio}\t      [ ? ]  [ ? ]  [ ? ]\n")
        for linea in lineas:
            print(f"\t{linea}")
        time.sleep(0.12)
        i += 1

def mario_mostrar_cartel():
    anim_limpiar_pantalla()
    for linea in LOGO_MARIO.split("\n"):
        print(linea)
        time.sleep(0.03)
    time.sleep(0.2)
    borde = "🍄 🪙 " * 10
    for _ in range(2):
        anim_limpiar_pantalla()
        print(borde)
        print(LOGO_MARIO)
        print(borde)
        time.sleep(0.25)
        anim_limpiar_pantalla()
        print(f"\n{LOGO_MARIO}\n")
        time.sleep(0.25)
    anim_limpiar_pantalla()
    print(borde)
    print(LOGO_MARIO)
    print(borde)

def animacion_mario():
    """Ejecuta la animación de bienvenida de Mario."""
    try:
        anim_ocultar_cursor()
        mario_animacion_emblema()
        mario_mostrar_cartel()
        anim_efecto_tipeado("IT'S-A ME, MARIO! ¡BIENVENIDO AL REINO CHAMPIÑÓN!")
        time.sleep(1)
    finally:
        anim_mostrar_cursor()

# ==============================================================================
# MANEJADOR / DISPATCHER DE LA LIBRERÍA
# ==============================================================================

def mostrar_bienvenida(juego):
    """
    Función principal para importar/llamar desde tu programa.
    Opciones válidas: 'hollow', 'gow', 'gta', 'pokemon', 'roblox', 'mario'
    """
    opciones = {
        'hollow': animacion_hollow_knight,
        'gow': animacion_god_of_war,
        'gta': animacion_gta,
        'pokemon': animacion_pokemon,
        'roblox': animacion_roblox,
        'mario': animacion_mario
    }
    
    animacion = opciones.get(juego.lower())
    if animacion:
        animacion()
    else:
        print(f"Error: Animación '{juego}' no encontrada. Opciones válidas: {list(opciones.keys())}")