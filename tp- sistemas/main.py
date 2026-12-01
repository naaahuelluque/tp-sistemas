
from funciones.gestor import *

lista_juegos = []
lista_desarrolladores = []
opcion_principal = ""
while opcion_principal != "3":

    print("1. Juegos")
    print("2. Desarrolladores")
    print("3. Salir")
    opcion_principal = input("Elegi una opcion: ")

    if opcion_principal == "1":

        opcion_juego = ""

        while opcion_juego !="5":

            print("menu juegos")
            print("1. Crear")
            print("2. Listar")
            print("3. Ingresar genero")
            print("4. Ver nombres")
            print("5. Volver")

            opcion_juego = input("Elegi una opcion: ")

            if opcion_juego == "1":

                nombre = input("Ingresá el nombre: ")
                codigo = int(input("Ingresá el codigo: "))
                plataforma = input("Ingresá la plataforma: ")

                juego = crear_juego(nombre, codigo, plataforma)
                lista_juegos.append(juego)

            elif opcion_juego == "2":

                listar_juegos(lista_juegos)

            elif opcion_juego == "3":
                listar_nombres_juegos(lista_juegos)
                if len(lista_juegos) > 0:
                    id_juego = int(input("Ingresá el ID del juego "))

                    if id_juego >= 0 and id_juego < len(lista_juegos):

                        genero = input("Ingresá el genero: ")
                        agregar_genero(lista_juegos[id_juego], genero)

                    else:
                        print("Ese ID no existe.")

            elif opcion_juego == "4":

                listar_nombres_juegos(lista_juegos)

            elif opcion_juego != "5":

                print("Opcion incorrecta.")


    elif opcion_principal == "2":

        opcion_desarrollador = ""

        while opcion_desarrollador != "4":

            print("\nMENU DESARROLLADORES")
            print("1. Crear")
            print("2. Listar")
            print("3. Ingresar juego")
            print("4. Volver")

            opcion_desarrollador = input("Elegi una opcion: ")

            if opcion_desarrollador == "1":

                nombre = input("Ingresá el nombre: ")
                empresa = input("Ingresá la empresa: ")

                desarrollador = crear_desarrollador(nombre, empresa)
                lista_desarrolladores.append(desarrollador)

            elif opcion_desarrollador == "2":

                listar_desarrolladores(lista_desarrolladores)
            elif opcion_desarrollador == "3":
                listar_desarrolladores(lista_desarrolladores)
                if len(lista_desarrolladores) > 0:
                    id_desarrollador = int(input("Ingresá el ID del desarrollador: "))

                    if id_desarrollador >= 0 and id_desarrollador < len(lista_desarrolladores):
                        juego = input("Ingresá el juego: ")
                        agregar_juego(lista_desarrolladores[id_desarrollador], juego)
                    else:
                        print("Ese id no existe")
            elif opcion_desarrollador != "4":
                print("Opcion incorrecta")

    elif opcion_principal != "3":
        print("Opcion incorrecta")
print("Programa finalizado")

