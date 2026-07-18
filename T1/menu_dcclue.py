#haremos un objeto q sea el menu dcclue, y menu historial
from abc import ABC, abstractmethod #esto quizas habria q borrar
import random
from menu_acusacion import Menu_acusacion, Elegir, Acusar
from funcion_decoradora import validar_input
import os
import csv

class Menu_dcclue:
    def __init__(self, usuario: str, habitacion: str):
        self.usuario = usuario
        self.habitacion = habitacion
        self.opcion = -1

    @validar_input
    def printear(self):
        print("\n"*25)

        print("                          ╔══════════════════════════════╗")
        print("                               🎮  DCClue - Menú")
        print("                          ╚══════════════════════════════╝")

        print(f"\n                          👤 Jugador: {self.usuario}")
        print(f"                          📍 Habitación: {self.habitacion}")

        print("\n                          ─── Acciones ───\n")

        print("                          [0] 🎲 Tirar los dados")
        print("                          [1] 📜 Historial de consultas")
        print("                          [2] 💾 Guardar partida")
        print("                          [3] 🕵️ Adivinar asesinato")
        print("                          [4] 📖 Mostrar información")

        print("\n                          [5] ❌ Salir del juego")

        print("\n                          Selecciona una opción → ", end="")
        print("\n"*8)
        return ["0","1","2","3","4", "5"]


class Guardar_partida(Menu_dcclue):
    def accion_dcclue(self, usuario, num_rondas, habitacion_actual, dicc_personajes, dicc_armas, dicc_habitaciones, cant_pistas, solucion, pistas, dicc_pistas,respuestas):
         pass
         self.usuario = usuario 
         self.num_rondas = num_rondas
         self.habitacion_actual = habitacion_actual 
         self.dicc_personajes = dicc_personajes
         self.dicc_armas = dicc_armas
         self.dicc_habitaciones = dicc_habitaciones
         self.cant_pistas = cant_pistas
         self.solucion = solucion
         self.pistas = pistas
         self.dicc_pistas = dicc_pistas
         self.respuestas = respuestas #Este en un archivo distinto, es una lista de dicc de las rondas!
         #La idea es traspasar todos los datos en dos archivos, respuestas e historial.
         #Para que sea leible los archivos, vamos a traspasar los diccionarios a listas... luego al renaudar partida, volvemos a crearlos
         self.lista_personajes = []
         for i in range(5):
              self.lista_personajes.append(dicc_personajes[i]["nombre"]) 
              self.lista_personajes.append(dicc_personajes[i]["tipo"])
              self.lista_personajes.append(dicc_personajes[i]["resp_oficina"])
              self.lista_personajes.append(dicc_personajes[i]["resp_sala"])
              self.lista_personajes.append(dicc_personajes[i]["resp_patio"])
         #["personajex", "nombre", "tipo", "resp",... "personajex+1", "nombre", etc]
         self.lista_armas = []

         for i in range(len(dicc_armas)):
              self.lista_armas.append(dicc_armas[i]["nombre"])
              self.lista_armas.append(dicc_armas[i]["tipo"])

         self.lista_habitaciones =  []
         for i in range(6):
              self.lista_habitaciones.append(dicc_habitaciones[i]["nombre"])
              self.lista_habitaciones.append(dicc_habitaciones[i]["tipo"])
              self.lista_habitaciones.append(dicc_habitaciones[i]["pasaje_secreto"])

         self.lista_pistas = []
         for i in range(5):
              self.lista_pistas.append(dicc_pistas[i]["nombre_personaje"])
              self.lista_pistas.append(dicc_pistas[i]["tipo_personaje"])
              self.lista_pistas.append(dicc_pistas[i]["pista_personaje"])
              self.lista_pistas.append(dicc_pistas[i]["pista_arma"])
              self.lista_pistas.append(dicc_pistas[i]["pista_habitacion"] )
         
         self.lista_solucion = f"{self.solucion["personaje"]}:{self.solucion["arma"]}:{self.solucion["habitacion"]}"
    
         self.lista_pistas_obt_personajes = ":".join(self.pistas["personajes"]) #Aqui yo fan de las variables innecesarias:(
         self.lista_pistas_obt_armas = ":".join(self.pistas["armas"])
         self.lista_pistas_obt_habitaciones = ":".join(self.pistas["habitaciones"])
        #epico, ahora podemos tener un string gigante para ordenar despues!

         self.historial_ya_existe = os.path.isfile("historial.csv") #Buscamos si existe el archivo historial
         self.historial_nuevo = os.path.getsize("historial.csv") == 0 #vemos si esta vacio, esto es para q los titulos no sean x1000

         with open("historial.csv", "a", newline= "") as f:
            self.writer = csv.DictWriter(f, fieldnames=["usuario", "habitacion_actual", "num_rondas", "dicc_personajes", "dicc_armas", "dicc_habitaciones","cant_pistas", "solucion", "pistas_personajes", "pistas_armas", "pistas_habitaciones", "dicc_pistas" ])
            if not self.historial_ya_existe or self.historial_nuevo:
                self.writer.writeheader() #esto me escribe los titulos 1 vez
            self.writer.writerow({"usuario": self.usuario,
                              "habitacion_actual": self.habitacion_actual,"num_rondas": self.num_rondas,
                              "dicc_personajes": ":".join(self.lista_personajes),
                              "dicc_armas": ":".join(self.lista_armas),"dicc_habitaciones": ":".join(self.lista_habitaciones),
                              "cant_pistas": self.cant_pistas,"solucion": self.lista_solucion, "pistas_personajes": self.lista_pistas_obt_personajes, "pistas_armas": self.lista_pistas_obt_armas,
                                "pistas_habitaciones": self.lista_pistas_obt_habitaciones,
                              "dicc_pistas": ":".join(self.lista_pistas)}) 
                            #aca me quedaran los datos por fila

        #EPICO TENEMOS EL ARCHIVO PATO FEO... vamos por otro :)
         self.respuestas_nuevo = os.path.getsize("respuestas.csv") == 0
        
         for i in range(len(self.respuestas)):   
            with open("respuestas.csv", "a", newline= "") as f:
                self.writer = csv.DictWriter(f, fieldnames=[ "usuario", "num_ronda", "personaje_presente", "habitacion_actual", "resp_habitacion", "sospechoso", "resp_sospechoso", "arma", "resp_arma"])
                if self.respuestas_nuevo:
                    self.writer.writeheader()
                self.writer.writerow({"usuario": self.usuario, "num_ronda": self.respuestas[i]["num_ronda"], "personaje_presente": self.respuestas[i]["personaje_presente"], "habitacion_actual": self.respuestas[i]["habitacion_actual"],
                                      "resp_habitacion": self.respuestas[i]["resp_habitacion"], "sospechoso": self.respuestas[i]["sospechoso"], "resp_sospechoso": self.respuestas[i]["resp_sospechoso"],
                                       "arma": self.respuestas[i]["arma"], "resp_arma": self.respuestas[i]["resp_arma"] })
        
        #creo que tenemos nuestros patitos feos :)))))
        #retornemos mensajito????
         print("\n"*25)
         print("                                                Se ha guardado la partida exitosamente")#se guardo la partida!
         print("\n")
         print("                                                Aprete enter para volver")
         print("\n"*8)
         tecla = input()
         return
            


