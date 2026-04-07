class Cancion:
    def __init__(self, titulo:str,autor:str):
        self.titulo = titulo
        self.autor = autor
    
    def get_titulo(self):
        return self.titulo
    def get_autor(self):
        return self.autor
    def set_titulo(self, nuevo_titulo):
        self.titulo = nuevo_titulo
    def set_autor(self, nuevo_autor):
        self.autor = nuevo_autor
    def __str__(self):
        return f"Cancion titulo: {self.titulo}, autor:{self.autor}"
        
cancion1 = Cancion("Rockstar","Pepe")
print(cancion1.get_titulo())
print(cancion1.get_autor())
cancion1.set_titulo("Cambiooo")
cancion1.set_autor("Duki")
print(cancion1)
