import os, time, sys, random
from colorama import Fore, Style, init

def animacionCarga(texto, textoTerminado, tiempo):
    longitud = random.randint(1,100)
    for i in range(longitud + 1):
        os.system("cls")
        print(texto)
        print("█"*i+"-"*(longitud-i)+str(i*100//longitud)+"%")
        time.sleep(tiempo)

    print(textoTerminado)
    time.sleep(1)

def animacionPuntitos(texto):
    for i in range(3): 
        for j in range(1,4):
            print(texto+"."*j) 
            time.sleep(0.5) 
            os.system("cls")

def animacionRadar(texto, repeticiones):
    for r in range(repeticiones):
        # Ida: el puntito se mueve a la derecha
        for i in range(20):
            os.system("cls")
            print(texto)
            print("[" + " " * i + "O" + " " * (19 - i) + "] Buscando...")
            time.sleep(0.05)
        # Vuelta: el puntito vuelve a la izquierda
        for i in range(19, -1, -1):
            os.system("cls")
            print(texto)
            print("[" + " " * i + "O" + " " * (19 - i) + "] Buscando...")
            time.sleep(0.05)

# Para usarlo: animacionRadar("ESCANEANDO ÁREA", 2)
def animacionGiro(segundos):
    # Los 4 estados del palito girando
    iconos = ["|", "/", "-", "\\"]
    
    # Calculamos cuántas veces girar (aprox)
    for i in range(segundos * 4):
        os.system("cls")
        # Usamos el resto (%) para ir saltando entre los 4 iconos
        simbolo = iconos[i % 4]
        print("Conectando con el servidor " + simbolo)
        time.sleep(0.25)
    
    print("¡Conexión establecida!")

# Para usarlo: animacionGiro(5) 

def animacionFlecha(pasos, destino):
    camino = ""
    for i in range(pasos):
        os.system("cls")
        camino += ">"
        print("Enviando paquete de datos...")
        print(camino)
        # Agregamos un efecto de "espacios" para que se vea el destino
        print(" " * i + destino) 
        time.sleep(0.3)
    
    print("\n¡Paquete entregado!")

# Para usarlo: animacionFlecha(15, "Buenos Aires")

LOGO_QUINI = """
  ██████╗ ██╗   ██╗██╗███╗   ██╗██╗     ██████╗ 
  ██╔══██╗██║   ██║██║████╗  ██║██║    ██╔════╝ 
  ██║  ██║██║   ██║██║██╔██╗ ██║██║    ███████╗ 
  ██║  ██║██║   ██║██║██║╚██╗██║██║    ██╔═══██╗
  ╚██████╔╝╚██████╔╝██║██║ ╚████║██║    ╚██████╔╝
   ╚═══▀▀═╝  ╚═════╝ ╚═╝╚═╝  ╚═══╝╚═╝     ╚═════╝ 
"""

def limpiar_pantalla():
    """Limpia la terminal según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def ocultar_cursor():
    """Oculta el cursor para que la animación se vea limpia."""
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

def mostrar_cursor():
    """Restaura el cursor al finalizar."""
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

def animacion_bolillero(duracion_segundos=2.5):
    """Simula el giro de bolillas en pantalla antes del inicio."""
    fin = time.time() + duracion_segundos
    simbolos = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    i = 0
    
    while time.time() < fin:
        limpiar_pantalla()
        num1 = f"{random.randint(0, 45):02d}"
        num2 = f"{random.randint(0, 45):02d}"
        num3 = f"{random.randint(0, 45):02d}"
        num4 = f"{random.randint(0, 45):02d}"
        num5 = f"{random.randint(0, 45):02d}"
        num6 = f"{random.randint(0, 45):02d}"
        
        spinner = simbolos[i % len(simbolos)]
        print(f"\n\n\t{spinner} MEZCLANDO BOLILLAS {spinner}\n")
        print(f"\t [ {num1} ]  [ {num2} ]  [ {num3} ]  [ {num4} ]  [ {num5} ]  [ {num6} ]")
        
        time.sleep(0.08)
        i += 1

def animacion_cartel():
    """Muestra el logo de Quini 6 línea por línea y luego parpadea."""
    limpiar_pantalla()
    
    # Aparición progresiva
    for linea in LOGO_QUINI.split("\n"):
        print(linea)
        time.sleep(0.05)
        
    time.sleep(0.3)
    
    # Destello de borde
    borde = "★ " * 28
    
    for _ in range(3):
        limpiar_pantalla()
        print(borde)
        print(LOGO_QUINI)
        print(borde)
        time.sleep(0.2)
        
        limpiar_pantalla()
        print(f"\n{LOGO_QUINI}\n")
        time.sleep(0.2)
        
    limpiar_pantalla()
    print(borde)
    print(LOGO_QUINI)
    print(borde)

def quini_bienvenida(texto):
    """Escribe el mensaje con efecto de tipeado en la terminal."""
    print("\n\t", end="")
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(0.03)
    print("\n")

def animacion_quini():
    """Función principal que coordina toda la bienvenida."""
    try:
        ocultar_cursor()
        animacion_bolillero(duracion_segundos=2.0)
        animacion_cartel()
        quini_bienvenida("¡BIENVENIDO AL SISTEMA DEL QUINI 6! ¡MUCHA SUERTE!")
        time.sleep(1)
    finally:
        mostrar_cursor()

LOGO_RULETA = """
  ██████╗ ██╗   ██╗██╗     ███████╗████████╗ █████╗ 
  ██╔══██╗██║   ██║██║     ██╔════╝╚══██╔══╝██╔══██╗
  ██████╔╝██║   ██║██║     █████╗     ██║   ███████║
  ██╔══██╗██║   ██║██║     ██╔══╝     ██║   ██╔══██║
  ██║  ██║╚██████╔╝███████╗███████╗   ██║   ██║  ██║
  ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚══════╝   ╚═╝   ╚═╝  ╚═╝
"""
def animacion_ruleta_girando(duracion_segundos=2.5):
    """Simula la ruleta girando en pantalla sin mostrar ningún número."""
    marcos_ruleta = [
        "( O       )",
        "(   O     )",
        "(     O   )",
        "(       O )",
        "(     O   )",
        "(   O     )"
    ]
    
    posicion = 0
    delai = 0.04
    tiempo_fin = time.time() + duracion_segundos

    while time.time() < tiempo_fin or delai < 0.18:
        limpiar_pantalla()
        
        anim_bolita = marcos_ruleta[posicion % len(marcos_ruleta)]
        
        print("\n\n")
        print("\t    =====================================")
        print(f"\t         GIRANDO LA RULETA... {anim_bolita}")
        print("\t    =====================================")

        # Desacelera progresivamente hacia el final
        if time.time() >= tiempo_fin:
            delai *= 1.25

        time.sleep(delai)
        posicion += 1

def ruleta_cartel():
    """Muestra el logo de la Ruleta línea por línea y con un marco decorativo."""
    limpiar_pantalla()
    
    for linea in LOGO_RULETA.split("\n"):
        print(linea)
        time.sleep(0.04)
        
    time.sleep(0.2)
    
    borde = "♦ ♠ ♣ ♥ " * 7
    
    for _ in range(2):
        limpiar_pantalla()
        print(borde)
        print(LOGO_RULETA)
        print(borde)
        time.sleep(0.25)
        
        limpiar_pantalla()
        print(f"\n{LOGO_RULETA}\n")
        time.sleep(0.25)
        
    limpiar_pantalla()
    print(borde)
    print(LOGO_RULETA)
    print(borde)

def ruleta_bienvenida(texto):
    """Escribe el mensaje con efecto de tipeado."""
    print("\n\t", end="")
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(0.03)
    print("\n")

def animacion_ruleta():
    """Coordinador principal de la animación."""
    try:
        ocultar_cursor()
        animacion_ruleta_girando(duracion_segundos=2.2)
        ruleta_cartel()
        ruleta_bienvenida("HAGAN SUS APUESTAS... ¡BIENVENIDO A LA RULETA!")
        time.sleep(1)
    finally:
        mostrar_cursor()

LOGO_BLACKJACK = """
  ██████╗ ██╗      █████╗  ██████╗██╗  ██╗██████╗ █████╗  ██████╗██╗  ██╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝╚═██╔══╝██╔══██╗██╔════╝██║ ██╔╝
  ██████╔╝██║     ███████║██║     █████═╝   ██║   ███████║██║     █████═╝ 
  ██╔══██╗██║     ██╔══██║██║     ██  ██╗   ██║   ██╔══██║██║     ██  ██╗ 
  ██████╔╝███████╗██║  ██║╚██████╗██║  ██╗████╔╝  ██║  ██║╚██████╗██║  ██╗
  ╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═══╝   ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝
"""
def animacion_repartiendo_cartas(duracion_segundos=2.5):
    """Simula el mezclar del mazo y el reparto de cartas tapadas."""
    marcos_mazo = ["/ [ 🂠 ]", "- [ 🂠 ]", "\\ [ 🂠 ]", "| [ 🂠 ]"]
    
    # Animación 1: Mezclando el mazo
    fin_mezcla = time.time() + 1.2
    i = 0
    while time.time() < fin_mezcla:
        limpiar_pantalla()
        spinner = marcos_mazo[i % len(marcos_mazo)]
        print("\n\n")
        print("\t    =====================================")
        print(f"\t          MEZCLANDO EL MAZO... {spinner}")
        print("\t    =====================================")
        time.sleep(0.1)
        i += 1

    # Animación 2: Repartiendo cartas ocultas
    limpiar_pantalla()
    print("\n\n\t    =====================================")
    print("\t            REPARTIENDO CARTAS...")
    print("\t    =====================================\n")
    
    # Dibujo progresivo de cartas bocabajo
    carta_grafico = [
        "┌─────────┐",
        "│░░░░░░░░░│",
        "│░░░░░░░░░│",
        "│░░░░░░░░░│",
        "└─────────┘"
    ]
    
    for paso in range(1, 6):
        limpiar_pantalla()
        print("\n\n\t    =====================================")
        print("\t            REPARTIENDO CARTAS...")
        print("\t    =====================================\n")
        
        # Muestra 2 cartas apareciendo de a poco en pantalla
        for linea in carta_grafico[:paso]:
            print(f"\t\t {linea}   {linea}")
            
        time.sleep(0.15)
        
    time.sleep(0.4)

def blackjack_cartel():
    """Muestra el logo de Blackjack línea por línea y luego parpadea."""
    limpiar_pantalla()
    
    for linea in LOGO_BLACKJACK.split("\n"):
        print(linea)
        time.sleep(0.04)
        
    time.sleep(0.2)
    
    borde = "♠ ♣ ♥ ♦ " * 10
    
    for _ in range(2):
        limpiar_pantalla()
        print(borde)
        print(LOGO_BLACKJACK)
        print(borde)
        time.sleep(0.25)
        
        limpiar_pantalla()
        print(f"\n{LOGO_BLACKJACK}\n")
        time.sleep(0.25)
        
    limpiar_pantalla()
    print(borde)
    print(LOGO_BLACKJACK)
    print(borde)

def blackjack_bienvenida(texto):
    """Escribe el mensaje con efecto de tipeado."""
    print("\n\t", end="")
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(0.03)
    print("\n")

def animacion_blackjack():
    """Coordinador principal de la animación."""
    try:
        ocultar_cursor()
        animacion_repartiendo_cartas()
        blackjack_cartel()
        blackjack_bienvenida("¡DESAFÍA AL DEALER! BIENVENIDO A LA MESA DE BLACKJACK.")
        time.sleep(1)
    finally:
        mostrar_cursor()