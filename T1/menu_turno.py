#MISMA LOGICa
from abc import ABC, abstractmethod
from random import randint, sample
from funcion_decoradora import validar_input

class Menu_turno:
    def __init__(self, dicc_habitaciones, dicc_pistas, dados, opcion):
        self.dicc_habitaciones = dicc_habitaciones
        self.dicc_pistas = dicc_pistas
        self.dados = dados #esto es una lista [x,y]
        self.opcion = opcion
        self.habitacion1 = -1
        self.habitacion2 = -1
        self.random_personajes = sample(range(0,5),2)

        


    @validar_input
    def printear_turno(self):
        print("\n"*25)
        print("                         ╔══════════════════════════════╗")
        print("                                 🎲  Turno")
        print("                         ╚══════════════════════════════╝")

        print(f"\n                          Resultado de los dados: {self.dados[0]} 🎲  {self.dados[1]} 🎲")


        self.habitacion1 = self.dicc_habitaciones[self.dados[0]-1]["nombre"]
        self.habitacion2 = self.dicc_habitaciones[self.dados[1]-1]["nombre"]

        print("\n                         ─── Movimientos disponibles ───\n")

        print(f"                          [0] 🚶 Ir a {self.habitacion1} (dado {self.dados[0]})")
        print(f"                          [1] 🚶 Ir a {self.habitacion2} (dado {self.dados[1]})")

        print("\n                          [2] 🔙 Volver")

        print("\n                          Selecciona una opción → ", end="")
        print("\n"*8)
        return ["0", "1", "2"]
        
    
#lo mismo q los otros menu
#y este te lleva a menu habitacion

class Menu_habitacion(Menu_turno): #esto ta raro con el mro
    def __init__(self, dicc_habitaciones, dicc_pistas, dados, opcion, dicc_personajes, dicc_armas, habitacion): #hay q entregarle los ultimos dos
        self.dicc_habitaciones = dicc_habitaciones
        self.dicc_pistas = dicc_pistas
        self.dados = dados
        self.opcion = opcion
        self.dicc_personajes = dicc_personajes
        self.dicc_armas = dicc_armas
        self.habitacion  = habitacion
        self.pasaje = self.dicc_habitaciones[self.dados[self.opcion]-1]["pasaje_secreto"]
        self.random_personajes = sample(range(0,5),2)
        self.personaje_presente = self.dicc_personajes[self.random_personajes[0]]
        self.personaje_presente_copia = self.dicc_personajes[self.random_personajes[0]]
        self.personaje_presente_pasaje = self.dicc_personajes[self.random_personajes[1]]

    
    #en este no ocupare el decorador pq hay musho atao
    def printear_menu_habitacion(self, habitacion):
        self.habitacion = habitacion 

        print("\n"*25)
        print("                          ╔══════════════════════════════╗")
        print("                              🏠  Habitación")
        print("                          ╚══════════════════════════════╝")

        print(f"\n                          📍 Estás en: {self.habitacion}")

        print(f"                          👤 {self.personaje_presente['nombre']} está aquí...\n")

        print("                          ─── Acciones disponibles ───\n")

        print("                         [0] 🔙 Volver")
        print("                         [1] 🗣️ Hacer una consulta")
        print("                         [2] 📜 Ver pistas")

        if self.pasaje != "-":
            print(f"                         [3] 🚪 Usar pasaje secreto → {self.pasaje}")

        print("\n                         ¿Qué deseas hacer? 🕵️")
        print("                         → ", end="")
        print("\n"*8)
        self.opcion_habitacion = input()
        t = True
        while t: #esto es para asegurarse q puso algo valido
            if self.opcion_habitacion.isdigit() and self.opcion_habitacion in "0123":
                if self.pasaje == "-" and self.opcion_habitacion =="3":
                    print("Seleccione una accion valida:") #por si puso x cosa
                    self.opcion_habitacion = input()
                else:
                    self.opcion_habitacion = int(self.opcion_habitacion)
                    t = False
 
            else:
                print("Seleccione una accion valida:") #por si puso x cosa
                self.opcion_habitacion = input()
        
        if self.opcion_habitacion == 3:
            #aca haremos algun loop
            self.personaje_presente = self.personaje_presente_pasaje
            self.personaje_presente_pasaje = self.personaje_presente_copia
            self.personaje_presente_copia = self.personaje_presente
            return [self.pasaje, self.personaje_presente, 3, self.habitacion]
        
        return [self.habitacion, self.personaje_presente, self.opcion_habitacion, self.pasaje] #antes era self.opcion



