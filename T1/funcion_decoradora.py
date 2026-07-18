#queremos validar todos los inputs!! tambien queremos que se imprima el menu siempre con una vez el "seleccione valido...."


def validar_input(funcion):
    def afuera(*args): #para recibir el input() del usuario 
        t = True
        opciones = funcion(*args)  #aca valores en LISTA! aseguremosnos q sean strings... 
            #se imprimio el menu pq eso hace la funcion!
        input_usuario = input()
        while t: #esto es para asegurarse q puso algo valido
            if input_usuario.isdigit() and input_usuario in opciones:
                input_usuario = int(input_usuario)
                return input_usuario #aca la opcion para el main
            opciones = funcion(*args)
            print("Seleccione una accion valida:") #por si puso x cosa, esto se supone q se ve 1 vez
            input_usuario = input()
    return afuera

#funcionaaa gracias dios!!!
