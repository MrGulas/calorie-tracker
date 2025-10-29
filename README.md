# Project Structure
calorie_tracker/
│
├── app.py                 # главный Flask файл
├── requirements.txt       # список зависимостей
├── Procfile               # команда запуска на Render
├── .gitignore             # игнорируемые файлы для GitHub
├── README.md              # описание проекта (CS50 требует)
│
├── instance/              # для локальной базы данных SQLite
│   └── calorie.db
│
├── static/                # CSS, JS, изображения
│   ├── style.css
│   └── script.js
│
├── templates/             # HTML-шаблоны Jinja2
│   ├── layout.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
│
└── utils/                 # вспомогательные функции (опционально)
    └── calculations.py