class Menu_pistas:
    def __init__ (self, pistas, cant_pistas):
        self.pistas = pistas 
        self.cant_pistas = cant_pistas
        self.pistas_obt = len(self.pistas["armas"]) + len(self.pistas["personajes"]) + len(self.pistas["habitaciones"]) #total obtenidas
        self.opcion = -1
    
    @validar_input
    def printear_pistas(self):
        print("\n"*25)
        print("                          ╔══════════════════════════════╗")
        print("                                🔍  Pistas")
        print("                          ╚══════════════════════════════╝")

        print(f"\n                          📊 Progreso: {self.pistas_obt}/{self.cant_pistas} pistas descubiertas")

        print("\n                          ─── Información disponible ───\n")

        print("                          [0] 🧍 Sospechosos inocentes")
        print("                          [1] 🔪 Armas descartadas")
        print("                          [2] 🏠 Habitaciones descartadas")

        print("\n                         [3] 🔙 Volver")

        print("\n                          ¿Qué deseas revisar? 🕵️")
        print("                          → ", end="")
        print("\n"*8)

        return ["0", "1", "2", "3"]


    def accion(self):
        while True:
            self.opcion = self.printear_pistas()
            if self.opcion == 0:
                print("\n"*25)
                print("                                               Lista de sospechosos inocentes:")
                print(f"                                              {self.pistas["personajes"]}")

                print("\n")
                print("                                               Aprete Enter para volver")
                print("\n"*8)
                self.e = input()
                print("\n"*8)
                
            elif self.opcion == 1:
                print("\n"*25)
                print("                                               Lista de armas descartadas:")
                print(f"                                              {self.pistas["armas"]}")
                print("\n")
                print("                                               Aprete Enter para volver")
                print("\n"*8)
                self.e = input()
                print("\n"*8)
            elif self.opcion == 2:
                print("\n"*25)
                print("                                               Lista de habitaciones descartadas:")
                print(f"                                              {self.pistas["habitaciones"]}")
                print("\n")
                print("                                               Aprete Enter para volver")
                print("\n"*8)
                self.e = input()
                print("\n"*8)
            elif self.opcion == 3:
                return
        


