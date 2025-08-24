# 📦 QR Generator API (FastAPI + Segno)

API для генерации **QR-кодов** с помощью [FastAPI](https://fastapi.tiangolo.com/) и [Segno](https://segno.readthedocs.io/).  
Поддерживаются разные типы QR-кодов (URL, Email, WiFi, Geo) и кастомизация стилей через **query-параметры**.

---

## 🚀 Запуск

### 1. Клонировать репозиторий
```bash
git clone https://github.com/KenArsen/generate_qr_code.git
cd generate_qr_code.git
```

### 2. Установка зависимостей

#### Вариант A: С помощью uv (рекомендуется)
```bash
uv sync
```

#### Вариант B: Обычное виртуальное окружение
```bash
# Создать виртуальное окружение
python -m venv venv

# Активировать окружение
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt
```

### 3. Запуск сервера

#### С uv:
```bash
uv run uvicorn main:app --reload
```

#### С обычным окружением:
```bash
uvicorn main:app --reload
```

Сервер будет доступен по адресу:
```
http://127.0.0.1:8000
```

Документация Swagger:
```
http://127.0.0.1:8000/docs
```

---

## 📌 Доступные эндпоинты

### 1. POST /qr/url
Генерация QR-кода для URL.

**Пример запроса:**
```json
{
  "url": "https://github.com"
}
```

### 2. POST /qr/email
QR-код для Email (mailto).

**Пример запроса:**
```json
{
  "email": "test@example.com",
  "subject": "Hello",
  "body": "This is a test"
}
```

### 3. POST /qr/wifi
QR-код для WiFi-подключения.

**Пример запроса:**
```json
{
  "ssid": "MyWiFi",
  "password": "12345678",
  "security": "WPA",
  "hidden": false
}
```

### 4. POST /qr/geo
QR-код для геолокации.

**Пример запроса:**
```json
{
  "lat": 40.7128,
  "lon": -74.0060,
  "alt": 10
}
```

---

## 🎨 Стилизация QR-кода (query-параметры)

Каждый эндпоинт поддерживает кастомизацию стиля:

| Параметр | Тип | По умолчанию | Описание |
|----------|-----|--------------|----------|
| `scale` | int | 5 | Масштаб QR-кода (размер модулей) |
| `border` | int | 4 | Толщина рамки в модулях |
| `light` | str | "white" | Цвет фона QR-кода |
| `dark` | str | "black" | Цвет основного узора |
| `data_light` | str | null | Цвет светлых данных (если нужен отдельный цвет) |
| `data_dark` | str | null | Цвет тёмных данных (если нужен отдельный цвет) |
| `angle` | float | null | Поворот QR-кода в градусах |
| `expand` | bool | true | Увеличивать размер при повороте |

**Пример запроса с кастомизацией:**
```
POST /qr/url?scale=10&border=2&dark=blue&light=yellow&angle=45
```

---

## 📂 Структура проекта

```
.
├── main.py          # Основной код FastAPI-приложения
├── pyproject.toml   # Конфигурация проекта и зависимости (для uv)
├── requirements.txt # Зависимости (для pip)
├── uv.lock         # Lockfile зависимостей
└── README.md        # Документация
```

---

## 🛠️ Используемые технологии

- **uv** — современный менеджер пакетов и проектов для Python
- **FastAPI** — быстрый веб-фреймворк
- **Segno** — генератор QR-кодов  
- **Uvicorn** — ASGI-сервер