import os, time
#import pygame as pg
import pyglet as pg
from Clases import *

#Colocamos la direccion del script en una variable para poder usarla mas facilmente
direccion_script = os.path.dirname(__file__)


#Las siguientes funciones son para limpiar la pantalla y validar los numeros
#En general a partir de aqui se pueden agregar funciones que se utilicen para cosas
#no relacionadas con medios, osea, funciones de utilidad para la logica del programa
def limpiar_pantalla():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def validacion_int(mensaje_peticion, mensaje_de_error = "Caracter invalido", limite_inferior = -999, limite_superior = 999):
    while True:
        try:
            int_validado = int(input(mensaje_peticion))

            if int_validado <= limite_inferior:
                print("El numero es muy bajo")

            elif int_validado > limite_superior:
                print("El numero es muy alto")

            else:
                return int_validado

        except ValueError:
            print(mensaje_de_error)




#A partir de aqui se pueden agregar funciones que se utilicen para los medios como audio o video.
def elegir_ruido():

    limpiar_pantalla()

    dict_sonidos = {}
    contador = 1

    print("Indica el ruido blanco que deseas reproducir:")

    #Tenemos que modificar esta funcion para que no se repitan los sonidos y para que quite e
    #fectivamente las extensiones, debido a que la forma que tiene de hacerlo
    #es muy rudimentaria

    for sonido in os.listdir(os.path.join(direccion_script, "Audio")):
        sonido_sin_ext = sonido[:-4] 
        if not sonido.startswith("."):
            dict_sonidos.setdefault(sonido_sin_ext, sonido)

    list_sonidos = list(dict_sonidos.keys())

    for sonido in list_sonidos:
        print("{:0>2} - {}".format(contador, sonido))
        contador += 1

    decision = validacion_int("?: ", "Elige un numero que este disponible", 0, len(dict_sonidos)) 


    if decision != 0:
        return os.path.join(direccion_script, "Audio", "{}".format(dict_sonidos[list_sonidos[decision]]))
    else:
        return None



# Y a partir de aqui se pueden agregar funciones que se utilicen para la logica del programa
def crear_pomo():

    t_concentracion = validacion_int("Ingrese el tiempo de concentracion deseado: ", "Tiempo invalido, debe ser mayor que cero", 0)
    t_descanso = validacion_int("Ingrese el tiempo de descanso deseado: ", "Tiempo invalido, debe ser mayor que cero", 0)
    n_ciclos = validacion_int("Ingrese el numero de ciclos a completar: ", "Tiempo invalido, el numero de ciclos tiene que ser mayor a cero", 0)

    p = Pomodoro(t_concentracion, t_descanso, n_ciclos)

    return p


def menu_inicial():

    limpiar_pantalla()

    return validacion_int("1)Iniciar un pomodoro\n2)Salir\n: ", "Numero invalido", 0, 2)
