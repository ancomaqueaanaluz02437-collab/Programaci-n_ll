#Tercer Ejercicio
import math
class Vector3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __add__(self, otro):
        return Vector3D(
            self.x + otro.x,
            self.y + otro.y,
            self.z + otro.z
            )
    def __mul__(self, k):
        return Vector3D(
            self.x * k,
            self.y * k,
            self.z * k
            )
    def longitud(self):
        return (self.x*self.x + self.y*self.y + self.z*self.z)**0.5
    def normal(self):
        m = self.longitud()
        if m == 0:
            return Vector3D(0, 0, 0)
        return Vector3D(self.x/m, self.y/m, self.z/m)
    def prodEscalar(self, otro):
        return (self.x*otro.x + self.y*otro.y + self.z*otro.z)
    def prodVectorial(self, otro):
        return Vector3D(
            self.y*otro.z - self.z*otro.y,
            self.z*otro.x - self.x*otro.z,
            self.x*otro.y - self.y*otro.x
            )
    def ver(self):
        print(f"({round(self.x,2)}, {round(self.y,2)}, {round(self.z,2)})")
a = Vector3D(1, 2, 3)
b = Vector3D(4, 5, 6)
print("Suma:")
(a+b).ver()
print("Escalar:")
(a*2).ver()
print("Longitud:")
print(round(a.longitud(),2))
print("Normal:")
a.normal().ver()
print("Producto escalar:")
print(a.prodEscalar(b))
print("Producto vectorial:")
a.prodVectorial(b).ver()























        
        
