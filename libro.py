class Persona:
    def __init__(self,nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido
class Autor(Persona):
    def __init__(self, nombre, apellido, libros_publicados):
        super().__init__(nombre, apellido)
        self.libros_pubnlicados = libros_publicados
        
class Libro:
    def __init__(self,titulo,autor,isbn,paginas,edicion,editorial,ciudad,pais,fecha_edicion):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.paginas = paginas
        self.edicion = edicion
        self.editorial = editorial
        self.ciudad = ciudad
        self.pais = pais
        self.fecha_edicion = fecha_edicion
    def get_titulo(self):
        return self._titulo

    def get_autor(self):
        return self._autor

    def get_isbn(self):
        return self._isbn

    def get_paginas(self):
        return self._paginas
    
    def set_titulo(self, titulo):
        self._titulo = titulo

    def set_autor(self, autor):
        self._autor = autor

    def set_paginas(self, paginas):
        self._paginas = paginas

  
    def mostrar_info(self):
        print(f"Título: {self.titulo} {self.edicion}a. edición")
        print(f"Autor: {self.autor.nombre},{self.autor.apellido}")
        print(f"ISBN: {self.isbn}")
        print(f"{self.editorial}, {self.ciudad} ({self.pais})")
        print(self.fecha_edicion)
        print(f"{self.paginas} páginas")
    
autor1 = Autor("Y. Daniel", "Liang", 10)
libro1 = Libro("Introduction to Java Programming",autor1,"0-13-031997-X",784,"3a.", "Prentice-Hall", "New Jersey","USA", "viernes 16 de noviembre de 2001")
libro1.mostrar_info()
