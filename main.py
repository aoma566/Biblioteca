# biblioteca_app/main.py

from biblioteca_app.servicios.biblioteca_servicio import BibliotecaServicio


def mostrar_menu():
    print("\n" + "=" * 55)
    print("📚 SISTEMA DE BIBLIOTECA DIGITAL (Arquitectura por Capas)")
    print("=" * 55)
    print("1) Añadir libro")
    print("2) Quitar libro")
    print("3) Registrar usuario")
    print("4) Dar de baja usuario")
    print("5) Prestar libro")
    print("6) Devolver libro")
    print("7) Buscar libros (título/autor/categoría)")
    print("8) Listar libros prestados a un usuario")
    print("9) Listar libros disponibles")
    print("0) Salir")


def main():
    servicio = BibliotecaServicio()

    # Datos iniciales opcionales (sirve como evidencia de creación de objetos)
    servicio.agregar_libro("Clean Code", "Robert C. Martin", "Programación", "ISBN-001")
    servicio.agregar_libro("Python Crash Course", "Eric Matthes", "Programación", "ISBN-002")
    servicio.registrar_usuario("Anderson", "U-001")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            isbn = input("ISBN: ")
            print(servicio.agregar_libro(titulo, autor, categoria, isbn))

        elif opcion == "2":
            isbn = input("ISBN del libro a quitar: ")
            print(servicio.quitar_libro(isbn))

        elif opcion == "3":
            nombre = input("Nombre del usuario: ")
            user_id = input("ID del usuario: ")
            print(servicio.registrar_usuario(nombre, user_id))

        elif opcion == "4":
            user_id = input("ID del usuario a dar de baja: ")
            print(servicio.dar_baja_usuario(user_id))

        elif opcion == "5":
            isbn = input("ISBN del libro: ")
            user_id = input("ID del usuario: ")
            print(servicio.prestar_libro(isbn, user_id))

        elif opcion == "6":
            isbn = input("ISBN del libro: ")
            user_id = input("ID del usuario: ")
            print(servicio.devolver_libro(isbn, user_id))

        elif opcion == "7":
            print("Criterios: titulo | autor | categoria")
            criterio = input("Criterio: ")
            valor = input("Valor a buscar: ")
            resultados = servicio.buscar_libros(criterio, valor)
            if resultados:
                print("\n✅ Resultados encontrados:")
                for libro in resultados:
                    print(" -", libro)
            else:
                print("❌ No se encontraron libros disponibles con ese criterio.")

        elif opcion == "8":
            user_id = input("ID del usuario: ")
            prestados = servicio.listar_prestados_usuario(user_id)
            if prestados:
                print("\n📌 Libros prestados al usuario:")
                for libro in prestados:
                    print(" -", libro)
            else:
                print("❌ Usuario no existe o no tiene libros prestados.")

        elif opcion == "9":
            disponibles = servicio.listar_libros_disponibles()
            if disponibles:
                print("\n📚 Libros disponibles:")
                for libro in disponibles:
                    print(" -", libro)
            else:
                print("❌ No hay libros disponibles.")

        elif opcion == "0":
            print("Saliendo... 👋")
            break

        else:
            print("❌ Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()