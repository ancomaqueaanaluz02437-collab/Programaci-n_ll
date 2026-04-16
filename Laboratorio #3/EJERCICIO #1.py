#Primer Ejercicio
import random
class Juego:
    def __init__(self, vidas):
        self.numeroDeVidas = vidas
        self.record = 0
    def reiniciaPartida(self):
        print("----- Nueva partida -----")
    def actualizaRecord(self):
        self.record = self.record + 1
        print("Nuevo record:", self.record)
    def quitaVida(self):
        self.numeroDeVidas = self.numeroDeVidas - 1
        if self.numeroDeVidas > 0:
            print("Te quedan", self.numeroDeVidas, "vidas")
            return True
        else:
            print("Sin vidas")
            return False

class JuegoAdivinaNumero(Juego):
    def __init__(self, vidas):
        super().__init__(vidas)
    def juega(self):
        self.reiniciaPartida()
        num = random.randint(0, 10)
        print("Adivina el numero (0 - 10)")
        vivo = True
        while vivo == True:
            x = int(input("Ingresa numero: "))
            if x == num:
                print("Ganaste")
                self.actualizaRecord()
                vivo = False
            else:
                if x > num:
                    print("Es menor")
                else:
                    print("Es mayor")
                vivo = self.quitaVida()
        if vivo == False and x != num:
            print("El numero era:", num)

class Aplicacion:
    def main(self):
        j = JuegoAdivinaNumero(3)
        j.juega()
app = Aplicacion()
app.main()































