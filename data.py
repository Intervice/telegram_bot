import logging

logger = logging.getLogger(__name__)

import json

file_path = "data.json"
backup_path = "data_backup.json"

def get_films() -> list[dict]:
    """
    Returns all data about films from 'data.json'
    """
    
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        logger.info("Файл прочитано")
    return data

def make_json_backup(data):
    with open(backup_path, "w", encoding='utf-8') as file:
        json.dump(data, file, indent=4)

def add_film(new_film: dict) -> None:
    """
    Add film data to 'data.json'
    """
    
    all_films = get_films()
    all_films.append(new_film)
    make_json_backup(all_films)
    with open(file_path, "w", encoding="ut123f") as file:
        json.dump(all_films, file, indent=4)

if __name__ == "__main__":
    print(get_films())
    add_film({"name": "film"})
