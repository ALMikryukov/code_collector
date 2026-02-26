Вот полный файл `README.md` с объединенным содержимым:

```markdown
# 📦 Code Collector Utility

Утилита для сбора всего кода из проекта в один текстовый файл. Полезно для анализа кода, создания документации или подготовки кода для отправки в AI-ассистенты.

[![Python Version](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-windows%20%7C%20linux%20%7C%20macos-lightgrey)]()

## ✨ Особенности

- 🌍 **Кроссплатформенность** — работает на Windows, Linux и macOS
- 📁 **Рекурсивный обход** — автоматически сканирует все поддиректории
- 🚫 **Умное игнорирование** — пропускает venv, node_modules, __pycache__, .git и другие служебные директории
- 📊 **Статистика обработки** — показывает количество файлов, директорий и общий размер
- 🔧 **Гибкая настройка** — множество опций для кастомизации
- 📝 **Поддержка кодировок** — автоматически определяет и сохраняет кодировку файлов
- 📋 **Отдельный список файлов** — сохраняет перечень всех обработанных файлов

## 🚀 Установка

1. Скачайте файл `collector.py`
2. Убедитесь, что установлен Python 3.6 или выше
3. Дополнительные зависимости не требуются

```bash
# Проверка версии Python
python --version
# или
python3 --version
```

## 📖 Использование

### Базовое использование

```bash
# Linux / macOS
python3 collector.py /home/user/project

# Windows
python collector.py C:\Users\user\project
```

### Сохранить в файл с другим именем

```bash
python collector.py /path/to/project -o project_code.txt
```

### Указать конкретные расширения

```bash
python collector.py /path/to/project -e .py .js .html .css
```

### Игнорировать дополнительные директории

```bash
python collector.py /path/to/project --ignore-dirs temp logs cache

python collector.py /home/tbdbj/mikryukov/post-moderation-service --ignore-dirs reports reports_old
```

### Полная справка

```bash
python collector.py -h
```

## 📋 Примеры использования

### Пример 1: Собрать Python проект

```bash
python collector.py /home/user/my-python-app -e .py -o python_code.txt
```

### Пример 2: Собрать веб-проект

```bash
python collector.py /home/user/web-app -e .js .jsx .css .html .json
```

### Пример 3: Собрать с дополнительными игнорированиями

```bash
python collector.py /home/user/project --ignore-dirs temp logs --ignore-files "*.min.js" "*.map"
```

## ⚙️ Как это работает

1. **Сканирует** указанную директорию рекурсивно
2. **Игнорирует** стандартные директории (venv, node_modules, .git и т.д.)
3. **Собирает** все файлы с указанными расширениями
4. **Для каждого файла** записывает путь и содержимое в выходной файл
5. **Формирует** статистику и список обработанных файлов

## 📁 Выходные файлы

После работы утилита создает два файла:

- `code.txt` (или указанное имя) — основной файл с собранным кодом
- `processed_files.txt` — список всех обработанных файлов

## 🎯 Аргументы командной строки

| Аргумент | Описание | Пример |
|----------|----------|--------|
| `directory` | Путь к директории проекта | `/home/user/project` |
| `-o, --output` | Имя выходного файла | `-o mycode.txt` |
| `-e, --extensions` | Расширения файлов для сбора | `-e .py .js .html` |
| `--ignore-dirs` | Дополнительные директории для игнорирования | `--ignore-dirs temp logs` |
| `--ignore-files` | Дополнительные паттерны файлов для игнорирования | `--ignore-files "*.min.js"` |
| `-h, --help` | Показать справку | `-h` |

## 📝 Пример содержимого выходного файла

```
================================================================================
Файл: src/main.py
Путь: /home/user/project/src/main.py
Размер: 2.5 KB
================================================================================
def main():
    print("Hello, World!")

if __name__ == "__main__":
    main()

================================================================================
Файл: src/utils/helpers.py
Путь: /home/user/project/src/utils/helpers.py
Размер: 1.2 KB
================================================================================
def format_string(text):
    return text.strip().upper()
```

## 📊 Статистика

После завершения работы утилита показывает статистику:

```
📊 Статистика:
  📁 Всего директорий: 15
  📄 Всего файлов: 127
  📦 Обработано файлов: 89
  🚫 Пропущено файлов: 38
  💾 Размер выходного файла: 2.5 MB
  ⏱ Время выполнения: 0.8 сек
```

## 🤝 Вклад в проект

Если у вас есть предложения по улучшению или вы нашли баг, создайте issue или отправьте pull request.

## 📄 Лицензия

MIT License

## 👨‍💻 Автор
ALMikryukov
Code Collector Utility — удобный инструмент для разработчиков
```