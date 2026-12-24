class Teacher:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        can_teach_subjects: set[str],
    ) -> None:
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects: set[str] = set()


def create_schedule(subjects: set[str], teachers: list[Teacher]) -> list[Teacher] | None:
    uncovered = set(subjects)
    selected_teachers: list[Teacher] = []

    for teacher in teachers:
        teacher.assigned_subjects = set()

    while uncovered:
        best_teacher: Teacher | None = None
        best_cover: set[str] = set()

        for teacher in teachers:
            cover = teacher.can_teach_subjects & uncovered
            if not cover:
                continue

            if best_teacher is None:
                best_teacher = teacher
                best_cover = cover
            else:
                # Більше непокритих предметів; при рівності — менший вік
                if len(cover) > len(best_cover) or (
                    len(cover) == len(best_cover) and teacher.age < best_teacher.age
                ):
                    best_teacher = teacher
                    best_cover = cover

        if best_teacher is None:
            return None

        best_teacher.assigned_subjects = set(best_cover)
        selected_teachers.append(best_teacher)
        uncovered -= best_cover

    return selected_teachers


if __name__ == "__main__":
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {"Математика", "Фізика"}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {"Інформатика", "Математика"}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {"Фізика", "Інформатика"}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"  Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
