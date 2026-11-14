# ***************************************************************
#
# Juego de Pokémon con tienda y misiones.
# ======================================
# Permite al jugador comprar objetos y vidas usando experiencia, 
# completar misiones y guardar/cargar progreso.
#
# Prefesor: "Noah Martín Santander Chavez"
# Alumna: "Mikaela Somma"
# Curso: 2do año
# Fecha: 2026-30-10
#
# ***************************************************************

import os, time, random, colorama
import ModuloAnimacion
import AnimacionesJuego
colorama.init(autoreset=True)

# Variables
deuda = 0
totalVidas = 3
gano = False
inventario = []
OBJETOS_INICIALES = {"Vidas (5 puntos de experiencia)": 5, "Veloz Ball (20 puntos de experiencia)": 20, "Ocaso Ball (30 puntos de experiencia)": 30, "Turno Ball (40 puntos de experiencia)": 40, "Nido Ball (50 puntos de experiencia)": 50}
objetos = OBJETOS_INICIALES.copy()

def comprarObjeto(objeto):
    global deuda,  totalVidas, objetos

    experiencia = verExperiencia()

    if experiencia >= objetos[objeto]:
        deuda = deuda + objetos[objeto]
        if objeto == "Vidas (5 puntos de experiencia)":
            totalVidas = totalVidas + 3
            print(colorama.Fore.GREEN + f"Vida restante: {totalVidas}")
            
            print("Bien! Ya se han cargado las " + colorama.Fore.GREEN + "vidas " + colorama.Fore.WHITE + "compradas.")
            input()

        else:
            inventario.append(objeto)

            objetos.pop(objeto)

            print("Bien! Se ha agregado a su inventario el " + colorama.Fore.YELLOW + "objeto" + colorama.Fore.WHITE + f": {objeto}.")
            input()

    else:
        print("No tiene suficiente "+ colorama.Fore.CYAN + "experiencia" + colorama.Fore.WHITE + " para comprar.")
        input()
        return


def cargarPartida():
    global listaDeMisiones, totalVidas, deuda, inventario, objetos # Creo la variable de forma global para que tengan acceso todas las funciones
    partida = open("misiones.txt", "r", encoding="utf-8") # Abro el archivo en modo lectura
    listaDeMisiones, totalVidas, deuda, inventario, objetos = [eval(linea.strip()) for linea in partida.readlines()]
    partida.close() # Cierro el archivo
    return


def guardarPartida():
    partida = open("misiones.txt", "w", encoding="utf-8") # Abro el archivo en modo escritura
    datos = [str(listaDeMisiones)+"\n", str(totalVidas)+"\n", str(deuda)+"\n", str(inventario)+"\n", str(objetos)+"\n"]
    partida.writelines(datos) # Escribo en el archivo la lista en formato string
    partida.close() # Cierro el archivo
    return


def verificarExperiencia():
    global totalVidas, deuda

    os.system("cls")
    
    if verExperiencia() == 0 and totalVidas == 0:
        print(colorama.Fore.LIGHTRED_EX + "Perdiste...")
        print("Te has quedado sin " + colorama.Fore.GREEN + "vidas" + colorama.Fore.WHITE + " y no tienes " + colorama.Fore.CYAN + "experiencia" + colorama.Fore.WHITE + " para comprar vidas.")

        return False
    
    elif verExperiencia() <= 0:
        print("No puedes comprar objetos en la tienda hasta hacer al menos 1 misión.")

        return False

    elif verExperiencia() >= 5:
        return True


