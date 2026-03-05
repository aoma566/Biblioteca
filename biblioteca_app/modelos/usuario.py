# biblioteca_app/modelos/usuario.py

class Usuario:
    """
    Modelo: representa un usuario registrado.
    Requisitos:
    - Lista para almacenar los libros prestados.
    - ID único.
    """

    def __init__(self, nombre: str, user_id: str):
        self.__nombre = nombre.strip()
        self.__user_id = user_id.strip()
        self.__libros_prestados = []  # lista obligatoria

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def user_id(self) -> str:
        return self.__user_id

    @property
    def libros_prestados(self) -> list:
        # Devolvemos la lista (podrías devolver copia si quieres más control)
        return self.__libros_prestados

    def prestar(self, libro):
        """Agrega un libro a la lista de prestados."""
        self.__libros_prestados.append(libro)

    def devolver_por_isbn(self, isbn: str):
        """Quita un libro prestado por ISBN y lo retorna. Si no existe, retorna None."""
        isbn = isbn.strip()
        for i, libro in enumerate(self.__libros_prestados):
            if libro.isbn == isbn:
                return self.__libros_prestados.pop(i)
        return None

    def __str__(self) -> str:
        return f"Usuario: {self.__nombre} | ID: {self.__user_id} | Prestados: {len(self.__libros_prestados)}"