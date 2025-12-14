
# Домашнее задание 3. ML‑деплой

### Что делает проект

- FastAPI‑сервис с эндпоинтами `/health` и `/predict`, версия модели берётся из `MODEL_VERSION`.  
- Модель: RandomForest на Iris, сохраняется в `model.pkl`.[web:22][web:31]  
- Сервис упакован в Docker, развернут двумя инстансами (blue/green) за Nginx.  
- Nginx распределяет трафик 50/50 между версиями (Canary 50/50).[web:93][web:94]  
- GitHub Actions (`.github/workflows/deploy.yml`) автоматически собирает и пушит Docker‑образ на каждый `push` в `main`.[web:7][web:19]

### Запуск локально
python train.py
docker build -t ml-service:v1.0.0 .
docker build -t ml-service:v1.1.0 .
docker compose up -d

Проверка:

curl http://localhost/health
curl -X POST http://localhost/predict
-H "Content-Type: application/json"
-d '{"x":[5.1,3.5,1.4,0.2]}'

### Стратегия деплоя (Canary 50/50)

- `blue`: образ `ml-service:v1.0.0`, `MODEL_VERSION=v1.0.0`.  
- `green`: образ `ml-service:v1.1.0`, `MODEL_VERSION=v1.1.0`.  
- `nginx.conf`:

upstream ml_app {
server blue:8080 weight=1;
server green:8080 weight=1;
}

Клиент ходит только на `http://localhost`, Nginx отправляет запросы на обе версии поровну.[web:93][web:94]

### Мониторинг и логи

- `/health` возвращает `{"status": "ok", "version": "..."}` для проверки живости и версии модели.  
- `/predict` возвращает предсказание и версию модели.  
- Логи (`logging` в `main.py`) пишут вызовы `/health` и `/predict` с версией модели; просматриваются через:
docker logs <blue-container>
docker logs <green-container>

