"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f'"{self.titulo}" - {self.autor} ({self.anio}) | Estado: {estado}'


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        titulo_buscado = titulo.strip().lower()
        for libro in self.libros:
            if libro.titulo.strip().lower() == titulo_buscado:
                return libro
        return None


if __name__ == "__main__":
    # a. Crea una Biblioteca y tres objetos Libro diferentes.
    biblioteca = Biblioteca()
    libro1 = Libro("Harry Potter y la piedra filosofal", "J.K. Rowling", 1997)
    libro2 = Libro("Cenizas", "Ilsa J. Bick", 2011)
    libro3 = Libro("Magia de nieve y hielo", "Nerea Llanes", 2023)

    # b. Agrega los tres libros al catálogo.
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    # c. Busca un libro por su título, verifica que fue encontrado y muestra su información.
    buscado = biblioteca.buscar_por_titulo("Cenizas")
    print("c) Libro encontrado:", buscado is not None)
    if buscado is not None:
        print(" Información:", buscado.mostrar_info())

    # d. Préstalo, muestra nuevamente la información y comprueba que cambió a «Prestado».
    if buscado is not None:
        presto_ok = buscado.prestar()
        print("d) Primer préstamo realizado:", presto_ok)
        print(" Información tras prestar:", buscado.mostrar_info())
        print(" Comprobación 'Prestado':", "Prestado" in buscado.mostrar_info())

        # e. Intenta prestarlo otra vez: no debe producirse un segundo préstamo.
        segundo_prestamo = buscado.prestar()
        print("e) Segundo préstamo bloqueado:", not segundo_prestamo)
        print(" Información tras segundo intento:", buscado.mostrar_info())

        # f. Devuélvelo y comprueba que su estado es «Disponible».
        buscado.devolver()
        print("f) Información tras devolver:", buscado.mostrar_info())
        print(" Comprobación 'Disponible':", "Disponible" in buscado.mostrar_info())

    # g. Busca un título inexistente y comprueba que se obtiene None.
    inexistente = biblioteca.buscar_por_titulo("Título que no existe")
    print("g) Busqueda inexistente es None:", inexistente is None)

    def listar_disponibles(self):
        disponibles = []
        for libro in self.libros:
            if libro._disponible == True:
                disponibles.append(libro)
        return disponibles
    
    def prestar_por_tìtulo(tìtulo):
        libro = self.buscar_por_titulo(tìtulo)
        if libro is None:
            return False
        if libro.prestar() == True:
            return True
        return False