#aca guardemoslo en un archivo en data que sea el mismo que cargar partida existente

class Adivinar_asesinato(): #luego que borre del archivo donde existia su partidaaaa

    def accion_dcclue(self, dicc_personajes, dicc_armas, dicc_habitaciones, dicc_personajes_jugador, pistas):
        self.dicc_personajes = dicc_personajes
        self.dicc_armas = dicc_armas
        self.dicc_habitaciones = dicc_habitaciones
        self.dicc_personajes_jugador = dicc_personajes_jugador
        self.pistas = pistas
        return Menu_acusacion("", "", "", -1, self.dicc_personajes, self.dicc_armas, self.dicc_habitaciones, self.dicc_personajes_jugador, self.pistas)

       
    #este te lleva a menu acusacion
    pass

class Tirar_los_dados(Menu_dcclue):

    def accion_dcclue(self):
        random_dados = random.sample(range(1,7),2)
        return random_dados #retornamos dos numeros en lista random
        

    pass#Este te lleva a menu turno

class Menu_historial(Menu_dcclue):
    def __init__(self, usuario, habitacion, historial):
        super().__init__(usuario, habitacion)
        self.historial = historial
        self.largo = 0
        for i in range(len(self.historial["respuestas"])):
             self.largo += 1
        if self.largo > 3:
             self.cota_menor = 1
             self.cota_mayor = 3
             self.num = 3
             self.t = True

        elif self.largo == 0:
             self.cota_menor = 0
             self.cota_mayor = 0
             self.num = 0
             self.t = False
        else:
             self.cota_menor = 1
             self.cota_mayor = len(self.historial["respuestas"])
             self.num = len(self.historial["respuestas"])
             self.t = False
             
        

    @validar_input
    def printear_historial(self):
        print("\n"*25)
        print("                         ╔══════════════════════════════╗")
        print("                             📜 Historial de Consultas")
        print("                         ╚══════════════════════════════╝")
        print("                        🕒 Mostrando consultas recientes:\n")

        print(f"                        Turnos {self.cota_menor} - {self.cota_mayor} de {self.largo}\n")
        for i in range(self.num):
                
            print(f"                        ── Turno {self.cota_menor+i} ──")
            print(f"                        👤 {self.historial["respuestas"][(self.cota_menor)-1+i]["personaje_presente"]} en {self.historial["respuestas"][(self.cota_menor)-1+i]["habitacion_actual"]}")
            print("\n")
            print(f"                            🧍 {self.historial["respuestas"][((self.cota_menor)-1)+i]["sospechoso"]} → {self.historial["respuestas"][(self.cota_menor)-1]["resp_sospechoso"]}")
            print(f"                            🔪 {self.historial["respuestas"][(self.cota_menor)-1+i]["arma"]} → {self.historial["respuestas"][(self.cota_menor)-1+i]["resp_arma"]}")
            print(f"                             🧍 {self.historial["respuestas"][(self.cota_menor)-1+i]["habitacion_actual"]} → {self.historial["respuestas"][(self.cota_menor)-1+i]["resp_habitacion"]}")


        print("                        ─── Acciones ───\n")

        print("                        [1] ▶️ Continuar")
        print("                        [0] 🔙 Volver")

        print("\n                        Selecciona una opción → ", end="")

        return ["0", "1"]
    #printeo todo y q me retorne opcion

    def accion_dcclue(self):
         
         while True:    
            self.tt = True
            if self.tt:
                self.opcion_historial = self.printear_historial()
            if self.opcion_historial == 0:
                return
            if self.t:
                if (len(self.historial["respuestas"]) - self.num) == 1:
                     self.num = 1
                     self.cota_menor = self.cota_mayor +1
                     self.cota_mayor += 1
                     self.opcion_historial = self.printear_historial()
    
                elif (len(self.historial["respuestas"])- self.num) == 2:
                     self.num = 2
                     self.cota_menor = self.cota_mayor +1
                     self.cota_mayor += 2
                     self.opcion_historial = self.printear_historial()
            
                elif (len(self.historial["respuestas"])- self.num) == 0 or (self.largo - self.num) == 3 or (self.largo ):
                     self.tt = False
                     self.opcion_historial = self.printear_historial
                     
                     
                else:
                     self.num = 3
                     self.cota_menor = self.cota_mayor + 1
                     self.cota_mayor += 3

                

                      
              #cambiar las cosillas y printear




    #este hace lo del menu historial, quizas otro archivo....