def tienda():
    global totalVidas, deuda, objetos
    experiencia = verExperiencia()
    print("Bienvenido a la tienda!")
    print("Aqui puede cambiar su " + colorama.Fore.CYAN + "experiencia " + colorama.Fore.WHITE + "por " + colorama.Fore.GREEN + "vidas " + colorama.Fore.WHITE + "u" + colorama.Fore.YELLOW + " objetos" + colorama.Fore.WHITE + ".")
    print("")
    
    print(colorama.Fore.CYAN + "Experiencia: " + str(experiencia))
    print(colorama.Fore.GREEN + "Vidas: "+ str(totalVidas))
    print("")
    print(colorama.Fore.LIGHTBLACK_EX + "------------------------------------------------------------")
    cont = 1
    for objeto in objetos:
        print(f"{cont} - {objeto}")
        cont += 1
    print(colorama.Fore.RED + f"{cont} - Salir")

    opcion = input("Seleccione lo que quiere comprar: ")

    if not checkOpcionValida(opcion, cont):
        return False
    if opcion == str(cont):
        return True
    listaObjetos = list(objetos.keys())
    objetoElegido = listaObjetos[int(opcion)- 1]
    comprarObjeto(objetoElegido)
    return 


def vidas(vida):
    global totalVidas

    vida = vida - 1

    if vida == 0:
        print("Se a quedado sin " + colorama.Fore.GREEN + "vidas" + colorama.Fore.WHITE + ". Compre en la tienda " + colorama.Fore.GREEN + "vidas" + colorama.Fore.WHITE + " para poder seguir jugando.")

    return vida

def checkOpcionValida(opcion, cont):
    if not opcion.isdigit() or not (1 <= int(opcion) <= cont):
        return False

    return True


def ganarOk():
    global listaDeMisiones, gano

    for mision in listaDeMisiones:
        if not mision["completa"]:
            return False

    gano = True

    print(colorama.Fore.LIGHTGREEN_EX + "Ganaste! Completaste todas las misiones")

    input()

    return True


def completarMision(mision):
    global listaDeMisiones
    global totalVidas
    global inventario

    os.system("cls")

    for idMisionPreviaRequerida in mision["listaIdMisionesPreviasRequeridas"]:
        for mision1 in listaDeMisiones:
            if mision1["id"] == idMisionPreviaRequerida and not mision1["completa"]:
                print("No es posible realizar esta misión hasta que se complete la misión: " + "\"" + mision1["nombre"] + "\".")

                input()

                return

    if mision["objetoNecesario"] and mision["objetoNecesario"] not in inventario:
        print("Necesitas el " + colorama.Fore.YELLOW + "objeto" + colorama.Fore.WHITE + f": {mision['objetoNecesario']} " + "para completar esta misión. Cómpralo en la tienda.")

        input()

        return

    # Animación de "Jugando..." manteniendo visible el nombre y la descripción de la misión.
    for i in range(3):
        for j in range(1, 4):
            os.system("cls")
            print(colorama.Fore.BLUE + mision["nombre"])
            print(colorama.Fore.LIGHTBLACK_EX + mision["descripcion"] + colorama.Style.RESET_ALL)
            print("")
            print("Jugando" + "." * j)
            
            time.sleep(0.5)

    exitoSimulado = random.randint(1, 100)

    if exitoSimulado <= mision["probabilidadDeExito"]:
        mision["completa"] = True

        print("Misión completada! " + colorama.Fore.LIGHTBLACK_EX + "(enter para salir)" + colorama.Style.RESET_ALL)
        ganarOk()

    else:
        totalVidas = vidas(totalVidas)
        print(f"Vida restante: {totalVidas}")

        print("Misión no completda. Intente de nuevo.")

    input()

    return


def menuElegirMision(destino):
    global listaDeMisiones
    global totalVidas
    global gano

    if gano:
        return True

    os.system("cls")

    misionesDisponiblesMostradas = []

    cont = 1
    for mision in listaDeMisiones:
        if destino == mision["lugar"] and not mision["completa"]:
            print(cont, mision["nombre"])

            misionesDisponiblesMostradas.append(mision)

            cont += 1

    opcionSalir = str(cont)
    print(colorama.Fore.RED + f"{cont} - Salir")

    opcion = input("Seleccione la misión que quiere intentar completar: ")

    if not checkOpcionValida(opcion, cont):
        return False

    if totalVidas == 0 and opcion != str(cont):
        os.system("cls")

        print("No puede seguir completando misiones hasta que no compre " + colorama.Fore.GREEN + "vidas" + colorama.Fore.WHITE + " en la tienda.")

        input()

        return False

    if opcion == str(cont):
            return True
    else: 
        completarMision(misionesDisponiblesMostradas[int(opcion)-1])

    return False


