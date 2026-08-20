# Крестики-нолики

Простая игра «Крестики-нолики» на Flask.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python app.py
```

Открой `http://localhost:5000` в браузере.

## API

- `GET /` — текущее состояние игры
- `POST /move` — сделать ход (тело: `{"position": 0}`)
- `POST /reset` — сбросить игру
