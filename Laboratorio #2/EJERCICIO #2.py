#Segundo Ejercicio
import math
class AlgebraVectorial:
    def __init__(self, x1=0, y1=0, x2=0, y2=0):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
    def prod_punto(self):
        return self.x1*self.x2 + self.y1*self.y2
    def norma(self, x, y):
        return (x*x + y*y)**0.5
    def es_perp1(self):
        suma = self.norma(self.x1+self.x2, self.y1+self.y2)
        resta = self.norma(self.x1-self.x2, self.y1-self.y2)
        return suma == resta
    def es_perp2(self):
        d1 = self.norma(self.x1-self.x2, self.y1-self.y2)
        d2 = self.norma(self.x2-self.x1, self.y2-self.y1)
        return d1 == d2
    def es_perp3(self):
        return self.prod_punto() == 0
    def es_perp4(self):
        izq = self.norma(self.x1+self.x2, self.y1+self.y2)**2
        der = self.norma(self.x1, self.y1)**2 + self.norma(self.x2, self.y2)**2
        return izq == der
    def es_paralela1(self):
        if self.x2 != 0:
            k = self.x1 / self.x2
            return self.y1 == k * self.y2
        return False
    def es_paralela2(self):
        return (self.x1*self.y2 - self.y1*self.x2)==0
    def proy(self):
        p = self.prod_punto()
        nb = self.norma(self.x2, self.y2)**2
        t = p / nb
        return (t*self.x2, t*self.y2)
    def comp(self):
        p = self.prod_punto()
        nb = self.norma(self.x2, self.y2)
        return p / nb
v = AlgebraVectorial(2, 3, 4, 5)
print("Perp 1:", v.es_perp1())
print("Perp 2:", v.es_perp2())
print("Perp 3:", v.es_perp3())
print("Perp 4:", v.es_perp4())
print("Paralela 1:", v.es_paralela1())
print("Paralela 2:", v.es_paralela2())
px, py = v.proy()
print(f"Proyeccion: ({px:.2f}, {py:.2f})")
print(f"Componente: {v.comp():.2f}")































