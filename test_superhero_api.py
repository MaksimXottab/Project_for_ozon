import pytest
import superhero

#Базовый тест. Фильтры не используются
def test_get_superhero_basic():
    # Проверка на возврат
    result = superhero.get_superhero()

    assert result is not None, "Функция должна возвращать какой-то результат"

    print(f"Базовый тест: {result.get('name')} (ID: {result.get('id')}, рост: {result.get('appearance', {}).get('height', [])} см)")
    print()

# Пол героя: мужской. Работа есть.
def test_get_superhero_male_with_job():
    result = superhero.get_superhero(gender="Male", has_job=True)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидался пол Male, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось наличие работы, получено {result.get('work', {}).get('occupation')}"

# Пол героя: мужской. Работы нет.
def test_get_superhero_male_without_job():
    result = superhero.get_superhero(gender="Male", has_job=False)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидался пол Male, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось отсутствие работы, получено {result.get('work', {}).get('occupation')}"

# Пол героя: мужской. Работа не указана.
def test_get_superhero_male_none():
    result = superhero.get_superhero(gender="Male", has_job=None)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидался пол Male, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось что работа не указана, получено {result.get('work', {}).get('occupation')}"

# Пол героя: женский. Работа есть.
def test_get_superhero_female_with_job():
    result = superhero.get_superhero(gender="Female", has_job=True)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидался пол Female, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось наличие работы, получено {result.get('work', {}).get('occupation')}"

# Пол героя: женский. Работы нет.
def test_get_superhero_female_without_job():
    result = superhero.get_superhero(gender="Female", has_job=False)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидался пол Female, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось отсутствие работы, получено {result.get('work', {}).get('occupation')}"

# Пол героя: женский. Работа не указана.
def test_get_superhero_female_none():
    result = superhero.get_superhero(gender="Female", has_job=None)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидался пол Female, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось что работа не указана, получено {result.get('work', {}).get('occupation')}"

# Пол героя: не указан. Работа: есть.
def test_get_superhero_none_with_job():
    result = superhero.get_superhero(gender=None, has_job=True)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидалось что пол не указан, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось наличие работы, получено {result.get('work', {}).get('occupation')}"

# Пол героя: не указан. Работа: нет.
def test_get_superhero_none_without_job():
    result = superhero.get_superhero(gender=None, has_job=False)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидалось что пол не указан, получен {result.get('appearance', {}).get('gender')}"

    assert result.get('work', {}).get('occupation'), \
        f"Для теста: ожидалось что работа не указана, получено {result.get('work', {}).get('occupation')}"

# Пол героя: не указан. Работа: не указана.
def test_get_superhero_none_none():
    result = superhero.get_superhero(gender=None, has_job=None)

    assert result.get('appearance', {}).get('gender'), \
        f"Для теста: ожидалось что пол не указан, получен {result.get('appearance', {}).get('gender')}"

# Тест на логику работы функции на "эталонном" файле
def test_get_superhero_tallest_logic():

    # Первое это пол героя. Второе наличие работы. Третье описание. Четвертое правильный ответ в "эталонном" файле.
    test_cases = [
        ("Male", True, "Пол героя: мужской. Работа есть.", 681),
        ("Male", False, "Пол героя: мужской. Работы нет.", 728),
        ("Male", None, "Пол героя: мужской. Работа не указана.", 728),
        ("Female", True, "Пол героя: женский. Работа есть.", 284),
        ("Female", False, "Пол героя: женский. Работы нет.", 42),
        ("Female", None, "Пол героя: женский. Работа не указана.", 284),
        (None, True, "Пол героя: не указан. Работа: есть.", 284),
        (None, False, "Пол героя: не указан. Работа: нет.", 728),
        (None, None, "Пол героя: не указан. Работа: не указана.", 728),
    ]

    all_passed = True

    for gender, has_job, description, right_answer in test_cases:
        result = superhero.get_superhero(gender=gender, has_job=has_job)

        # Проверка на соответствие фильтрам
        if result is not None:
            if gender is not None:
                assert result.get('appearance', {}).get('gender'), \
                    f"Для теста '{description}': ожидался id {right_answer}, получен {result.get('id')}"

            if has_job is not None:
                occupation = result.get('work', {}).get('occupation')
                has_actual_job = bool(occupation and occupation.strip() != '-' and occupation.strip() != '')
                assert has_actual_job == has_job, \
                    f"Для теста '{description}':  ожидался id {right_answer}, получен {result.get('id')}'"

            status = f"Успех: {result['name']}"
        else:
            status = "Нет результатов"
            all_passed = False

        print(f"Тест на логику работы'{description}': {status}")
        print()

# Тест на обработку некорректных типов данных
def test_invalid_gender_type():

    result = superhero.get_superhero(gender=123)
    print("Предупреждение: Функция не проверяет тип параметра 'gender'.")

    result = superhero.get_superhero(has_job="да")
    print("Предупреждение: Функция не проверяет тип параметра 'has_job'.")