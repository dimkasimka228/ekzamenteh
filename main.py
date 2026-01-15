class InvalidGradeError(Exception):
    """виключення для некоректних даних."""
    pass


def calculate_scholarship(avg_grade: float, max_grade: float, base_amount: float) -> float:
    """
    розмір стипендії 

    Формула: (avg_grade / max_grade) * base_amount

    :param avg_grade: середній бал 
    :param max_grade: максимальний можливий бал
    :param base_amount: базове значення суми стипендії
    :return: розмір стипендії
    :raises InvalidGradeError: якщо дані некоректні
    """
    if avg_grade < 0 or max_grade <= 0 or base_amount <= 0 or avg_grade > max_grade:
        raise InvalidGradeError("Некоректні дані для розрахунку стипендії")

    return (avg_grade / max_grade) * base_amount


if __name__ == "__main__":
    try:
        avg = float(input("середній бал: "))
        max_g = float(input("макс бал: "))
        base = float(input("базова сума стипендії: "))

        scholarship = calculate_scholarship(avg, max_g, base)
        print(f"Розмір стипендії: {scholarship:.2f}")
    except InvalidGradeError as e:
        print(f"Помилка: {e}")
    except ValueError:
        print("Помилка: введіть числові значення")
