# Быстрая инструкция по запуску

## Шаг 1: Backend (Django)

```bash
cd backend

# Активируйте виртуальное окружение
.venv\Scripts\activate  # Windows
# или
source .venv/bin/activate  # Linux/Mac

# Установите зависимости (если еще не установлены)
pip install -r requirements.txt

# Выполните миграции
python manage.py migrate

# Создайте суперпользователя
python manage.py create_superuser --username admin --password admin

# Загрузите данные из JSON
python manage.py load_articles

# Запустите сервер
python manage.py runserver
```

Backend будет доступен на http://localhost:8000

## Шаг 2: Frontend (Astro)

В новом терминале:

```bash
cd frontend

# Установите зависимости (если еще не установлены)
npm install

# Запустите dev сервер
npm run dev
```

Frontend будет доступен на http://localhost:4321

## Проверка работы

1. Откройте http://localhost:4321 - должен отобразиться блог
2. Откройте http://localhost:8000/admin - войдите с admin/admin
3. Проверьте переключатель темы в правом верхнем углу
4. Проверьте гамбургер-меню на мобильных устройствах (уменьшите окно браузера)

## Добавление новых статей

1. Войдите в админку Django: http://localhost:8000/admin
2. Перейдите в Articles
3. Нажмите "Add Article"
4. Заполните все поля и сохраните

## Troubleshooting

### CORS ошибки
Убедитесь, что django-cors-headers установлен и настроен в settings.py

### API не отвечает
Проверьте, что Django сервер запущен на порту 8000

### Изображения не отображаются
Убедитесь, что MEDIA_URL и MEDIA_ROOT настроены правильно в settings.py

