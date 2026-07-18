#menu acusacion y menu resultados, misma logica q los anteriores
from abc import ABC, abstractmethod
from funcion_decoradora import validar_input

class Menu_acusacion():
    def __init__(self, personaje, arma, habitacion, opcion, dicc_personajes, dicc_armas, dicc_habitaciones, dicc_personajes_jugador, pistas):
        self.personaje = personaje
        self.arma = arma
        self.habitacion = habitacion
        self.opcion = opcion
        self.dicc_personajes = dicc_personajes
        self.dicc_armas = dicc_armas
        self.dicc_habitaciones = dicc_habitaciones
        self.dicc_personajes_jugador = dicc_personajes_jugador
        self.pistas = pistas

    @validar_input
    def printear_acusacion(self):
        print("\n"*25)
        print("                    ╔══════════════════════════════╗")
        print("                        ⚖️  Acusación Final")
        print("                    ╚══════════════════════════════╝")

        print("\n                    🕵️ Ha llegado el momento de la verdad...")
        print("                    Solo tienes UNA oportunidad.\n")

        print("                    ─── Tu acusación ───\n")

        print(f"                    🧍 Sospechoso: {self.personaje}")
        print(f"                    🔪 Arma: {self.arma}")
        print(f"                    🏠 Habitación: {self.habitacion}")

        print("\n                    ─── Acciones ───\n")

        print("                    [0] 🧍 Elegir sospechoso")
        print("                    [1] 🔪 Elegir arma")
        print("                    [2] 🏠 Elegir habitación")
        print("                    [3] ⚖️ Confirmar acusación")

        print("\n                    [4] 🔙 Volver")

        print("\n                    ⚠️ Si te equivocas, perderás la partida.")
        print("\n                    ¿Qué deseas hacer, detective?")

        print("                    → ", end="")
        print("\n"*3)
        return ["0", "1", "2", "3", "4"]

    def accion(self):
        while True:
            self.opcion = self.printear_acusacion()
            if self.opcion in [0,1,2]:
                elegir = Elegir(self.personaje, self.arma, self.habitacion, self.opcion, self.dicc_personajes, self.dicc_armas, self.dicc_habitaciones, self.dicc_personajes_jugador, self.pistas)
                self.personaje = elegir.personaje
                self.arma = elegir.arma
                self.habitacion = elegir.habitacion #actualizandooo pal menu
            elif self.opcion == 3:
                return "3"
            elif self.opcion == 4:
                return "4"


class Elegir(Menu_acusacion):
    def __init__(self,personaje, arma, habitacion, opcion, dicc_personajes, dicc_armas, dicc_habitaciones, dicc_personajes_jugador, pistas):
        super().__init__(personaje,arma,habitacion,opcion, dicc_personajes, dicc_armas, dicc_habitaciones, dicc_personajes_jugador, pistas) #queremos cambiar los argumentos en la clase madre segun input usuario
        self.dicc_personajes_jugador = dicc_personajes_jugador
        self.pistas = pistas
        if opcion == 0:
            lista_personajes = []
            for i in range(6):
                if self.dicc_personajes_jugador[i]["nombre"] in self.pistas["personajes"]:
                    pass
                else:
                    lista_personajes.append(self.dicc_personajes_jugador[i]["nombre"])
            print("\n"*30)
            print(f"                             Personajes: {lista_personajes}")
            print("\n")
            print("                             Realize acusacion de posible sospecho:") #opciones agregar!
            print("\n"*8)
            self.personaje = input()

        if opcion == 1:
            lista_armas = []
            for i in range(len(dicc_armas)):
                if self.dicc_armas[i]["nombre"] in self.pistas["armas"]:
                    pass
                else:
                    lista_armas.append(self.dicc_armas[i]["nombre"])
            print("\n"*30)
            print(f"                             Armas: {lista_armas}")
            print("\n")
            print("                             Realize acusacion de posible arma:")
            print("\n"*8)
            self.arma = input()

        if opcion == 2:
            lista_habitaciones = []
            for i in range(6):
                if self.dicc_habitaciones[i]["nombre"] in self.pistas["habitaciones"]:
                    pass
                else:
                    lista_habitaciones.append(dicc_habitaciones[i]["nombre"])
            print("\n"*30)
            print(f"                             Habitaciones: {lista_habitaciones}")
            print("\n")
            print("                             Realize acusacion de posible habitacion:")
            print("\n"*8)
            self.habitacion = input()
        #ahora queremos que se vuelva a imprimir la cuestion de menu aaaAAAAAAA

    def accion(self):
        #aqui podemos hacer que vuelva la cuestion de menu
        pass

class Acusar(Menu_acusacion):
    def __init__(self, personaje, arma, habitacion, opcion,dicc_personajes, dicc_armas, dicc_habitaciones, solucion: list, dicc_personajes_jugador, pistas):
        super().__init__(personaje,arma,habitacion,opcion, dicc_personajes,dicc_armas,dicc_habitaciones, dicc_personajes_jugador, pistas)
        self.solucion = solucion
        self.pistas = pistas 

    
    def accion(self):

        if str(self.solucion["personaje"]).lower() == str(self.personaje).lower() and str(self.solucion["arma"]).lower() == self.arma.lower() and str(self.solucion["habitacion"]).lower() == self.habitacion.lower(): #que gano!
            self.estado = "ganado ¡Felicidades! :)"
        else:
            self.estado = "perdido. :("
        print("\n"*20)
        print("                                                      "+"-"*27)
        print("                                                         RESULTADOS DE PARTIDA")
        print("                                                      "+"-"*27)
        print("                                                       Has " + self.estado)
        print("\n")
        print(f"                                                      Le culpable fue {self.solucion["personaje"]} con {self.solucion["arma"]} en {self.solucion["habitacion"]}")
        print("\n")
        print("                                                      Acciones disponibles:")
        print("                                                      [0] Historial de consultas") 
        print("                                                      [1] Volver al menu de inicio")
        print("\n")
        print("                                                      Seleccione una accion:")
        print("\n"*8)
        self.opcion = input()
        t = True
        while t: #esto es para asegurarse q puso algo valido
            if self.opcion.isdigit() and self.opcion in "01":
                self.opcion = int(self.opcion)
                t = False
            else:
                print("Seleccione una accion valida:") #por si puso x cosa
                self.opcion = input()
        
        return self.opcion








        