def elegirMision(destino):
    os.system("cls")
    salir = False

    while not salir:
        salir = menuElegirMision(destino)
        os.system("cls")


def menuViaje():
    global listaDeMisiones
    global gano

    if gano:
        return True

    cont = 1
    lugaresRepetidos = []

    os.system("cls")

    for mision in listaDeMisiones:
        if mision["lugar"] not in lugaresRepetidos:
            print(cont, mision["lugar"])
            cont += 1
            lugaresRepetidos.append(mision["lugar"])
    print(colorama.Fore.RED + f"{cont} - Salir")

    opcion = input("Ingrese el lugar donde quiere viajar: ")
    if opcion == str(cont):
        return True

    if not checkOpcionValida(opcion, cont):
        return False

    destino = lugaresRepetidos[int(opcion)-1]
    bucleMenu(menuElegirMision, destino)

    return False

    
def verExperiencia():
    global listaDeMisiones

    os.system("cls")

    experienciaTotal = 0
    for mision in listaDeMisiones:
        if mision["completa"]:
            experienciaTotal = experienciaTotal + mision["recompensa"] # Yo uso experiencia como recompensa por el tipo de juego.

    return experienciaTotal - deuda


def verMisiones():
    global listaDeMisiones

    os.system("cls")

    for mision in listaDeMisiones:
        print(mision["lugar"] + " - " + mision["nombre"])
        print(" ")

    input()

    return


def reiniciarJuego():
    global totalVidas, deuda, inventario, objetos

    opcion = input("¿Seguro que querés reiniciar el juego? Se va a perder todo el progreso. (s/n): ")
    if opcion.lower() != "s":
        return

    totalVidas = 3
    deuda = 0 # Creo la variable deuda que va a servir para calcular la plata del usuario
    inventario = [] # Creo la variable inventario encargada de guardar los objetos del usuario
    objetos = OBJETOS_INICIALES.copy() # Restauro el stock completo de la tienda
    for mision in listaDeMisiones:
        mision["completa"] = False
    guardarPartida()
    ModuloAnimacion.animacionPuntitos("Reiniciando juego")
    return


def menu():
    global gano

    if gano:
        return True

    print("1 - Viajar")
    print("2 - Ver experiencia")
    print("3 - Ver misiones")
    print("4 - Tienda")
    print("5 - Reiniciar juego")
    print(colorama.Fore.RED + "6 - Salir")
    opcion = input("Ingrese una opcion: ")
    if opcion == "1":
        bucleMenu(menuViaje)
    elif opcion == "2":
        input("Tu" + colorama.Fore.CYAN + " experiencia" + colorama.Fore.WHITE + " es de: "+ str(verExperiencia()) + " " + colorama.Fore.LIGHTBLACK_EX + "(enter para salir)" + colorama.Style.RESET_ALL)
    elif opcion == "3":
        verMisiones()
    elif opcion == "4":
        bucleMenu(tienda)
    elif opcion == "5":
        reiniciarJuego()
    elif opcion == "6":
        return True
    else:
        return False
    return False


AnimacionesJuego.mostrar_bienvenida("pokemon")
os.system("cls")


os.system("cls")
def bucleMenu(queMenu, x=False):
    # Pido que me pasen como parametro que menu quiere que se repita en bucle
    SALIR = False
    while not SALIR:
        if not x  and isinstance(x, bool):
            SALIR = queMenu()
        else:
            SALIR = queMenu(x)
        os.system("cls")


cargarPartida() # Cargo la partida guardada, es decir, obtengo la lista de misiones
bucleMenu(menu) # Ejecuto el menu principal del juego
guardarPartida() # Guardo la partida, es edecir, guardo en un archivo la lista de misiones
