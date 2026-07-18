#Bienvenid@ lector de mi codigo! Intentare con estas notitas hacer que se entienda este desastre... (para mi igual)
#Este archivo sera el flujo de programa, es decir el juego en si!
#Importamos todo lo necesario...
import os
import csv
import random
from menu_de_inicio import Menu_inicio_rep, Menu_inicio, Instrucciones, Carga_Partida, Crea_Nueva_partida, Cerrar_programa
from menu_dcclue import Menu_dcclue, Guardar_partida, Adivinar_asesinato, Tirar_los_dados, Menu_historial, Mostrar_informacion
from menu_acusacion import Menu_acusacion, Elegir, Acusar
from menu_turno import Menu_turno, Menu_habitacion,Menu_pistas,Menu_consultas

jugando_inicial = True #OKAY ENTREMOS AL JUEGO! (condicion inicial)

while jugando_inicial: #JUGUEMOS

    juego = Menu_inicio_rep() #Creamos objeto del menu inicial
      
    opcion_inicial = juego.jugar() #Este metodo imprime el menu y te devuelve la opcion del usuario

    if opcion_inicial == 0: #Opcion--> Instrucciones
        Instrucciones().accion() #Imprime las instrucciones
        jugando = False #Para que este definida la variable y no entre en el while siguiente

    elif opcion_inicial == 1: #Opcion--> Crear nueva partida!
        pistas = {"personajes": [], "armas": [], "habitaciones": []} #esto lo vamos a ir rellenando dsp a medida que avanza el juego y se descubren pistas!
        menu_dcclue_obj = Crea_Nueva_partida().accion() #Este metodo te pide nombre de usuario y te devuelve objeto menu dcclue
        #Aqui vamos a poner todas las variables de una nueva partida... Se me sobra tiempo lo hago en el menu_inicio
        lista_data_completo = os.listdir("data") #Todos los archivos de data
        lista_personajes = [] #Iremos agregando la info en respectivas listas
        lista_habitaciones = []
        lista_armas = []

        #Hacemos lo necesario para leer los archivos con la info para guardarlo bonito en dichas listas
        for archivo in lista_data_completo:
            ruta = "data/" + archivo #guardando ruta
            if "personajes" in archivo:
                archivo_personajes = open(ruta, "r", encoding= "utf-8")
                data = archivo_personajes.readlines() #lo guardamos
                lista_data = [] #para stripearlo
                for linea in data:
                    lista_data.append(linea.strip("\n")) #aqui hemos guardado todito
                for i in range (1, len(lista_data) ):
                    personaje = lista_data[i].split(",")
                    lista_personajes.append(personaje) #ahora tenemos una lista de tipo [[personaje,tipo,...], [personaje2,tipo2..]]
        
            if "habitaciones" in archivo: #repetimos
                archivo_habitaciones = open(ruta, "r", encoding= "utf-8")
                data = archivo_habitaciones.readlines()
                lista_data = []
                for linea in data:
                    lista_data.append(linea.strip("\n"))
                for i in range (1,len(lista_data)):
                    habitacion= lista_data[i].split(",")
                    lista_habitaciones.append(habitacion) #----> [[habitacion. tipo, pasaje], [....]]

            if "armas" in archivo: #misma logica con las armas
                archivo_armas = open(ruta, "r", encoding="utf-8")
                data = archivo_armas.readlines()
                lista_data = []
                for linea in data:
                    lista_data.append(linea.strip("\n"))
                for i in range(1, len(lista_data)):
                    arma = lista_data[i].split(",")
                    lista_armas.append(arma)

#listoco con los datos, los tenemos guardados en listas

#Ahora la idea es que este ordenado todo y para eso ----> lista con diccionarios
        dicc_personajes = []
        for personaje in lista_personajes:
            dicc_personajes.append({"nombre": personaje[0], "tipo": personaje[1], "resp_oficina": personaje[2], "resp_sala": personaje[3], "resp_patio": personaje[4]})
