class Punto:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def eje_x(self):
        return self.x
    
    def eje_y(self):
        return self.y
    
    def impresion(self):
        return f"Punto {self.x}, {self.y}"
    
    def opuesto(self):
        return f"Punto {-self.x, -self.y}"
    
    def distancia_origen(self):
        return (self.x**2 + self.y **2) ** 0.5
    def __str__(self):
        return f"Punto({self.x}, {self.y})"
    
class Linea:
    def __init__(self, punto_a : Punto, punto_b:Punto):
        self.punto_a = punto_a
        self.punto_b = punto_b
        
    def mueve_derecha(self,distancia):
        #Accedo a la coordenada horizontal X
        self.punto_a.x += distancia
        self.punto_b.x += distancia
    
    def mueve_izquierda(self,distancia):
        self.punto_a.x -= distancia
        self.punto_b.x -= distancia
    
    def mueve_arriba(self, distancia):
        self.punto_a.y += distancia
        self.punto_b.y += distancia
    
    def mueve_abajo(self,distancia):
        self.punto_a.y -= distancia
        self.punto_b.y -= distancia
    
    def __str__(self):
        return "Línea: " + str(self.punto_a) + " , " + str(self.punto_b)


    
           
 # Ejercicio 2   
p1 = Punto(5,4)
p2 = Punto (3,3)
print(p1.eje_x())
print(p1.eje_y())
print(p1.impresion())
print(p1.opuesto())
print(p1.distancia_origen())
print(p1)
#Linea
linea1 = Linea(p1,p2)
print(linea1)
linea1.mueve_derecha(2)
print(linea1)
# linea1.mueve_izquierda(1)
# print(linea1)
# linea1.mueve_arriba(4)
# print(linea1)
# linea1.mueve_abajo(2)
# print(linea1)
        
    
    
    
    
        





        
        
    
    
        