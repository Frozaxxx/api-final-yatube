# Финальный проект Yatube API

REST API социальной сети Yatube на Django REST Framework. Публикации,
комментарии и сообщества можно читать без входа. С JWT-токеном можно
публиковать записи, оставлять комментарии и подписываться на авторов.
Редактировать и удалять публикации и комментарии могут их авторы.

## Установка и запуск

Понадобится Python 3.10. Выполните в PowerShell:

```powershell
git clone https://github.com/Frozaxxx/api-final-yatube.git
cd api-final-yatube
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe .\yatube_api\manage.py migrate
.\venv\Scripts\python.exe .\yatube_api\manage.py createsuperuser
.\venv\Scripts\python.exe .\yatube_api\manage.py runserver
```

Документация доступна в [Redoc](http://127.0.0.1:8000/redoc/). Пользователей
и сообщества можно создавать в [админке Django](http://127.0.0.1:8000/admin/).

## Примеры запросов

```powershell
$api = 'http://127.0.0.1:8000/api/v1'

# Просмотреть публикации с пагинацией
Invoke-RestMethod "$api/posts/?limit=5&offset=0"

# Получить пару токенов. Подставьте имя и пароль своего пользователя
$login = @{ username = 'your_username'; password = 'your_password' }
$tokens = Invoke-RestMethod "$api/jwt/create/" -Method Post `
  -ContentType 'application/json' -Body ($login | ConvertTo-Json)
$headers = @{ Authorization = "Bearer $($tokens.access)" }

# Создать публикацию
$post = @{ text = 'Моя первая публикация' }
Invoke-RestMethod "$api/posts/" -Method Post -Headers $headers `
  -ContentType 'application/json' -Body ($post | ConvertTo-Json)

# Подписаться на другого пользователя и найти его среди своих подписок
$follow = @{ following = 'another_username' }
Invoke-RestMethod "$api/follow/" -Method Post -Headers $headers `
  -ContentType 'application/json' -Body ($follow | ConvertTo-Json)
Invoke-RestMethod "$api/follow/?search=another" -Headers $headers
```

Чтобы обновить токен доступа, отправьте `{"refresh": "<refresh>"}` на
`POST /api/v1/jwt/refresh/`. Чтобы проверить токен, отправьте
`{"token": "<token>"}` на `POST /api/v1/jwt/verify/`.

## Тесты

```powershell
.\venv\Scripts\python.exe -m pytest
```