#Tenemos una lista y diccionarios para cada personaje---> [{"nombre": ..., "tipo:"...., etc}, {"nombre2": ..., etc}]

        dicc_habitaciones = []
        for habitacion in lista_habitaciones:
            dicc_habitaciones.append({"nombre": habitacion[0], "tipo": habitacion[1], "pasaje_secreto": habitacion[2]})
#Lo mismo con las habitaciones

        dicc_armas = []
        for armas in lista_armas:
            dicc_armas.append({"nombre": armas[0], "tipo": armas[1]})
#Y lo mismo con las armas

#el siguiente comando lo saque de internet, pq queria una lista random de numeros!

        random_personajes = random.sample(range(0,len(dicc_personajes)),6) #Esto es para crear a los jugadores mas adelante
        random_personajes_invertida = random_personajes[::-1] #No me acuerdo del todo para que hice esta...
        random_habitaciones = random.sample(range(0,len(lista_habitaciones)),6) #Lo mismo con las habitaciones, por si hay un archivo con 1000 habitaciones
        random_armas = random.sample(range(0,len(lista_armas)), len(lista_armas)) #Same

#ok, debemos eliminar las cositas q no salieron en el random
        nuevo_dicc_personajes = []
        nuevo_dicc_habitaciones = []
        nuevo_dicc_armas = []

#Aca vamos a crear un dicc_habitaciones pero solo con 6 habitaciones, ya que suponemos que el archivo podria der 9999 habitaciones...
        for i in range(6):
            nuevo_dicc_habitaciones.append(dicc_habitaciones[random_habitaciones[i]]) #misma logica...

        dicc_habitaciones = nuevo_dicc_habitaciones #listoco, menos variables tambien jajaja

