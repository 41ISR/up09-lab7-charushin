# Лабораторная работа №7 - Музыкальный блог на Astro + Django

Блог о хип-хоп культуре с фронтендом на Astro и бэкендом на Django REST Framework.

## Структура проекта

```
.
├── backend/          # Django бэкенд
│   ├── api/         # Приложение API
│   ├── backend/     # Настройки Django
│   └── manage.py
├── frontend/        # Astro фронтенд
│   ├── src/
│   │   ├── components/
│   │   ├── layouts/
│   │   ├── pages/
│   │   └── styles/
│   └── package.json
└── data.json        # Данные для загрузки в БД

```

## Установка и запуск

### Backend (Django)

1. Перейдите в папку backend:
```bash
cd backend
```

2. Создайте виртуальное окружение (если еще не создано):
```bash
python -m venv .venv
```

3. Активируйте виртуальное окружение:
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

5. Выполните миграции:
```bash
python manage.py migrate
```

6. Создайте суперпользователя:
```bash
python manage.py createsuperuser
# Или используйте команду:
python manage.py create_superuser --username admin --password admin --email admin@example.com
```

7. Загрузите данные из JSON:
```bash
python manage.py load_articles
```

8. Запустите сервер:
```bash
python manage.py runserver
```

Сервер будет доступен по адресу: http://localhost:8000
API: http://localhost:8000/api/articles/
Админка: http://localhost:8000/admin/

### Frontend (Astro)

1. Перейдите в папку frontend:
```bash
cd frontend
```

2. Установите зависимости:
```bash
npm install
```

3. Запустите dev сервер:
```bash
npm run dev
```

Сайт будет доступен по адресу: http://localhost:4321

## Функциональность

### Backend
- REST API для статей блога
- Админка Django для управления статьями
- Поддержка изображений (через Pillow)
- CORS настроен для работы с фронтендом

### Frontend
- Главная страница с последними статьями
- Страница со всеми статьями
- Страница детального просмотра статьи
- Переключатель темной/светлой темы
- Адаптивный дизайн с гамбургер-меню для мобильных устройств
- Интеграция с Django REST API

## API Endpoints

- `GET /api/articles/` - Список всех статей
- `GET /api/articles/{id}/` - Детали статьи

## Структура модели Article

- `title` - Название статьи (CharField, max_length=200)
- `desc` - Описание (TextField)
- `content` - Содержание статьи (TextField)
- `tags` - Теги через запятую (CharField, max_length=255)
- `created_at` - Дата создания (DateTimeField, auto_now_add)
- `author` - Автор (ForeignKey to User)
- `image` - Изображение (ImageField, опционально)

## Переменные окружения

Для фронтенда можно настроить URL API через переменную окружения:
```bash
PUBLIC_API_URL=http://localhost:8000/api
```

## Команды управления

### Django

- `python manage.py load_articles` - Загрузить статьи из data.json
- `python manage.py create_superuser` - Создать суперпользователя
- `python manage.py createsuperuser` - Стандартная команда Django

### Astro

- `npm run dev` - Запустить dev сервер
- `npm run build` - Собрать проект для продакшена
- `npm run preview` - Предпросмотр собранного проекта

## Особенности

- Темная/светлая тема сохраняется в localStorage
- Адаптивный дизайн для всех устройств
- Гамбургер-меню для мобильных устройств
- Поддержка изображений в статьях
- Fallback на статические данные если API недоступен
