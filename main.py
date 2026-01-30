import superhero
import menu

if __name__ == "__main__":
    print("Добро пожаловать в поисковую систему супергероев!" +
          "\nЗдесь вы можете найти самого высокого героя в соответствии с заданными критериями.")

    while True:
        gender, has_job = menu.get_user_input()

        if gender is None and has_job is None:
            print("\nБлагодарю за использование программы! До свидания!")
            break

        result = superhero.get_superhero(gender, has_job)

        menu.display_result(result)

        print("\n" + "-" * 50)

        continue_flag = False

        while True:
            continue_choice = input("Вы хотите выполнить новый поиск? (да/нет): ").strip().lower()

            if continue_choice in ['да', 'д']:
                continue_flag = True
                break
            elif continue_choice in ['нет', 'н']:
                print("\nБлагодарю вас за использование программы! До свидания!")
                break
            else:
                print("\nОшибка ввода. Попробуйте снова.")
                continue

        if not continue_flag:
            break