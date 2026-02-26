#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Утилита для сбора кода из проекта в один текстовый файл.
Собирает все файлы с кодом из указанной директории и сохраняет их в code.txt
с указанием пути к каждому файлу.
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List, Set
import fnmatch


class CodeCollector:
    """Класс для сбора кода из проекта"""
    
    # Расширения файлов, которые будем собирать
    DEFAULT_EXTENSIONS = {
        '.py', '.js', '.jsx', '.ts', '.tsx', '.html', '.css', '.scss',
        '.json', '.yaml', '.yml', '.md', '.txt', '.ini', '.cfg',
        '.conf', '.sh', '.bat', '.ps1', '.go', '.java', '.cpp',
        '.c', '.h', '.hpp', '.php', '.rb', '.pl', '.swift', '.kt',
        '.rs', '.vue', '.svelte', '.sql', '.xml'
    }
    
    # Паттерны директорий, которые нужно игнорировать
    IGNORE_DIRS = {
        'venv', 'env', '.env', 'virtualenv',
        '__pycache__', '.pytest_cache', '.mypy_cache',
        'node_modules', 'bower_components',
        'dist', 'build', 'target',
        '.git', '.svn', '.hg',
        '.idea', '.vscode',
        'logs', 'tmp', 'temp',
        'coverage', '.coverage',
        '.eggs', '*.egg-info',
        'htmlcov', '.tox'
    }
    
    # Паттерны файлов для игнорирования
    IGNORE_FILES = {
        '*.pyc', '*.pyo', '*.pyd',
        '*.so', '*.dll', '*.dylib',
        '*.exe', '*.msi', '*.deb', '*.rpm',
        '*.zip', '*.tar', '*.gz', '*.rar', '*.7z',
        '*.jpg', '*.jpeg', '*.png', '*.gif', '*.bmp', '*.ico', '*.svg',
        '*.mp3', '*.mp4', '*.avi', '*.mov', '*.mkv',
        '*.pdf', '*.doc', '*.docx', '*.xls', '*.xlsx',
        '*.log', '*.bak', '*.swp', '*.lock',
        '.DS_Store', 'Thumbs.db',
        'package-lock.json', 'yarn.lock'
    }
    
    def __init__(self, project_path: str, extensions: Set[str] = None,
                 ignore_dirs: Set[str] = None, ignore_files: Set[str] = None):
        """
        Инициализация коллектора
        
        Args:
            project_path: Путь к проекту
            extensions: Множество расширений файлов для сбора
            ignore_dirs: Множество директорий для игнорирования
            ignore_files: Множество паттернов файлов для игнорирования
        """
        self.project_path = Path(project_path).resolve()
        
        if not self.project_path.exists():
            raise FileNotFoundError(f"Директория не найдена: {self.project_path}")
        
        if not self.project_path.is_dir():
            raise NotADirectoryError(f"Указанный путь не является директорией: {self.project_path}")
        
        self.extensions = extensions or self.DEFAULT_EXTENSIONS
        self.ignore_dirs = ignore_dirs or self.IGNORE_DIRS
        self.ignore_files = ignore_files or self.IGNORE_FILES
        
        self.collected_files: List[Path] = []
        self.total_size = 0
        
    def should_ignore_dir(self, dir_path: Path) -> bool:
        """
        Проверяет, нужно ли игнорировать директорию
        
        Args:
            dir_path: Путь к директории
            
        Returns:
            True если директорию нужно игнорировать
        """
        # Проверяем имя директории
        dir_name = dir_path.name
        if dir_name in self.ignore_dirs:
            return True
        
        # Проверяем путь на соответствие паттернам игнорирования
        str_path = str(dir_path)
        for pattern in self.ignore_dirs:
            if fnmatch.fnmatch(dir_name, pattern) or fnmatch.fnmatch(str_path, f"*{pattern}*"):
                return True
        
        return False
    
    def should_ignore_file(self, file_path: Path) -> bool:
        """
        Проверяет, нужно ли игнорировать файл
        
        Args:
            file_path: Путь к файлу
            
        Returns:
            True если файл нужно игнорировать
        """
        # Проверяем расширение
        if file_path.suffix.lower() not in self.extensions:
            return True
        
        # Проверяем имя файла
        file_name = file_path.name
        str_path = str(file_path)
        
        for pattern in self.ignore_files:
            if (fnmatch.fnmatch(file_name, pattern) or 
                fnmatch.fnmatch(str_path, f"*{pattern}*")):
                return True
        
        return False
    
    def collect_files(self) -> List[Path]:
        """
        Собирает все файлы с кодом из проекта
        
        Returns:
            Список путей к собранным файлам
        """
        self.collected_files = []
        
        for root, dirs, files in os.walk(self.project_path):
            root_path = Path(root)
            
            # Пропускаем игнорируемые директории
            if self.should_ignore_dir(root_path):
                continue
            
            # Фильтруем директории для дальнейшего обхода
            dirs[:] = [d for d in dirs if not self.should_ignore_dir(root_path / d)]
            
            # Обрабатываем файлы
            for file in files:
                file_path = root_path / file
                
                if not self.should_ignore_file(file_path):
                    self.collected_files.append(file_path)
        
        return self.collected_files
    
    def read_file_content(self, file_path: Path) -> str:
        """
        Читает содержимое файла с обработкой разных кодировок
        
        Args:
            file_path: Путь к файлу
            
        Returns:
            Содержимое файла или сообщение об ошибке
        """
        encodings = ['utf-8', 'cp1251', 'latin-1', 'ascii']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
            except Exception as e:
                return f"Ошибка чтения файла: {str(e)}"
        
        return "Не удалось прочитать файл (возможно, бинарный)"
    
    def generate_output(self, output_file: str = "code.txt") -> None:
        """
        Генерирует выходной файл со всем кодом
        
        Args:
            output_file: Имя выходного файла
        """
        if not self.collected_files:
            print("Не найдено файлов для обработки!")
            return
        
        output_path = Path(output_file)
        relative_paths = []
        
        with open(output_path, 'w', encoding='utf-8') as out_f:
            for i, file_path in enumerate(sorted(self.collected_files), 1):
                try:
                    # Получаем относительный путь от корня проекта
                    rel_path = file_path.relative_to(self.project_path)
                    relative_paths.append(str(rel_path))
                    
                    # Записываем разделитель с путем к файлу
                    out_f.write(f"\n{'='*80}\n")
                    out_f.write(f"{rel_path}\n")
                    out_f.write(f"{'='*80}\n\n")
                    
                    # Читаем и записываем содержимое файла
                    content = self.read_file_content(file_path)
                    out_f.write(content)
                    
                    # Добавляем пустую строку после содержимого
                    if not content.endswith('\n'):
                        out_f.write('\n')
                    
                    # Обновляем статистику
                    file_size = file_path.stat().st_size
                    self.total_size += file_size
                    
                    print(f"[{i}/{len(self.collected_files)}] Обработан: {rel_path}")
                    
                except Exception as e:
                    error_msg = f"Ошибка обработки файла {file_path}: {str(e)}"
                    print(error_msg, file=sys.stderr)
                    out_f.write(f"\n{error_msg}\n")
        
        # Выводим статистику
        print(f"\n{'='*60}")
        print(f"Готово! Файлы сохранены в: {output_path.absolute()}")
        print(f"Обработано файлов: {len(self.collected_files)}")
        print(f"Общий размер: {self._format_size(self.total_size)}")
        print(f"{'='*60}")
        
        # Сохраняем список файлов для информации
        self._save_file_list(relative_paths)
    
    def _save_file_list(self, file_list: List[str]) -> None:
        """Сохраняет список обработанных файлов"""
        list_file = Path("processed_files.txt")
        with open(list_file, 'w', encoding='utf-8') as f:
            f.write("Список обработанных файлов:\n")
            f.write(f"{'='*60}\n")
            for file_path in sorted(file_list):
                f.write(f"{file_path}\n")
        print(f"Список файлов сохранен в: {list_file.absolute()}")
    
    @staticmethod
    def _format_size(size_bytes: int) -> str:
        """Форматирует размер в человекочитаемый вид"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"


def main():
    """Основная функция"""
    parser = argparse.ArgumentParser(
        description="Утилита для сбора кода из проекта в один файл",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  %(prog)s /path/to/project
  %(prog)s /path/to/project -o output.txt
  %(prog)s /path/to/project -e .py .js .html
  %(prog)s /path/to/project --ignore-dirs venv node_modules
        """
    )
    
    parser.add_argument(
        'project_path',
        help='Путь к директории проекта'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='code.txt',
        help='Имя выходного файла (по умолчанию: code.txt)'
    )
    
    parser.add_argument(
        '-e', '--extensions',
        nargs='+',
        help='Расширения файлов для сбора (например: .py .js .html)'
    )
    
    parser.add_argument(
        '--ignore-dirs',
        nargs='+',
        help='Дополнительные директории для игнорирования'
    )
    
    parser.add_argument(
        '--ignore-files',
        nargs='+',
        help='Дополнительные паттерны файлов для игнорирования'
    )
    
    parser.add_argument(
        '--no-default-ignores',
        action='store_true',
        help='Не использовать стандартные правила игнорирования'
    )
    
    args = parser.parse_args()
    
    try:
        # Настройка расширений
        extensions = None
        if args.extensions:
            extensions = {ext if ext.startswith('.') else f'.{ext}' for ext in args.extensions}
        
        # Настройка игнорирования
        ignore_dirs = None
        if args.ignore_dirs:
            ignore_dirs = set(args.ignore_dirs)
        
        ignore_files = None
        if args.ignore_files:
            ignore_files = set(args.ignore_files)
        
        # Если отключены стандартные игнорирования
        if args.no_default_ignores:
            collector = CodeCollector(
                args.project_path,
                extensions=extensions or CodeCollector.DEFAULT_EXTENSIONS,
                ignore_dirs=ignore_dirs or set(),
                ignore_files=ignore_files or set()
            )
        else:
            collector = CodeCollector(
                args.project_path,
                extensions=extensions,
                ignore_dirs=ignore_dirs,
                ignore_files=ignore_files
            )
        
        print(f"Сканирование проекта: {collector.project_path}")
        print("Поиск файлов...")
        
        files = collector.collect_files()
        print(f"Найдено файлов для обработки: {len(files)}")
        
        collector.generate_output(args.output)
        
    except KeyboardInterrupt:
        print("\nОперация прервана пользователем")
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()