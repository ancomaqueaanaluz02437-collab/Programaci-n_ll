#Primer Ejercicio
import math
class MiPunto:
    def __init__(self, x=0, y=0):
        self.__x = float(x)
        self.__y = float(y)
    def getX(self):
        return self.__x
    def getY(self):
        return self.__y
    def distancia(self, otro):
        dx = self.getX() - otro.getX()
        dy = self.getY() - otro.getY()
        return math.sqrt(dx*dx + dy*dy)
    def distancia_xy(self, x, y):
        dx = self.__x - x
        dy = self.__y - y
        return math.sqrt(dx*dx + dy*dy)
p1 = MiPunto()
p2 = MiPunto(10, 30.5)
d = p1.distancia(p2)
print("Punto 1:", p1.getX(), p1.getY())
print("Punto 2:", p2.getX(), p2.getY())
print("Distancia:", round(d, 2))





