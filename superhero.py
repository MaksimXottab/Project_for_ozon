import requests


def get_superhero(gender = None, has_job = None):

    #Подключение и получение файла с героями
    try:
        response = requests.get("https://akabab.github.io/superhero-api/api/all.json")
        http_status = response.raise_for_status()
        heroes = response.json()
    except requests.exceptions.RequestException as exception:
        print(f"Ошибка при загрузке файла с данными о героях {exception}")
        return None

    tallest_hero = None
    max_height = 0

    #Поиск героя по заданным параметрам
    for hero in heroes:
        if check_gender(gender, hero):
            continue

        if check_job(has_job, hero):
            continue

        height_str = hero.get('appearance', {}).get('height', [])
        if isinstance(height_str, list) and len(height_str) > 0:
            try:
                height_value = 30.48 * float(height_str[0].replace("'", "."))
            except ValueError:
                continue
        else:
            continue

        if height_value > max_height:
            max_height = height_value
            tallest_hero = hero

    return tallest_hero

def check_gender(gender, hero):
    return gender is not None and \
        hero.get('appearance', {}).get('gender') != gender

def check_job(has_job, hero):
    if has_job is None:
        return False

    occupation = hero.get('work', {}).get('occupation', '')
    return (occupation and occupation.strip() != '-' and occupation.strip() != '') != has_job