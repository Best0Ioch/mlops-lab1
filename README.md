MLOps Lab 1: Bank Marketing Classification

Виконав студент групи ТР-51мп Козурак Трифон

1. Опис проекту

Метою роботи є побудова повного MLOps pipeline для задачі класифікації клієнтів банку на основі Bank Marketing Dataset.

Задача: передбачити, чи підпишеться клієнт на депозит (y).

У роботі реалізовано:

структуру ML-проекту
контроль версій (Git)
версіонування даних (DVC)
відстеження експериментів (MLflow)
ML pipeline
відтворюваність результатів
2. Датасет
Джерело: UCI Bank Marketing Dataset
Формат: CSV (; як роздільник)
Target:
yes → 1
no → 0

Обробка:

One-hot encoding категоріальних ознак
Розділення на train/test (80/20)
3. Моделі
Основна модель:
XGBoost Classifier
Альтернативні:
Logistic Regression
Random Forest
4. Структура проекту
mlops-lab1/
├── data/
│   ├── raw/            # сирі дані (DVC)
│   └── processed/      # оброблені дані
├── models/             # збережені моделі
├── src/
│   ├── train.py        # експерименти
│   ├── pipeline.py     # pipeline
│   └── train_pipeline.py
├── dvc-storage/        # remote DVC
├── mlruns/             # MLflow експерименти
├── requirements.txt
├── README.md
└── .gitignore
5. Повна інструкція запуску (Windows 11, PowerShell)
5.1 Клонування
git clone 
5.2 Віртуальне середовище
python -m venv venv
venv\Scripts\activate
5.3 Встановлення залежностей
pip install -r requirements.txt
5.4 Отримання даних (DVC)
dvc pull
5.5 Запуск MLflow
mlflow ui

Відкрити в браузері:
http://localhost:5000

5.6 Запуск експериментів
python src/train.py
5.7 Запуск pipeline
python src/train_pipeline.py
6. Експерименти

Було проведено:

3 експерименти XGBoost
2 експерименти Logistic Regression
2 експерименти Random Forest

Всі результати логуються в MLflow:

параметри
метрики
моделі
7. Найкраща модель

(заповнити після запуску)

Модель: XGBoost
Accuracy: [значення]
Run ID: [з MLflow]
8. Відтворюваність

Для повного відтворення:

git clone ...
pip install -r requirements.txt
dvc pull
python src/train.py

Гарантія відтворюваності забезпечується:

фіксованими random_state
DVC версіями даних
MLflow логами
requirements.txt
9. Типові помилки та рішення
 Помилка: DVC file is git-ignored

Причина:
.gitignore блокує .dvc файли

Рішення:

data/raw/*
!data/raw/*.dvc
 Помилка: CSV читається неправильно

Причина:
не враховано роздільник

Рішення:

pd.read_csv(..., sep=';')
MLflow не відкривається

Рішення:

mlflow ui --port 5001
 ModuleNotFoundError

Рішення:

p DVC pull не працює

Причина:
remote не налаштований

Рішення:

dvc remote add -d myremote dvc-storage
dvc pull
10. Відповіді на контрольні питання
1. Що таке MLOps?

MLOps — це підхід, який об'єднує ML та DevOps для автоматизації життєвого циклу моделей.

2. Чому Git не підходить для великих даних?

Git неефективний для:

великих файлів
бінарних даних

Рішення: DVC

3. Що зберігається у .dvc файлах?
хеш (MD5)
розмір
шлях до файлу
4. Компоненти MLflow
Tracking
Projects
Models
Registry
5. Що таке Pipeline?

Pipeline — це послідовність:

preprocessing
модель

Перевага: уникнення data leakage

6. Чому важливо розділяти data/raw і processed?
raw = незмінні дані
processed = змінені

Це забезпечує:

контроль
відтворюваність
7. Як отримати проект і дані?
git clone ...
dvc pull
8. Як відтворити стару модель?
git checkout <commit>
dvc checkout
9. Вплив гіперпараметрів
n_estimators → точність ↑ але довше
max_depth → ризик переобучення
11. Висновок

Було реалізовано повний MLOps pipeline з:

Git
DVC
MLflow
Pipeline

Найкращу точність показала модель XGBoost.