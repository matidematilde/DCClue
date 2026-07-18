# Tarea 1: DCClue 
Autor : Matilde Campero Barros

## Consideraciones generales :octocat:

Descripción: 

El juego funciona al 100% bien. Se logra crear una partida nueva exitosamente, a traves de una buena lectura de los datos de los archivos necesarios (personajes,armas y habitaciones). El usuario puede realizar rondas y movimientos en el juego con logica. Se puede guardar partida y renaudar desde donde se habia dejado a traves de la creacion de archivos de historial.

Lo unico que podria fallar, que tengo bien considerado es que alguien ponga el mismo usuario que otro... ahi tomaria el historial del ultimo. Pero asumo que eso es dificil que pase.

Observacion:
Implemente la funcion decoradora(validar_input) la cual me valida que el input de el usuario este entre las opciones disponibles del menu y si no es asi, se imprime el menu de nuevo mostrando un mensaje de invalidacion de input, de tal forma que el mensaje aparezca solo 1 vez, no infinitas veces si se vuelve a equivocar el usuario y el menu no va quedando arriba.

### Cosas implementadas y no implementadas :white_check_mark: :x:


#### Archivos: 10 pts
##### ✅ Lectura de archivos
Al crear una nueva partida, el programa lee correctamente los archivos de personajes, habitaciones y armas con los cuales procedo a crear la solucion aleatoria y el archivo de pistas aleatorio a traves de creacion de listas random.
##### ✅ Guardar Partida
La partida se puede guardar correctamente desde el menu DCClue a traves de la creacion de dos archivos implementados por mi. El primer archivo se llama historial.csv donde se almacenan los datos necesarios para continuar la partida del usuario desde donde la habia dejado. Como se puede guardar infinitas veces la partida, al leer el archivo historial.csv, doy vuelta los datos (es decir, [::-1]) entonces tomo los ultimos datos del usuario para renaudar. El otro archivo, se llama respuestas.csv donde guardo solamente las respuestas de las rondas del usuario para cuando cuando el usuario renaude partida, estas respuestas se puedan ver en la opcion de historial del menu DCClue.

Decidi hacer dos archivos, ya que asi no tengo tantas variables en un solo archivo y queda mas ordenado, ademas como guarde ambos archivos como diccionarios, se me hacia mas facil poder retomar las variables al renaudar partida.

Esto es porque tengo la variable historial que es un diccionario con todo lo necesario para guardar la partida (datos de historial.csv), y dentro de ese diccionario existe la KEY--> "respuestas" que a su ves es una lista con diccionarios de todas las repuestas de las rondas (datos de respuestas.csv)

Graficamente:
historial = [{"usuario": "", "habitacion": "", "solucion": "", ..., "respuestas": "[{diccionarios_con_respuestas}]"}]

Redundante seria mencionar que al renaudar partida, vuelves al estado en donde habias guardado la partida, es decir... misma habitacion, mismo historial, etc.
#### Inicio de partida: 2 pts
##### ✅ Inicio de nueva partida
En el inicio de partida, el programa le pide al usuario un nombre de "detective" con max 15 caracteres (letras y/o numeros). EL programa valida correctamente el input, si no es valido, muestra mensaje mostrando el error.

Se procede a crear la triada solucion, el archivo_pistas aleatorio (el cual no contiene la solucion) y la variable historial.

Aca no implemente la funcion decoradora, ya que la funcion es solo de opciones de numeros.

##### Rondas y Movimiento 8 pts
##### ✅ Logica de dados
Cuando el usuario obta por la opcion de "lanzar los dados" en menu_dcclue, se crea una lista random de dos numeros del 1-6 y se va inmediatamente al Menu_turno. Decidi no hacer que fuera posible que los dados salgan iguales, porque al ir probando el juego por cuenta propia, se hacia muy lento esa opcion y bastante dificil de poder avanzar en el juego y posiblemente ganar. 

En este menu, aparece las opciones de habitaciones a las cuales se puede acceder con los numeros que salieron de los dados correspondientes cada uno a una habitacion.

