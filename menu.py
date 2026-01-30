
#Функция для выбора пола и наличия работы супергероя
def get_user_input():

    #Отрисовка шапки
    print("\n" + "=" * 50 +
          "ПОИСК САМОГО ВЫСОКОГО СУПЕРГЕРОЯ" +
          "=" * 50)

    #Отрисовка выбора пола
    print("\nВыберите пол супергероя:" +
            "\n1. Мужской" +
            "\n2. Женский" +
            "\n3. Не указан" +
            "\n4. Выход")

    gender_choice = input("Введите значение (1-4): ").strip()

    if gender_choice == '4':
        return None, None

    gender_map = {
        '1': 'Male',
        '2': 'Female',
        '3': '-',
    }

    if gender_choice not in gender_map:
        print("Ошибка. Не правильно введено значение.")
        gender = None
    else:
        gender = gender_map[gender_choice]


    #Отрисовква выбора наличия работы
    print("\nВыберите наличие работы:" +
          "\n1. С работой" +
          "\n2. Без работы" +
          "\n3. Выход")

    job_choice = input("Введите значение (1-3): ").strip()

    if job_choice == '3':
        return None, None

    job_map = {
        '1': True,
        '2': False,
    }

    if job_choice not in job_map:
        print("Ошибка. Не правильно введено значение.")
        has_job = None
    else:
        has_job = job_map[job_choice]

    return gender, has_job


#Функция для отрисовки результатов поиска
def display_result(result):
    print("\n" + "=" * 50 +
          "\nНайденные результаты\n" +
          "=" * 50)

    if not result:
        print("Героев, соответствующих этим критериям, найдено не было.")
        return

    print(f"Найден самый высокий герой:" +
          f"\nID: {result.get('id')}" +
          f"\nИмя: {result.get('name')}" +
          f"\nПолное имя: {result.get('biography', {}).get('fullName')}" +
          f"\nПол: {result.get('appearance', {}).get('gender')}" +
          f"\nРост: {result.get('appearance', {}).get('height', [])}" +
          f"\nЗанятость: {result.get('work', {}).get('occupation')}")