class Menu_consultas(Menu_habitacion):
    def __init__ (self,dicc_habitaciones, dicc_pistas, dados, opcion, dicc_personajes, dicc_armas, personaje_presente, habitacion, pistas, dicc_personajes_jugador):
        super().__init__(dicc_habitaciones, dicc_pistas, dados, opcion, dicc_personajes, dicc_armas, habitacion) #esto fue innecesario pero me dio miedo el super() jajaja
        self.personaje_presente = personaje_presente 
        self.sospechoso = "----"
        self.arma = "----"
        self.habitacion = habitacion
        self.pistas = pistas
        self.dicc_personajes_jugador = dicc_personajes_jugador
    
    @validar_input
    def accion(self):
        print("\n"*25)
        print("                          ╔══════════════════════════════╗")
        print("                              🗣️  Consulta")
        print("                          ╚══════════════════════════════╝")

        print(f"\n                          👤 Estás hablando con: {self.personaje_presente['nombre']}")
        print(f"                          📍 Habitación: {self.habitacion}")

        print("\n                          ─── Tu hipótesis ───\n")

        print(f"                          🧍 Sospechoso: {self.sospechoso}")
        print(f"                          🔪 Arma: {self.arma}")
        print(f"                          🏠 Habitación: {self.habitacion}")

        print("\n                          ─── Acciones ───\n")

        print("                          [0] 🧍 Elegir sospechoso")
        print("                          [1] 🔪 Elegir arma")
        print("                          [2] ❓ Realizar consulta")

        print("\n                          [3] 🔙 Volver")

        print("\n                          ¿Qué deseas hacer? 🕵️")
        print("                          → ", end="")
        print("\n"*8)
        return ["0", "1", "2", "3"]
    
    def opcion_consulta(self, solucion, pistas):
        self.solucion = solucion
        self.pistas = pistas
        while True:
            self.opcion = self.accion()
            if self.opcion == 0:
                self.elegir_sospechoso()
            elif self.opcion == 1:
                self.elegir_arma()
            elif self.opcion == 2:
                self.pistas = self.hacer_consulta(self.solucion)
                print("\n"*8)
                print("Aprete enter para volver atras")
                e = input()
                return self.pistas
            elif self.opcion == 3:
                return self.pistas, "", True #volver a menu anterior
 
    def elegir_sospechoso(self):
        lista_personajes = []
        for i in range(6):
            if self.dicc_personajes_jugador[i]["nombre"] in self.pistas["personajes"]:
                pass
            else:
                lista_personajes.append(self.dicc_personajes_jugador[i]["nombre"])
        print("\n"*25)
        print(f"Personajes no descartados: {lista_personajes}")
        print("\n")
        print("Escribe el nombre del personaje para tu consulta:")
        print("\n"*8)
        self.sospechoso = input()
    
    def elegir_arma(self):
        lista_armas = []
        for i in range(len(self.dicc_armas)):
            if self.dicc_armas[i]["nombre"] in self.pistas["armas"]:
                pass
            else:
                lista_armas.append(self.dicc_armas[i]["nombre"])
        print("\n"*25)
        print(f"Armas no descartados: {lista_armas}")
        print("\n")
        print("Elige el nombre de la arma para tu consulta:")
        print("\n"*8)
        self.arma = input()
    
    def hacer_consulta(self, solucion):
        self.solucion = solucion
        self.respuestas = {"num_ronda": "", "personaje_presente": self.personaje_presente["nombre"], "habitacion_actual": self.habitacion, "resp_habitacion": "Silencio...", "sospechoso": self.sospechoso, "resp_sospechoso": "Silencio...", "arma": self.arma, "resp_arma": "Silencio..."}
        print("\n"*25)
        print(f"           {str(self.personaje_presente["nombre"])} te observa atentamente...")
        print("\n")
        print(f"           Formulas tu pregunta:")
        print(f"           -¿El crimen ocurrio en {self.habitacion}?")
        print(f"           -¿Se utilizo {self.arma}?")
        print(f"           -¿Fue {self.sospechoso} le culpable?")
        print("\n")
        print(f"           {self.personaje_presente["nombre"]} dice:")
        self.tipo_personaje = self.personaje_presente["tipo"] 
        self.respuesta_oficina = self.personaje_presente["resp_oficina"]
        self.respuesta_sala = self.personaje_presente["resp_sala"]
        self.respuesta_patio = self.personaje_presente["resp_patio"] #todos los datitos

        for i in range(len(self.dicc_habitaciones)):
            if self.habitacion == str(self.dicc_habitaciones[i]["nombre"]):
                self.tipo_habitacion = str(self.dicc_habitaciones[i]["tipo"]) #ahora tenemos el tipo de habitacion actual

        if self.tipo_habitacion == "sala de clases":
            self.cant_respuesta = self.respuesta_sala
        elif self.tipo_habitacion == "patio":
            self.cant_respuesta = self.respuesta_patio
        else:
            self.cant_respuesta = self.respuesta_oficina
        
        self.random_respuesta = sample(range(0,3),int(self.cant_respuesta)) #lista random del largo de la cant_respuesta entre 0 y 2
        self.lista_preguntas = ["personaje", "habitacion", "arma"]
        self.lista_preguntas_random = []
        for i in range(len(self.random_respuesta)):
            self.lista_preguntas_random.append(self.lista_preguntas[self.random_respuesta[i]]) #aqui dberiamos generar random q pregunta hacer
        #funciona!
        for i in range(len(self.lista_preguntas_random)):
            if self.lista_preguntas_random[i] == "habitacion":

                for j in range(len(self.dicc_pistas)):
                    if self.personaje_presente["nombre"] == self.dicc_pistas[j]["nombre_personaje"]:
                        if self.dicc_pistas[j]["pista_habitacion"] == self.habitacion:
                            if str(self.solucion["habitacion"]).lower() == self.habitacion:
                                pass #no va a pasar esto ya que la solucion no esta en pistas da
                            else:
                                print("           No... puedo asegurarte que el crimen no ocurrio aqui.")
                                self.respuestas["resp_habitacion"] = "Descartada"
                                if not self.habitacion in self.pistas["habitaciones"]:
                                    self.pistas["habitaciones"].append(self.habitacion)
                        else:
                            print("           No tengo informacion sobre este lugar...")
                            self.respuestas["resp_habitacion"] = "Sin informacion"
            print("\n")
            if self.lista_preguntas_random[i] == "arma":
                for t in range(len(self.dicc_pistas)):
                    if self.personaje_presente["nombre"] == self.dicc_pistas[t]["nombre_personaje"]: #que puede responder
                        if str(self.dicc_pistas[t]["pista_arma"]) == self.arma:
                            if str(self.solucion["arma"]).lower() == self.arma:
                                pass
                            else:
                                print("           Mmm... puedo decirte que esa no fue el arma utilizada.")
                                self.respuestas["resp_arma"] = "Descartada"
                                if not self.arma in self.pistas["armas"]:
                                    self.pistas["armas"].append(self.arma)
                        else:
                            print("           No tengo informacion sobre esa arma...")
                            self.respuestas["resp_arma"] = "Sin informacion"
            print("\n")
            if self.lista_preguntas_random[i] == "personaje":
                for v in range(len(self.dicc_pistas)):
                    if self.personaje_presente["nombre"] == self.dicc_pistas[v]["nombre_personaje"]:
                        if str(self.dicc_pistas[v]["pista_personaje"]) == self.sospechoso:
                            if str(self.solucion["personaje"]).lower() == self.sospechoso:
                                pass
                            else:
                                print("           No... puedo descartarlo, no fue esa persona.")
                                self.respuestas["resp_sospechoso"] = "Descartada"
                                if not self.sospechoso in self.pistas["personajes"]:
                                    self.pistas["personajes"].append(self.sospechoso)
                        else:
                            print("           No tengo informacion sobre ese sospechoso...")
                            self.respuestas["resp_sospechoso"] = "Sin informacion"
        
        #Tambien quiero retornar las respuestas de los turnos!!
        return self.pistas, self.respuestas, False




    


