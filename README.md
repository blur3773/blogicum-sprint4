# Блогикум

Учебный проект четвёртого спринта на Django. Пользователи ведут блог, прикрепляют изображения, планируют публикации и комментируют записи. Автор видит свои отложенные и снятые с публикации материалы в профиле. В лентах выводится по 10 записей.

## Локальный запуск с Python 3.12

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python blogicum/manage.py migrate
python blogicum/manage.py loaddata db.json
python blogicum/manage.py runserver
```

Загрузка демонстрационных данных нужна только для пустой базы. Откройте http://127.0.0.1:8000/ и зарегистрируйтесь. Письма восстановления пароля сохраняются в blogicum/sent_emails/. Загруженные изображения находятся в blogicum/media/. Настройки предназначены для локальной разработки.

## Проверка из корня проекта

```sh
python blogicum/manage.py check
python -m pytest
flake8 blogicum
```