#con las armas da lo mismo, pq podrian ser 2 o 10 o 1000...., aunque dificl que sean 1000 jajaja
#Asumo que pueden ser mas de 6 armas, en cambio son 6 numeros en los dados, entonces solo 6 habitaciones!

        for i in range(5): #ahora creamos 5 jugadores de todos los personajes disponibles
            nuevo_dicc_personajes.append(dicc_personajes[random_personajes[i]]) 

        dicc_personajes = nuevo_dicc_personajes #pa no tener tanta variable... deberia tener una lista de 5 personajes....
        cant_pistas = 12 + len(dicc_armas) #Esto es para las pistas totales del juego
        #6 habitaciones + 6 personajes = 12
        #incognita cuantas armas

        opcion_dcclue = menu_dcclue_obj.printear() #Aqui printeamos el menu y te retorna la opcion del usuario
        usuario = menu_dcclue_obj.usuario #Nombre usuario
        habitacion_actual = menu_dcclue_obj.habitacion #Sin habitacion por ahora
        
        #Pido perdon por mis siguientes lineas de codigo engorrosas...
        dicc_personajes_jugador = [] #Es que quiero crear la solucion peeero incluir al jugador como posible culpable

        for i in range(5):
            dicc_personajes_jugador.append(dicc_personajes[i]) #Recreo dicc_personajes
        dicc_personajes_jugador.append({"nombre": usuario, "tipo": "usuario", "resp_oficina": "...", "resp_sala": "...", "resp_patio": "..."}) #y agrego al jugador

        #Aqui ya tenemos la solucion! (para eso eran los random anteriores jajaja)
        solucion = {"personaje": dicc_personajes_jugador[random_personajes[0]]["nombre"], "arma": dicc_armas[random_armas[0]]["nombre"], "habitacion": dicc_habitaciones[random_habitaciones[0]]["nombre"]} #el primer item de random es RANDOM!

        random_personajes = random.sample(range(0,5),5) #esto pq solo queremos entre 1-5

        dicc_pistas = [] #este sera una lista con diccionarios que despues mandaremos al archivo pistas

        dicc_personajes_sin_sol = [] #Ahora queremos tener los personajes sin la solucion para crear las pistas
        for i in range(6): #Todo este for i in range es para crear el diccionario sin la solucion
            if dicc_personajes_jugador[i]["nombre"] == solucion["personaje"]:

                pass
            else:
                dicc_personajes_sin_sol.append(dicc_personajes_jugador[i])

        dicc_armas_sin_sol = [] #misma logica con armas
        for i in range(len(dicc_armas)):
            if dicc_armas[i]["nombre"] == solucion["arma"]:
                pass
            else:
                dicc_armas_sin_sol.append(dicc_armas[i])

        dicc_habitaciones_sin_sol = [] #igualito con habitaciones
        for i in range(6):
            if dicc_habitaciones[i]["nombre"] == solucion["habitacion"]:
                pass
            else:
                dicc_habitaciones_sin_sol.append(dicc_habitaciones[i])
        
        #A continuacion creamos los diccionarios de pistas en la lista, pero dejamos vacias las pistas
        for i in range(5):
            dicc_pistas.append({"nombre_personaje": dicc_personajes[random_personajes[i]]["nombre"], "tipo_personaje": dicc_personajes[random_personajes[i]]["tipo"], "pista_personaje": "", "pista_arma": "", "pista_habitacion": ""})#cuando termine la tarea... ver como acortar esto :(
        #si esta incluido el usuario en como posible pista para alguien
        #creo que alguien queda sin pista.... el ultimo jugador... peeeero mas tension al juegoo

        random_habitaciones = random.sample(range(0,len(dicc_habitaciones_sin_sol)),4)
        random_armas = random.sample(range(0,len(dicc_armas_sin_sol)), len(dicc_armas_sin_sol))
        random_personajes = random.sample(range(0,5),4)
        for i in range(4):
             dicc_pistas[i]["pista_personaje"] = dicc_personajes_sin_sol[random_personajes[i]]["nombre"]
             dicc_pistas[i]["pista_arma"] = dicc_armas_sin_sol[random_armas[i]]["nombre"]
             dicc_pistas[i]["pista_habitacion"] = dicc_habitaciones_sin_sol[random_habitaciones[i]]["nombre"]
        #el ultimo queda sin pistaaaa! pero se pudo yupi yey ju

       #A continuacion creamos el archivo boni bonito , pero esto deberia estar con append y en guardar partida
        with open("archivo_pistas.csv", "w", newline= "") as f:
            writer = csv.DictWriter(f, fieldnames=["nombre_personaje", "tipo_personaje", "pista_personaje", "pista_arma", "pista_habitacion"])
            writer.writeheader() #esto me escribe el tipo de cosas en el archivo
            writer.writerows(dicc_pistas) #aca me quedaran los datos por fila
        #Termina mi perdon de antes

        #Ahora creo un diccionario de historial del usuario para agregar en un archivo despues
        historial = {"usuario": "", "habitacion": "", "solucion": "", "dicc_personajes": "", "dicc_personajes_y_jugador": "", "dicc_armas":"", "dicc_habitacion": "", "pistas": "", "dicc_pistas": "", "respuestas": ""}
        historial["usuario"] = usuario #esto no cambia
        historial["habitacion"] = habitacion_actual #cambia en menu habitacion o pasaje
        historial["solucion"] = solucion #no cambia
        historial["dicc_personajes"] = dicc_personajes #no cambia
        historial["dicc_personajes_y_jugador"] = dicc_personajes_jugador #no cambia
        historial["dicc_armas"] = dicc_armas #no cambia
        historial["dicc_habitacion"] = dicc_habitaciones #no cambia
        historial["pistas"] = pistas #cambia en consultas
        historial["dicc_pistas"] = dicc_pistas #no cambia
        num_ronda = 0
        historial["respuestas"] = [] #se va agregando dsp de consulta! es un diccionario tambn
        #respuestas--> {num de ronda, personaje_presente, habitacion, consulta1, respuesta1, etc...}---> esto lo necesitamos para el menu de history
    

        jugando = True #OKAYYYY PODEMOS EMPEZAR EL JUEGO (for real)
    
    elif opcion_inicial == 2: #Opcion--> cargar partida
        datitos_historial = []
        with open("historial.csv", encoding = "utf-8") as archivo:
            leer = csv.DictReader(archivo)
            for fila in leer:
                datitos_historial.append(fila)

        datitos_respuestas = []
        with open("respuestas.csv", encoding = "utf-8") as archivo:
            leer = csv.DictReader(archivo)
            for fila in leer:
                datitos_respuestas.append(fila)

        #voy a dar vuelta el historial pq quiero los ultimos datos del usuario
        existe, historial = Carga_Partida().accion(datitos_historial[::-1], datitos_respuestas) #esto me devuelve el diccionario con todo el historial del usuario

        if existe:
            usuario = historial["usuario"]
            habitacion_actual = historial["habitacion_actual"]
            num_ronda = historial["num_rondas"]
            solucion = historial["solucion"]
            dicc_personajes = historial["dicc_personajes"]
            dicc_armas = historial["dicc_armas"]
            dicc_habitaciones = historial["dicc_habitaciones"]
            pistas = historial["pistas"]
            dicc_pistas = historial["dicc_pistas"]
            cant_pistas = historial["cant_pistas"]
            dicc_personajes_jugador = dicc_personajes
            dicc_personajes_jugador.append({"nombre": usuario, "tipo": "usuario", "resp_oficina": "...", "resp_sala": "...", "resp_patio": "..."})
            jugando = True
            with open("archivo_pistas.csv", "w", newline= "") as f:
                writer = csv.DictWriter(f, fieldnames=["nombre_personaje", "tipo_personaje", "pista_personaje", "pista_arma", "pista_habitacion"])
                writer.writeheader() #esto me escribe el tipo de cosas en el archivo
                writer.writerows(dicc_pistas) #aca me quedaran los datos por fila
            menu_dcclue_obj = Menu_dcclue(usuario, habitacion_actual)
            opcion_dcclue = menu_dcclue_obj.printear()

        else:
            jugando = False
        #Aqui tenemos todo actualizado del usuario

    elif opcion_inicial == 3: #Opcion-->cerrar programa   
        jugando_inicial = Cerrar_programa().accion() #aqui retorno False asique se nos va todo... y se imprime mensajito
        jugando = False #Se cierra el while, shau juego
    
    while jugando: #aca ya estamos en el menu_dcclue
        #Recordemos que teniamos la variable opcion_dcclue-->opcion del usuario

        if opcion_dcclue == 0: #Opcion-->tirar dados
            dados = Tirar_los_dados(usuario, habitacion_actual).accion_dcclue() #Esto me retorna una lista de dos numeros random del 1-6
            menu_turno_obj = Menu_turno(dicc_habitaciones, dicc_pistas, dados, -1) #Ahora creo el objeto menu turno
            opcion_turno = menu_turno_obj.printear_turno() #Esto me printea el menu turno y me devuelve la opcion del usuario
            #ahora con sus opciones de accion....
            if opcion_turno in [0,1]: #Opcion--> Eligio alguna habitacion
                t = True #Hare un while a continuacion...
                menu_habitacion_obj = Menu_habitacion(dicc_habitaciones, dicc_pistas, dados, menu_turno_obj.opcion, dicc_personajes, dicc_armas, dicc_habitaciones[dados[menu_turno_obj.opcion]-1]["nombre"])
                #Cree el menu habitacion objeto!
                habitacion_actual = dicc_habitaciones[dados[menu_turno_obj.opcion]-1]["nombre"] #La habitacion actual segun dados y opcion
                
                if opcion_turno == 0:
                    habitacion_actual = dicc_habitaciones[dados[0]-1]["nombre"]
                else:
                    habitacion_actual = dicc_habitaciones[dados[1]-1]["nombre"]

                while t:   #Todo este while es el cacho mas grande de la historia pero es por si ocupa el pasaje....
                    #Aqui abajo printeamos menu y nos devuelve las cositas de abajo...
                    habitacion_actual, personaje_presente, opcion, pasaje = menu_habitacion_obj.printear_menu_habitacion(habitacion_actual) 
                    menu_dcclue_obj.habitacion = habitacion_actual #Para que cambie el print dsp   

                    if opcion == 1: #Opcion --> consulta al sospechoso
                        num_ronda += 1
  
                        menu_consulta_obj = Menu_consultas(dicc_habitaciones, dicc_pistas, dados, menu_dcclue_obj.opcion, dicc_personajes, dicc_armas, menu_habitacion_obj.personaje_presente, menu_dcclue_obj.habitacion, pistas, dicc_personajes_jugador)
                        pistas, resp_turno, un_true = menu_consulta_obj.opcion_consulta(solucion, pistas) #esto me devuelve las pistas actualizadas!
                        if not un_true:
                            resp_turno["num_ronda"] = num_ronda
                            historial["respuestas"].append(resp_turno) #HAY QUE ARREGLAR TODo
                        opcion_dcclue = menu_dcclue_obj.printear() #Aqui vuelve al menu anterior dcclue printeado y opcion actualizada...

                        t = False #Ya consulto! Asi que termino el turno!

                    elif opcion == 2: #Opcion--> pistas
                        Menu_pistas(pistas, cant_pistas).accion() #aqui se hace todo internamente :P programanding
                        #dsp se vuelve al menu habitacion, por el super while ;)

                    elif opcion == 3: #Opcion engorrosa--> uso el pasaje

                        menu_habitacion_obj.habitacion = habitacion_actual
                        menu_habitacion_obj.pasaje = pasaje
                    
                    elif opcion == 0: #Opcion--> volver
                        opcion_dcclue = menu_dcclue_obj.printear() #se printea el menu dcclue y se actualiza la opcion
                        t = False #Salimos de este menu

                #despues hacemos las mismas logicas anterior
            elif opcion_turno == 2: #Opcion --> volver a dcclue (desde menu turno)
                opcion_dcclue = menu_dcclue_obj.printear() #Lo mismo.. se printea...se actualiza opcion...
            
        elif opcion_dcclue == 1: #Opcion--> historial
            Menu_historial(usuario, habitacion_actual, historial).accion_dcclue() #aqui creamos obj de historial y se printea
            opcion_dcclue = menu_dcclue_obj.printear() #se vuelve al menu dcclue

        elif opcion_dcclue == 2: #Opcion--> guardar partida
            Guardar_partida(usuario, habitacion_actual).accion_dcclue(usuario, num_ronda, habitacion_actual, dicc_personajes, dicc_armas, dicc_habitaciones, cant_pistas, solucion, pistas, dicc_pistas, historial["respuestas"])

            opcion_dcclue = menu_dcclue_obj.printear() #se vuelve al menu

        elif opcion_dcclue == 3: #Opcion shoriflay-->adivinar asesinatoooo
            menu_acusacion_obj = Adivinar_asesinato().accion_dcclue(dicc_personajes,dicc_armas,dicc_habitaciones, dicc_personajes_jugador, pistas)
            #Aqui todo se hace internamente jiji la persona elige sospechosos y arma y eso...
            num = menu_acusacion_obj.accion() #me devuelve opcion
     
            if num == "3": #Opcion--> Acusar
                opcion_final = Acusar(menu_acusacion_obj.personaje, menu_acusacion_obj.arma, menu_acusacion_obj.habitacion, menu_acusacion_obj.opcion, dicc_personajes,dicc_armas,dicc_habitaciones, solucion, dicc_personajes_jugador, pistas).accion() 
                #END GAME

                if opcion_final == 0: #Opcion--> ver historial
        
                    pass #hacer el historial
                elif opcion_final == 1:#Opcion--> Volver al primerisimo menu
                    jugando = False #vuelve al inicio
            elif num == "4": #Por si el jugador no acuso y quiso volver
                opcion_dcclue = menu_dcclue_obj.printear() #se entiende

        elif opcion_dcclue == 4: #Opcion--> mostrar la infoo
            Mostrar_informacion(usuario, habitacion_actual, dicc_personajes_jugador,dicc_armas,dicc_habitaciones).accion_dcclue()
            opcion_dcclue = menu_dcclue_obj.printear()

        elif opcion_dcclue == 5: #volver al menu anterior (el primero)

            jugando = False
        
#Y eso con eso