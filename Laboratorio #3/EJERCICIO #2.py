#Segundo Ejercicio
import random
class Juego:
    def __init__(self, vidas):
        self.numeroDeVidas = vidas
        self.record = 0
    def reiniciaPartida(self):
        print("\n--- Nueva partida ---")
    def actualizaRecord(self):
        self.record = self.record + 1
        print("Record actual:", self.record)
    def quitaVida(self):
        self.numeroDeVidas = self.numeroDeVidas - 1
        if self.numeroDeVidas > 0:
            print("Vidas restantes:", self.numeroDeVidas)
            return True
        else:
            print("Juego terminado")
            return False

class JuegoAdivinaNumero(Juego):
    def __init__(self, vidas):
        super().__init__(vidas)
    def validaNumero(self, n):
        if n >= 0 and n <= 10:
            return True
        else:
            print("Numero invalido")
            return False
    def juega(self):
        self.reiniciaPartida()
        secreto = random.randint(0, 10)
        activo = True
        while activo:
            n = int(input("Ingresa numero (0-10): "))
            if self.validaNumero(n) == False:
                continue
            if n == secreto:
                print("Correcto")
                self.actualizaRecord()
                break
            else:
                if n > secreto:
                    print("Mas pequeño")
                else:
                    print("Mas grande")

                activo = self.quitaVida()
        if activo == False:
            print("El numero era:", secreto)

class JuegoAdivinaPar(JuegoAdivinaNumero):
    def validaNumero(self, n):
        if n >= 0 and n <= 10:
            if n % 2 == 0:
                return True
            else:
                print("Debe ser PAR")
                return False
        else:
            print("Fuera de rango")
            return False

class JuegoAdivinaImpar(JuegoAdivinaNumero):
    def validaNumero(self, n):
        if n >= 0 and n <= 10:
            if n % 2 != 0:
                return True
            else:
                print("Debe ser IMPAR")
                return False
        else:
            print("Fuera de rango")
            return False

class Aplicacion:
    def main(self):
        a = JuegoAdivinaNumero(3)
        b = JuegoAdivinaPar(3)
        c = JuegoAdivinaImpar(3)
        print("\nJuego Normal")
        a.juega()
        print("\nJuego Par")
        b.juega()
        print("\nJuego Impar")
        c.juega()
app = Aplicacion()
app.main()







