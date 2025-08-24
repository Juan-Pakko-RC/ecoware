#START

# (AVANCE 1) Se crea la clase "Carta" de donde se desprenderán los demás objetos
class Carta:
    #Se conceden los atributos generales de cada carta y se inicializa el constructor
    def __init__(self, nombreCarta, puntosVida, ataque, defensa):
        self.nombreCarta = nombreCarta
        self.puntosVida = puntosVida
        self.ataque = ataque
        self.defensa = defensa

    #  (AVANCE 2) Definimos métodos
    def daño(self, objetivo): #Definimos un método para calcular el daño realizado
        return self.ataque - objetivo.defensa
    
    def estaVivo(self): #Definimos un método para verificar si una carta tiene o no puntos de vida para seguir en combate
        return self.puntosVida > 0 #Si sus Pdv son mayores a 0, sigue vivo y devuelve un TRUE, de lo contrario, FALSE
    
    def atacar(self, objetivo): #Definimos un método para realizar daño de una carta a otra
        daño = self.daño(objetivo) #Calculamos el daño
        objetivo.puntosVida = objetivo.puntosVida - daño #Calculamos la vida del enemigo

        #Imprimimos resultados
        print (self.nombreCarta, "ataca a", objetivo.nombreCarta)
        print (objetivo.nombreCarta, "Recibe daño: -", daño, "Pdv")

        #Añadimos una condición para verificar si la carta atacada sigue en juego o no
        if objetivo.estaVivo():
            print (objetivo.nombreCarta, "resiste el ataque, le quedan ", objetivo.puntosVida, "Pdv")
        else:
            print (objetivo.nombreCarta, "queda fuera de combate")

# (AVANCE 3) Creamos una Sub-Clase que refiera a las cartas de tipo Insecto
class Insecto(Carta):
    def __init__(self, nombreCarta, puntosVida, ataque, defensa):
        super().__init__(nombreCarta, puntosVida, ataque, defensa)
        pass

# (AVANCE 4) Definimos un método para el ciclo de combate entre cartas
def combate(cartaUno, cartaDos):
    while cartaUno.estaVivo() and cartaDos.estaVivo():
        cartaUno.atacar(cartaDos)
        cartaDos.atacar(cartaUno)

#Creamos una carta de tipo Insecto

#Mantis Warrior
mantisWarrior = Insecto ("Mantis Warrior", 25, 7, 1)

#Se crean tres cartas como ejemplo, tomadas del archivo "main"

#Eco Bot
ecoBot = Carta ("Eco Bot", 30, 5, 3)

#Green Guard
greenGuard = Carta ("Green Guard", 30, 4, 4)

#Solar Sentry
solarSentry = Carta ("Solar Sentry", 35, 6, 2)

#Creamos un dummy (maniquí de pruebas) objetivo para las pruebas de daño
dummy = Carta ("Mad Dummy", 50, 0, 5)

#PRUEBA 1 DEL MÉTODO DE ATAQUE (FUNCIONAL)
#print (solarSentry.atacar(dummy))

#PRUEBA 1 DEL CICLO DE ATAQUE ENTRE CARTAS (FUNCIONAL)
combate(mantisWarrior, solarSentry)







#END