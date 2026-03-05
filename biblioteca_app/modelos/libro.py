# biblioteca_app/modelos/libro.py

class Libro:
    """
    Modelo: representa un libro dentro del sistema.
    Requisitos:
    - Título y autor almacenados como una tupla (inmutable).
    - Categoría.
    - ISBN único.
    """

    def __init__(self, titulo: str, autor: str, categoria: str, isbn: str):
        self.__titulo_autor = (titulo.strip(), autor.strip())  # tupla inmutable
        self.__categoria = categoria.strip()
        self.__isbn = isbn.strip()

    # Encapsulación con propiedades (solo lectura)
    @property
    def titulo_autor(self) -> tuple:
        return self.__titulo_autor

    @property
    def titulo(self) -> str:
        return self.__titulo_autor[0]

    @property
    def autor(self) -> str:
        return self.__titulo_autor[1]

    @property
    def categoria(self) -> str:
        return self.__categoria

    @property
    def isbn(self) -> str:
        return self.__isbn

    def __str__(self) -> str:
        return f"ISBN: {self.__isbn} | '{self.titulo}' - {self.autor} | Categoría: {self.__categoria}"