import requests

# Список доступних категорій для перевірки
categories = ["animal", "career", "celebrity", "dev", "explicit", "fashion", 
              "food", "history", "money", "movie", "music", "political", 
              "religion", "science", "sport", "travel"]

print(f"Доступні категорії: {', '.join(categories)}")

# Умова 1: Програма повинна приймати з клавіатури будь-яку категорію
user_category = input("Введіть категорію: ").strip().lower()

if user_category in categories:
    # Умова 2 & 3: Категорія у змінній робить API динамічним
    # Використовуємо Chuck Norris API, оскільки воно підтримує ці категорії
    url = f"https://api.chucknorris.io/jokes/random?category={user_category}"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        # Умова 4: Парсуємо потрібні елементи з JSON у об'єкт
        data = response.json()
        
        # Витягуємо потрібні дані
        category_name = data.get("categories")[0]
        created_at = data.get("created_at")
        joke_text = data.get("value")
        
        # Умова 5: Виводимо дані з об'єкта в консоль
        print("\n--- Результат запиту ---")
        print(f"Категорія: {category_name}")
        print(f"Дата створення: {created_at}")
        print(f"Анекдот: {joke_text}")
    else:
        print("Помилка при отриманні даних з API.")
else:
    print("Помилка: такої категорії не існує у списку.")