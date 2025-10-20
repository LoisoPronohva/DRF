1-Загрйзить файлы на компьютер
2-Запустить проект (мною тестилось в PyCharm, интерпритатор Python 3.13)
3-Установить зависимости (я использовал команды pip install --upgrade pip, pip install -r requirements.txt)
4-Выполнить миграции (python manage.py makemigrations, python manage.py migrate)
5-Создать суперпользователя (мною был создан: login - admin, password - 1)
6-Запустить сервер (python manage.py runserver)
7-Запустить браузер, проверить работоспособность ссылок:
http://127.0.0.1:8000/
http://127.0.0.1:8000/admin/
http://127.0.0.1:8000/api/advertisements/