Todas las habitaciones estan guardadas aleatoriamente en una variable lista, a su vez con diccionarios (dicc_habitaciones), por lo cual, a cada habitacion le corresponde un numero, para que tenga coherencia. 

En el Menu_turno, si esta la funcion decoradora validar_input().

##### ✅ Pasajes secretos
Si es que al entrar a una habitacion, esta tiene un pasaje secreto, aparecera en el menu_habitacion la opcion de ocupar el pasaje. 

El usuario puede ir y volver entre las dos habitaciones por el pasaje sin que cambie el personaje_presente.


##### Sistema de Consultas 10 pts
##### ✅ Realizar consulta
En el menu_habitacion, existe la posibilidad de consultar al personaje_presente, la cual te lleva a menu_consulta.

Al llegar al menu_consulta (el cual se imprime), aparece una hipotesis para la consulta compuesta de la habitacion_actual, arma y sospechoso. Existe la opcion de escoger la arma y sospechoso para ir actualizando la consulta al gusto del usuario.

Cuando se obta, por ejemplo, de escoger una arma, se muestra la lista de armas no descartadas para que el usuario pueda escribir su opcion de arma en la hipotesis (lo mismo con los personajes). Al escribir, arma o sospechoso, esta se actualiza en el menu_consulta. Son tres preguntas que el usuario le hace al personaje_presente--> habitacion_actual? arma? sospechoso?

Al obtar por la opcion de "realizar consulta", pasan cosas internamente antes de las respuestas. Primero, se escoge aleatoriamente las preguntas de la hipotesis a responder dependiendo de la cantidad de repuestas que puede responder el personaje_presente segun su "tipo" y "tipo de habitacion. Finalmente, la respuesta que tendra el personaje_presente dependera de las pistas que tiene, las cuales se crearon al inicio del juego.

Se imprime una conversacion entre usuario y personaje_presente.

Si es que el personaje_presente descarta habitacion, arma o sospechoso, esta se actualiza en la lista de descartados para cuando el usuario vuelva a consultar, no le aparecera en la lista cuando obte por una arma o sospechoso.

Si el usuario escribe en mayusculas o minisculas el personaje o arma, igual se acepta ya que transformo todo a lower()

Finalmente, al descartar algo, se actualiza una lista de pistas la cual se ocupa para la opcion de "Menu_pistas".

##### ✅ Respuestas no revelan culpable
Las respuestas no revelan al culpable ya que en la reparticion de pistas aleatorias, no se incluye la solucion. Entonces si se pregunta por la solucion, se respondera con "No tengo informacion".

Cabe mencionar que existe un personaje sin pistas debido a que no se puede poner la solucion, por lo que se queda corto, este personaje el usuario no sabe quien es e igual puede aparecer como personaje_presente, por lo cual se hace mas interesante el juego.
##### Descarte y Pistas 4 pts
##### ✅ Descarte se actualiza
Esto lo explique en "Realizar consulta".


##### ✅ Menu pistas muestra conteo
En Menu_habitacion existe la posibilidad de ir a Menu_pistas, donde se muestra un conteo de pistas_obtenidas y cant_pistas (totales). Se puede obtar por ver las pistas de habitaciones, armas o sospechosos descartados, la cual te muestra una lista que se va actualizando al obtener pistas en las consultas

##### ✅ Menu acusacion y consultas solo muestra descartes
Dentro del Menu_dcclue existe la opcion de "realizar acusacion" la cual te lleva al Menu_acusacion, parecido al Menu_consulta, aparece tu acusacion (hipotesis), la cual es interactiva ya que el usuario puede escribir arma, sospechoso y habitacion. Al obtar por escribir arma, sospechoso y habitacion, aparece una lista con los descartes.

Nuevamente, el usuario puede escribir en mayusculas o minusculas y da igual.


##### Acusacion y fin de juego 6pts
##### ✅ Acusacion final verifica las categorias
Al realizar la acusacion, se compara con la solucion.