class Mostrar_informacion(Menu_dcclue):
    def __init__(self, usuario, habitacion, dicc_personajes, dicc_armas, dicc_habitacion):
        super().__init__(usuario, habitacion)
        self.dicc_personajes = dicc_personajes
        self.dicc_armas = dicc_armas
        self.dicc_habitacion = dicc_habitacion
    
    @validar_input
    def printear_info(self):
        print("\n"*25)
        print("                          ╔══════════════════════════════╗")
        print("                             📖  Información del Juego")
        print("                          ╚══════════════════════════════╝")

        print("\n                         ¿Qué deseas revisar?\n")

        print("                          [0] 🕵️ Personajes")
        print("                          [1] 🔪 Armas")
        print("                          [2] 🏠 Habitaciones")

        print("\n                          [3] 🔙 Volver")

        print("\n                         Selecciona una opción → ", end="")
        print("\n"*8)
        return ["0","1","2","3"]


    def accion_dcclue(self):
        while True:
            self.opcion = self.printear_info()
            if self.opcion == 0:
                        print("\n"*25)
                        print("                          ╔══════════════════════════════╗")
                        print("                                     PERSONAJES")
                        print("                          ╚══════════════════════════════╝")
                        print("\n")
                        print("                                      Nombre/Tipo  ")
                        for i in range(len(self.dicc_personajes)):
                             print(f"                                 {self.dicc_personajes[i]["nombre"]}/{self.dicc_personajes[i]["tipo"]}")
                        print("\n"*8)
                        print("Aprete enter para volver")
                        t = input()
            elif self.opcion == 1:
                        print("\n"*25)
                        print("                          ╔══════════════════════════════╗")
                        print("                                        ARMAS")
                        print("                          ╚══════════════════════════════╝")
                        print("\n")
                        print("                                      Nombre/Tipo  ")
                        for i in range(len(self.dicc_armas)):
                             print(f"                                 {self.dicc_armas[i]["nombre"]}/{self.dicc_armas[i]["tipo"]}")
                        print("\n"*8)
                        print("Aprete enter para volver")
                        t = input()

            elif self.opcion == 2:
                        print("\n"*25)
                        print("                          ╔══════════════════════════════╗")
                        print("                                     HABITACIONES")
                        print("                          ╚══════════════════════════════╝")
                        print("\n")
                        print("                                      Nombre/Tipo  ")
                        for i in range(len(self.dicc_habitacion)):
                             print(f"                                 {self.dicc_habitacion[i]["nombre"]}/{self.dicc_habitacion[i]["tipo"]}")
                        print("\n"*8)
                        print("Aprete enter para volver")
                        t = input()
            elif self.opcion == 3:
                 return
                 

        #ahora queremos volver al menu aaaa



    
     


