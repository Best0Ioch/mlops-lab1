# MLOps Lab 1: Bank Marketing Classification

**Виконав:** Студент групи ТР-51мп Козурак Трифон

---

# 1. Опис проекту

Метою роботи є побудова повного **MLOps pipeline** для задачі класифікації клієнтів банку на основі Bank Marketing Dataset.

**Задача:** передбачити, чи підпишеться клієнт на депозит (`y`).

У роботі реалізовано:

* структура ML-проекту
* контроль версій (**Git**)
* версіонування даних (**DVC**)
* відстеження експериментів (**MLflow**)
* ML pipeline
* відтворюваність результатів

---

# 2. Датасет

* Джерело: UCI Bank Marketing Dataset
* Формат: CSV (`;` як роздільник)

**Target:**

* `yes → 1`
* `no → 0`

**Обробка даних:**

* One-hot encoding категоріальних ознак
* Розділення на train/test (80/20)

---

# 3. Моделі

## Основна модель:

* XGBoost Classifier

## Альтернативні моделі:

* Logistic Regression
* Random Forest

---

# 4. Структура проекту

```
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
```

---

# 5. Повна інструкція запуску (Windows 11, PowerShell)

## 5.1 Клонування

```
git clone https://github.com/USERNAME/mlops-lab1.git
cd mlops-lab1
```

---

## 5.2 Віртуальне середовище

```
python -m venv venv
venv\Scripts\activate
```

---

## 5.3 Встановлення залежностей

```
pip install -r requirements.txt
```

---

## 5.4 Отримання даних (DVC)

```
dvc pull
```

---

## 5.5 Запуск MLflow

```
mlflow ui
```

Відкрити в браузері:
http://localhost:5000

---

## 5.6 Запуск експериментів

```
python src/train.py
```

---

## 5.7 Запуск pipeline

```
python src/train_pipeline.py
```

---

# 6. Експерименти

Було проведено:

* 3 експерименти XGBoost
* 2 експерименти Logistic Regression
* 2 експерименти Random Forest

Всі результати логуються в **MLflow**:

* параметри
* метрики
* моделі

---

# 7. Результати

| Модель              | Параметри                  | Accuracy   |
| ------------------- | -------------------------- | ---------- |
| XGBoost             | n_estimators=100, depth=5  | [0.908879796527701] |
| XGBoost             | n_estimators=200, depth=5  | [0.9081057171292712] |
| XGBoost             | n_estimators=100, depth=10 | [0.9047882339931439] |
| Logistic Regression | C=1.0                      | [0.9002543403737697] |
| Logistic Regression | C=0.5                      | [0.8994802609753401] |
| Random Forest       | n_estimators=100           | [0.9045670684507354] |
| Random Forest       | n_estimators=200           | [0.9058940617051864] |

---

# 8. Найкраща модель

* Модель: **XGBoost**
* Accuracy: [908879796527701]


---

# 9. Відтворюваність

Для повного відтворення:

```
git clone ...
pip install -r requirements.txt
dvc pull
python src/train.py
```

Відтворюваність забезпечується:

* фіксованими `random_state`
* DVC версіями даних
* MLflow логами
* requirements.txt

---

# 10. Типові помилки та рішення

## ❌ DVC file is git-ignored

Причина: `.gitignore` блокує `.dvc` файли

Рішення:

```
data/raw/*
!data/raw/*.dvc
```

---

## ❌ CSV читається неправильно

Рішення:

```
pd.read_csv(..., sep=';')
```

---

## ❌ MLflow не відкривається

```
mlflow ui --port 5001
```

---

## ❌ ModuleNotFoundError

```
pip install -r requirements.txt
```

---

## ❌ dvc pull не працює

```
dvc remote add -d myremote dvc-storage
dvc pull
```

---

# 11. Відповіді на контрольні питання

**1. Що таке MLOps?**
MLOps — це підхід, який поєднує ML та DevOps для автоматизації життєвого циклу моделей.

**2. Чому Git не підходить для великих даних?**
Git неефективний для великих і бінарних файлів → використовується DVC.

**3. Що зберігається у .dvc файлах?**

* хеш
* розмір
* шлях до файлу

**4. Компоненти MLflow:**

* Tracking
* Projects
* Models
* Registry

**5. Що таке Pipeline?**
Pipeline — це послідовність preprocessing + модель.
Запобігає data leakage.

**6. Чому розділяють raw і processed?**
Для контролю та відтворюваності.

**7. Як отримати проект?**

```
git clone ...
dvc pull
```

**8. Як відтворити стару модель?**

```
git checkout <commit>
dvc checkout
```

**9. Вплив гіперпараметрів:**

* `n_estimators` → точність ↑, час ↑
* `max_depth` → ризик перенавчання

---

# 12. Висновок

Було реалізовано повний MLOps pipeline з використанням:

* Git
* DVC
* MLflow
* Pipeline

Найкращу якість показала модель **XGBoost**.