##### ✅ Sistema implementado para victoria/derrota
Finalmente, dependiendo de si gano o perdio el jugador, aparecera un mensajito de:
"has perdido"/ "has ganado"

y las opciones de volver al Menu_inicio o ver el historial.

##### Menús, Robustez e Historial 6pts
##### ✅ Menus funcionan correctamente
Todos los menus funcionan correctamente.

Muchos menus, ocupan la funcion decoradora validar_input(), otros decidi que no por si tenian algo especial (como el del pasaje, por ejemplo)

##### OOP 14 pts
##### ✅ 5 requisitos minimos pedidos
Se cumplen los 5 requisitos minimos.

Polimorfismo y clases abstractas: Se implemento polimorfismo mediante la clase madre abstracta Menu_inicio. Esto permite que se invoque el metodo abstracto accion() en el flujo principal de main.py de manera generica y asi se ejecuta la opcion especifica del usuario segun la subclase correspondiente (Instrucciones, Cargar_partida, etc).

Herencia y multiherencia: Existe herencia en la mayor parte del juego. En casi todos los menus principales existe. Comentare el de Menu_inicio, el cual tiene multiherencia. Menu_inicio hereda de ABC y Menu_inici_rep. De Menu_inici_rep saca lo que se imprimira bonito y de ABC saca el permiso de que sea una clase abstracta. Asi me ahorre codigo y obligue a que las opciones del menu funcionen igual.

Estructura de datos: Utilice muchisimo los diccionarios para ordenar los personajes, armas y habitaciones.

Estructura compuesta: En la variable historial, como mencione, tengo una lista compuesta de un diccionario, donde a su vez en la KEY "respuestas, tengo otra lista como diccionarios segun cuantas rondas existan.

Decorador: Esto lo explique al principio del README, lo copio y pego de nuevo. Implemente la funcion decoradora(validar_input) la cual me valida que el input de el usuario este entre las opciones disponibles del menu y si no es asi, se imprime el menu de nuevo mostrando un mensaje de invalidacion de input, de tal forma que el mensaje aparezca solo 1 vez, no infinitas veces si se vuelve a equivocar el usuario y el menu no va quedando arriba.



##### ✅ Diagrama UML

El diagram UML, lo hice a mano y lo subi escaneado.


## Ejecución :computer:
El módulo principal de la tarea a ejecutar es  ```main.py```. Además se debe crear los siguientes archivos y directorios adicionales:
1. ```menu_de_inicio.py``` en ```T1```
2. ```historial.csv``` en ```T1```
3. ```respuestas.csv``` en ```T1```
4. ```menu_dcclue.py``` en ```T1```
5. ```menu_turno.py``` en ```T1```
6. ```archivo_pistas.csv``` en ```T1```
7. ```menu_acusacion.py``` en ```T1```
8. ```funcion_decoradora.py``` en ```T1```
9. ```personajes.csv``` en ```T1/data```
10. ```armas.csv``` en ```T1/data```
11. ```habitaciones.csv``` en ```T1/data```



## Librerías :books:
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```os```: ```función() / listdir```
2. ```csv```: ```función() / DictWriter, DictReader``` 
3. ```random```: ```función() / sample, randint```
4. ```abc```: ```función() / abc, abstrachmethod```

### Librerías propias
Por otro lado, los módulos que fueron creados fueron los siguientes:

1. ```menu_de_inicio```: Contiene a todas las opciones de menu inicio
2. ```menu_dcclue```: Contiene todo lo necesario para moverse en este menu
3. ```menu_turno```: Contiene a todo lo necesario para un turno
4. ```menu_acusacion```: Contiene todo lo necesario para realizar la acusacion
5. ```funcion_decoradora```: Contiene la funcion decoradora validar_input()

## Supuestos y consideraciones adicionales 
-------

Cada menu del juego, esta impreso bien bonito con ayuda de la IA. Debo recalcar que los habia hecho yo primero, pero luego le pedi a ChatGPT que me los "enchulara" y por eso tienen muchos emojis.


