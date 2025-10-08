import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# Проверяем статус-код
if response.status_code == 200:
    print(response.json())  # Выводим данные в JSON-формате
else:
    print(f"Ошибка: {response.status_code}")
