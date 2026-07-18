from abc import ABC, abstractmethod
import menu_dcclue
from funcion_decoradora import validar_input
#Esto sera el menu de inicio (objeto)

class Menu_inicio_rep: #basicamente para mostrar el menu de inicio
    def __init__(self):
        self.opcion = -1 #para iniciars

    @validar_input  #rezemos pa q funcione
    def jugar(self): #creando menu inicio bonis
        print("\n"*25)
        print("                           ╔══════════════════════════════╗")
        print("                                   🔍  DCClue")
        print("                           ╚══════════════════════════════╝")

        print("\n")
        print("                           Bienvenid@, detective 🕵️")
        print("\n")
        print("                           [0] 📖 Instrucciones")
        print("                           [1] 🎮 Nueva partida")
        print("                           [2] 💾 Cargar partida")
        print("                           [3] ❌ Salir")
        print("\n")
        print("                           Selecciona una opción:")
        print("\n"*8)
        return ["0","1","2","3"]



#y este lo hacemos abstractooooo

class Menu_inicio(Menu_inicio_rep, ABC):
    
    @abstractmethod
    def accion(self):
        pass
    
class Instrucciones(Menu_inicio):
    def accion(self):
        print("\n"*4)
        #esto lo implemente yo pq lo senti necesario, eso si le pregunte a la IA que me hiciera el texto de las instrucciones :)
        print("""
        🔍 ¡Bienvenid@ a DCClue!

        Tu misión es resolver el misterio:
        descubrir quién fue el culpable, qué arma utilizó
        y en qué habitación ocurrió el crimen.

        🎲 En cada turno lanzarás los dados para moverte por las habitaciones.
        Allí podrás interactuar con personajes y hacer preguntas para obtener pistas.

        ❗ Importante:
        No todos los personajes responderán todo.
        La cantidad de respuestas dependerá del tipo de personaje
        y de la habitación en la que se encuentren.

        🕵️ Puedes preguntar sobre:
        - Sospechosos
        - Armas
        - Habitaciones

        📌 Usa la información para descartar opciones
        y acercarte a la verdad.

        ⚠️ Solo tienes UNA oportunidad para acusar.
        Si fallas... pierdes.

        ¡Buena suerte, detective!
""")
        print("\n")
        print("        Aprete enter para volver")

        tecla = input()
        return

