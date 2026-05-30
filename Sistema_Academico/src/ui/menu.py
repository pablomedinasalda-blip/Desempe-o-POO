from ..services.student_service import StudentService


class StudentMenu:
    """Interfaz de usuario del sistema"""

    def __init__(self):
        self.service = StudentService()

    # ========== UTILIDADES ==========
    def clear_screen(self):
        """Limpia pantalla"""
        print("\n" * 5)

    def pause(self):
        """Pausa el programa"""
        input("\nPresiona ENTER para continuar...")

    def get_input(self, message, input_type=str):
        """Obtiene entrada validada"""

        while True:

            try:
                value = input(message)

                if input_type == int:
                    return int(value)

                return value

            except ValueError:
                print("❌ Valor inválido")

    # ========== MENÚ ==========
    def show_menu(self):
        """Muestra menú principal"""

        self.clear_screen()

        print("=" * 50)
        print("🎓 SISTEMA DE GESTIÓN DE ESTUDIANTES")
        print("=" * 50)

        print("1. Ver todos los estudiantes")
        print("2. Buscar estudiante por ID")
        print("3. Agregar estudiante")
        print("4. Actualizar estudiante")
        print("5. Eliminar estudiante")
        print("6. Buscar estudiantes")
        print("7. Ver estadísticas")
        print("8. Búsqueda avanzada")
        print("9. Información del sistema")
        print("0. Salir")

        print("=" * 50)

    # ========== MOSTRAR DATOS ==========
    def display_students(self, students, title="ESTUDIANTES"):
        """Muestra lista de estudiantes"""

        print(f"\n📋 {title}")
        print("-" * 50)

        if not students:
            print("❌ No hay estudiantes para mostrar")
            return

        for student in students:
            print(student)

        print("-" * 50)
        print(f"Total: {len(students)} estudiantes")

    # ========== VER TODOS ==========
    def handle_view_all_students(self):
        """Muestra todos los estudiantes"""

        students = self.service.get_all_students()

        self.display_students(
            students,
            "LISTA DE ESTUDIANTES"
        )

    # ========== BUSCAR POR ID ==========
    def handle_search_by_id(self):
        """Busca estudiante por ID"""

        student_id = self.get_input(
            "🆔 Ingresa ID del estudiante: ",
            int
        )

        student = self.service.get_student_by_id(student_id)

        if student:
            print("\n✅ Estudiante encontrado:")
            print(student)

        else:
            print("❌ Estudiante no encontrado")

    # ========== AGREGAR ==========
    def handle_add_student(self):
        """Agrega estudiante"""

        print("\n➕ AGREGAR ESTUDIANTE")

        name = self.get_input("👤 Nombre: ")
        age = self.get_input("🎂 Edad: ", int)
        grade = self.get_input("📚 Grado: ")
        email = self.get_input("📧 Email: ")

        self.service.add_student(
            name,
            age,
            grade,
            email
        )

    # ========== ACTUALIZAR ==========
    def handle_update_student(self):
        """Actualiza estudiante"""

        print("\n✏️ ACTUALIZAR ESTUDIANTE")

        student_id = self.get_input(
            "🆔 ID del estudiante: ",
            int
        )

        student = self.service.get_student_by_id(student_id)

        if not student:
            print("❌ Estudiante no encontrado")
            return

        print("\n📋 Datos actuales:")
        print(student)

        print("\n⚠️ Deja vacío para no cambiar")

        name = input("👤 Nuevo nombre: ")
        age_input = input("🎂 Nueva edad: ")
        grade = input("📚 Nuevo grado: ")
        email = input("📧 Nuevo email: ")

        age = None

        if age_input.strip():
            try:
                age = int(age_input)
            except ValueError:
                print("❌ Edad inválida")
                return

        self.service.update_student(
            student_id,
            name if name.strip() else None,
            age,
            grade if grade.strip() else None,
            email if email.strip() else None
        )

    # ========== ELIMINAR ==========
    def handle_delete_student(self):
        """Elimina estudiante"""

        print("\n🗑️ ELIMINAR ESTUDIANTE")

        student_id = self.get_input(
            "🆔 ID del estudiante: ",
            int
        )

        student = self.service.get_student_by_id(student_id)

        if not student:
            print("❌ Estudiante no encontrado")
            return

        print("\n📋 Estudiante encontrado:")
        print(student)

        confirm = input(
            "\n⚠️ ¿Seguro que deseas eliminarlo? (s/n): "
        ).lower()

        if confirm == "s":
            self.service.delete_student(student_id)

        else:
            print("❌ Eliminación cancelada")

    # ========== BÚSQUEDA ==========
    def handle_search_students(self):
        """Busca estudiantes"""

        search_term = self.get_input(
            "🔎 Buscar: "
        )

        results = self.service.search_students(
            search_term
        )

        self.display_students(
            results,
            f"Resultados para '{search_term}'"
        )

    # ========== ESTADÍSTICAS ==========
    def show_statistics(self):
        """Muestra estadísticas"""

        stats = self.service.get_statistics()

        print("\n📊 ESTADÍSTICAS")
        print("-" * 50)

        print(f"👥 Total estudiantes: {stats.get('total', 0)}")

        if stats.get("total", 0) > 0:

            print(f"🎂 Edad promedio: {stats['avg_age']:.2f}")
            print(f"📉 Edad mínima: {stats['min_age']}")
            print(f"📈 Edad máxima: {stats['max_age']}")

            print("\n📚 Estudiantes por grado:")

            for grade, count in stats["grades"].items():
                print(f"   {grade}: {count}")

    # ========== INFORMACIÓN ==========
    def show_system_info(self):
        """Muestra información del sistema"""

        info = self.service.get_storage_info()

        print("\n💾 INFORMACIÓN DEL SISTEMA")
        print("-" * 50)

        print(f"📂 Archivo existe: {info.get('exists')}")

        if info.get("exists"):

            print(f"📁 Ruta: {info.get('path')}")
            print(f"📦 Tamaño: {info.get('size')} bytes")

    # ========== BÚSQUEDA AVANZADA ==========
    def handle_advanced_search(self):

        while True:

            print("\n🔎 BÚSQUEDA AVANZADA")
            print("1. Buscar por grado")
            print("2. Buscar por rango de edad")
            print("3. Buscar general")
            print("0. Volver")

            option = self.get_input(
                "🔍 Selecciona una opción: ",
                str
            )

            if option == "0":
                break

            elif option == "1":

                grade = self.get_input(
                    "📚 Grado: "
                )

                results = self.service.search_by_grade(
                    grade
                )

                self.display_students(
                    results,
                    f"Estudiantes del grado '{grade}'"
                )

            elif option == "2":

                min_age = self.get_input(
                    "📌 Edad mínima: ",
                    int
                )

                max_age = self.get_input(
                    "📌 Edad máxima: ",
                    int
                )

                results = self.service.search_by_age_range(
                    min_age,
                    max_age
                )

                self.display_students(
                    results,
                    f"Estudiantes entre {min_age} y {max_age} años"
                )

            elif option == "3":

                search_term = self.get_input(
                    "📝 Término de búsqueda: "
                )

                results = self.service.search_students(
                    search_term
                )

                self.display_students(
                    results,
                    f"Búsqueda: '{search_term}'"
                )

            else:
                print("❌ Opción inválida")

            if option != "0":
                self.pause()

    # ========== LOOP PRINCIPAL ==========
    def run(self):
        """Ejecuta el menú principal"""

        print("🚀 Iniciando Sistema de Gestión de Estudiantes...")

        try:

            while True:

                self.show_menu()

                option = self.get_input(
                    "🔍 Selecciona una opción: ",
                    str
                )

                if option == "0":
                    print("👋 ¡Hasta luego!")
                    break

                elif option == "1":
                    self.handle_view_all_students()

                elif option == "2":
                    self.handle_search_by_id()

                elif option == "3":
                    self.handle_add_student()

                elif option == "4":
                    self.handle_update_student()

                elif option == "5":
                    self.handle_delete_student()

                elif option == "6":
                    self.handle_search_students()

                elif option == "7":
                    self.show_statistics()

                elif option == "8":
                    self.handle_advanced_search()

                elif option == "9":
                    self.show_system_info()

                else:
                    print("❌ Opción inválida. Intenta de nuevo.")

                if option != "0" and option != "8":
                    self.pause()

        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")

        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
