# Инструкция по развертыванию на Render.com

## Быстрое развертывание (2-3 минуты)

### Шаг 1: Загрузите проект на GitHub

1. Создайте новый репозиторий на GitHub (https://github.com/new)
   - Название: `pvz-order-system`
   - Сделайте его публичным
   - НЕ добавляйте README, .gitignore или лицензию

2. Загрузите код:
```bash
cd pvz_order_system
git remote add origin https://github.com/ВАШ_USERNAME/pvz-order-system.git
git branch -M main
git push -u origin main
```

### Шаг 2: Разверните на Render.com

1. Зайдите на https://render.com и зарегистрируйтесь (бесплатно)

2. Нажмите "New +" → "Web Service"

3. Подключите ваш GitHub репозиторий

4. Настройте параметры:
   - **Name**: pvz-order-system
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --chdir src --bind 0.0.0.0:$PORT main:app`
   - **Plan**: Free

5. Нажмите "Create Web Service"

6. Подождите 3-5 минут пока идет развертывание

7. Ваше приложение будет доступно по адресу: `https://pvz-order-system.onrender.com`

## Альтернатива: Развертывание на Railway.app

1. Зайдите на https://railway.app

2. Нажмите "Start a New Project" → "Deploy from GitHub repo"

3. Выберите ваш репозиторий

4. Railway автоматически определит настройки из `Procfile`

5. Приложение будет развернуто автоматически

## Альтернатива: Развертывание на Heroku

1. Установите Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

2. Выполните команды:
```bash
cd pvz_order_system
heroku login
heroku create pvz-order-system
git push heroku main
heroku open
```

## Примечания

- Все платформы предоставляют бесплатный план
- Приложение будет доступно 24/7
- Данные сохраняются в файле на сервере
- HTTPS включен автоматически
