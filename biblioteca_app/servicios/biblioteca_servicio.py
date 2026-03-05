# biblioteca_app/servicios/biblioteca_servicio.py

from biblioteca_app.modelos.libro import Libro
from biblioteca_app.modelos.usuario import Usuario


class BibliotecaServicio:
    """
    Servicio: lógica de negocio del sistema.
    Administra:
    - Colección de libros disponibles (dict: ISBN -> Libro).
    - Usuarios registrados (dict: ID -> Usuario).
    - Préstamos y devoluciones.
    Requisitos:
    - dict para libros disponibles.
    - set para IDs únicos de usuarios.
    """

    def __init__(self):
        self.__libros_disponibles = {}  # ISBN -> Libro (diccionario obligatorio)
        self.__usuarios = {}            # ID -> Usuario
        self.__ids_usuarios = set()     # set obligatorio

    # -----------------------
    # Libros
    # -----------------------
    def agregar_libro(self, titulo: str, autor: str, categoria: str, isbn: str) -> str:
        isbn = isbn.strip()
        if not isbn:
            return "❌ ISBN inválido."
        if isbn in self.__libros_disponibles:
            return "❌ Ya existe un libro disponible con ese ISBN."

        libro = Libro(titulo, autor, categoria, isbn)
        self.__libros_disponibles[isbn] = libro
        return "✅ Libro agregado correctamente."

    def quitar_libro(self, isbn: str) -> str:
        isbn = isbn.strip()
        if isbn in self.__libros_disponibles:
            del self.__libros_disponibles[isbn]
            return "✅ Libro quitado del catálogo."
        return "❌ No existe un libro disponible con ese ISBN (puede estar prestado o no registrado)."

    def buscar_libros(self, criterio: str, valor: str) -> list:
        """
        Buscar por: 'titulo', 'autor', 'categoria'
        Retorna una lista de Libros encontrados (solo disponibles).
        """
        criterio = criterio.strip().lower()
        valor = valor.strip().lower()

        if criterio not in ("titulo", "autor", "categoria"):
            return []

        resultados = []
        for libro in self.__libros_disponibles.values():
            if criterio == "titulo" and valor in libro.titulo.lower():
                resultados.append(libro)
            elif criterio == "autor" and valor in libro.autor.lower():
                resultados.append(libro)
            elif criterio == "categoria" and valor in libro.categoria.lower():
                resultados.append(libro)

        return resultados

    def listar_libros_disponibles(self) -> list:
        return list(self.__libros_disponibles.values())

    # -----------------------
    # Usuarios
    # -----------------------
    def registrar_usuario(self, nombre: str, user_id: str) -> str:
        user_id = user_id.strip()
        if not user_id:
            return "❌ ID inválido."

        if user_id in self.__ids_usuarios:
            return "❌ Ya existe un usuario con ese ID."

        usuario = Usuario(nombre, user_id)
        self.__usuarios[user_id] = usuario
        self.__ids_usuarios.add(user_id)
        return "✅ Usuario registrado correctamente."

    def dar_baja_usuario(self, user_id: str) -> str:
        user_id = user_id.strip()
        if user_id not in self.__usuarios:
            return "❌ No existe ese usuario."

        usuario = self.__usuarios[user_id]
        if len(usuario.libros_prestados) > 0:
            return "❌ No se puede dar de baja: el usuario aún tiene libros prestados."

        del self.__usuarios[user_id]
        self.__ids_usuarios.remove(user_id)
        return "✅ Usuario dado de baja correctamente."

    def obtener_usuario(self, user_id: str):
        return self.__usuarios.get(user_id.strip())

    # -----------------------
    # Préstamos / Devoluciones
    # -----------------------
    def prestar_libro(self, isbn: str, user_id: str) -> str:
        isbn = isbn.strip()
        user_id = user_id.strip()

        usuario = self.__usuarios.get(user_id)
        if not usuario:
            return "❌ Usuario no encontrado."

        libro = self.__libros_disponibles.get(isbn)
        if not libro:
            return "❌ Libro no disponible (no existe o ya está prestado)."

        # Lógica de negocio: pasa de disponibles -> prestados del usuario
        usuario.prestar(libro)
        del self.__libros_disponibles[isbn]
        return "✅ Préstamo realizado con éxito."

    def devolver_libro(self, isbn: str, user_id: str) -> str:
        isbn = isbn.strip()
        user_id = user_id.strip()

        usuario = self.__usuarios.get(user_id)
        if not usuario:
            return "❌ Usuario no encontrado."

        libro = usuario.devolver_por_isbn(isbn)
        if not libro:
            return "❌ El usuario no tiene prestado ese libro."

        # Regresa a disponibles
        self.__libros_disponibles[libro.isbn] = libro
        return "✅ Devolución realizada con éxito."

    def listar_prestados_usuario(self, user_id: str) -> list:
        usuario = self.__usuarios.get(user_id.strip())
        if not usuario:
            return []
        return usuario.libros_prestados