class Carga_Partida(Menu_inicio):

    def accion(self, historial, respuestas):
        pass
        self.historial = historial 
        self.respuestas = respuestas    
        print("\n"*25)
        print("                     👤 Cargar partida")
        print("                     Ingresa tu nombre de detective:")
        print("\n"*15)
        self.usuario_existente = input()
        self.historial_usuario = {} #luego lo pasamos a una lista
        for dicc in self.historial:
                if dicc["usuario"] == self.usuario_existente:
                    self.historial_usuario["usuario"] = dicc["usuario"]
                    self.historial_usuario["habitacion_actual"] = dicc["habitacion_actual"]
                    self.historial_usuario["num_rondas"] = int(dicc["num_rondas"])
                    self.lista_personajes = dicc["dicc_personajes"].split(":")
                    self.dicc_personajes = []
                    for i in range(5):
                        i = i*5
                        self.diccionario = { "nombre": self.lista_personajes[i], "tipo": self.lista_personajes[i+1], "resp_oficina": self.lista_personajes[i+2],
                                     "resp_sala": self.lista_personajes[i+3], "resp_patio": self.lista_personajes[i+4] }
                        self.dicc_personajes.append(self.diccionario)
                    self.historial_usuario["dicc_personajes"] = self.dicc_personajes
                    self.dicc_armas = []
                    self.lista_armas = dicc["dicc_armas"].split(":")
                    self.dicc_armas = []
                    for i in range(int(len(self.lista_armas)/2)):
                        i = i*2
                        self.diccionario = {"nombre": self.lista_armas[i], "tipo": self.lista_armas[i+1]} 
                        self.dicc_armas.append(self.diccionario)
                    self.historial_usuario["dicc_armas"] = self.dicc_armas
                    self.lista_habitaciones = dicc["dicc_habitaciones"].split(":")
                    self.dicc_habitaciones = [] 
                    for i in range(6):
                        i = i*3
                        self.diccionario = {"nombre": self.lista_habitaciones[i], "tipo": self.lista_habitaciones[i+1], "pasaje_secreto": self.lista_habitaciones[i+2]}
                        self.dicc_habitaciones.append(self.diccionario)
                    self.historial_usuario["dicc_habitaciones"] = self.dicc_habitaciones
                    self.historial_usuario["cant_pistas"] = int(dicc["cant_pistas"])
                    self.lista_solucion = dicc["solucion"].split(":")
                    self.historial_usuario["solucion"] = {"personaje": self.lista_solucion[0], "arma": self.lista_solucion[1], "habitacion": self.lista_solucion[2]}
                    
                    if not len(dicc["pistas_personajes"]) == 0:
                        self.personajes_descartados = dicc["pistas_personajes"].split(":")
                    else:
                        self.personajes_descartados = []
                    if not len(dicc["pistas_armas"]) == 0:
                        self.armas_descartadas = dicc["pistas_armas"].split(":")
                    else:
                        self.armas_descartadas = []
                    if not len(dicc["pistas_habitaciones"]) == 0:
                        self.habitaciones_descartadas = dicc["pistas_habitaciones"].split(":")
                    else:
                        self.habitaciones_descartadas = []

                    self.historial_usuario["pistas"] = {"personajes": self.personajes_descartados, "armas": self.armas_descartadas, "habitaciones": self.habitaciones_descartadas}
                    self.lista_pistas = dicc["dicc_pistas"].split(":")
                    self.dicc_pistas = []
                    for i in range(5): 
                        i = i*5
                        self.diccionario = {"nombre_personaje": self.lista_pistas[i], "tipo_personaje": self.lista_pistas[i+1],
                                             "pista_personaje": self.lista_pistas[i+2], "pista_arma": self.lista_pistas[i+3],
                                               "pista_habitacion": self.lista_pistas[i+4]}
                        self.dicc_pistas.append(self.diccionario)
                    self.historial_usuario["dicc_pistas"] = self.dicc_pistas
                    #TENEMOS DATOS
                    self.dicc_respuestas = []
                    for resp in respuestas:
                        if resp["usuario"] == self.usuario_existente:
                            self.diccionario = {"num_ronda": resp["num_ronda"], "personaje_presente": resp["personaje_presente"],
                                                 "habitacion_actual": resp["habitacion_actual"], "resp_habitacion": resp["resp_habitacion"],
                                                 "sospechoso":resp["sospechoso"], "resp_sospechoso": resp["resp_sospechoso"], "arma": resp["arma"], 
                                                 "resp_arma": resp["resp_arma"]}
                            self.dicc_respuestas.append(self.diccionario)
                    self.historial_usuario["respuestas"] = self.dicc_respuestas
                 
                    return True, self.historial_usuario
        print("\n"*25)
        print("                   No existe ese nombre de detective...")
        print("\n")
        print("                   Presione enter para retroceder")
        print("\n"*15)
        tecla = input()
        return False, ""

class Crea_Nueva_partida(Menu_inicio):
    def __init__(self):
        #esto tampoco esta con decorador, pq lo hice en el init ups
        print("\n"*20)
        print("                    👤 Crear nuevo jugador")
        print("\n")
        print("                    Ingresa tu nombre de detective:")
        print("                    (Máx. 15 caracteres, solo letras y/o numeros)")
        print("\n"*15)
         #pidamos el nombre usuario con requisitos
        self.usuario = input()
        t = True
        while t: #para asegurarse algo valido
            if self.usuario.isalnum() and len(self.usuario) <= 15:
                t = False
            else:
                print("Ups 😅 nombre inválido, intenta de nuevo")
                self.usuario = input()

        #Tenemos que crea archivo de pistas
        #self.archivo y crearlo
    def accion(self):
        self.objeto = menu_dcclue.Menu_dcclue(self.usuario, "Todavia no estas en ninguna habitacion") #aca tenemos el obj menu dcclue
     
        return self.objeto
        #nos vamos a menu dcclue y con usuario, y que empiece con habitacion vacia--> "Todavia no estas en ninguna habitacion"
        #aca podriamos retornar el menu dccclue al main.py


class Cerrar_programa(Menu_inicio):
    def accion(self):
        print("\n"*20)
        print("\n                                   🔍 Cerrando caso...")
        print("\n")
        print("                                     El misterio quedará sin resolver... por ahora.")
        print("                                     Hasta pronto, detective 🕵️")
        print("\n"*15)
        
        return False #para que salga del while de jugando en main
        
        
    #aqui debemos cerrar programa con algun mensajito