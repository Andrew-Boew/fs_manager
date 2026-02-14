import os
import argparse
import shutil
try:
    import winreg
except ImportError:
    winreg = None


def _validate_path(path):
    if path is None:
        print(f"[-] Путь не может быть None.")
        raise ValueError("Путь не может быть None.")
    if not isinstance(path, str):
        print(f"[-] Путь должен быть строкой, получено: {type(path)}.")
        raise ValueError(f"Путь должен быть строкой, получено: {type(path)}.")
    if path.strip() == "":
        print(f"[-] Путь не может быть пустым.")
        raise ValueError("Путь не может быть пустым.")


def f_create(path: str) -> None:
    _validate_path(path)
    try:
        _ = os.path.exists(path)
        dir_name = os.path.dirname(path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        open(path, "w", encoding="utf-8").close()
        print(f"[+] Файл создан: {path}")
    except IsADirectoryError as e:
        print(f"[-] Путь '{path}' является директорией. {e}")
        raise
    except PermissionError as e:
        print(f"[-] Отказано в доступе '{path}'. {e}")
        raise
    except ValueError as e:
        print(f"[-] Некорректный путь '{path}'. {e}")
        raise
    except OSError as e:
        print(f"[-] Ошибка при создании '{path}'. {e}")
        raise
    except Exception as e:
        print(f"[-] Неожиданная ошибка '{path}'. {e}")
        raise


def f_delete(path: str) -> None:
    _validate_path(path)
    try:
        if not os.path.exists(path):
            print(f"[-] Файл '{path}' не найден.")
            raise FileNotFoundError(f"Файл не найден: '{path}'")
        if os.path.isdir(path):
            print(f"[-] Путь '{path}' является директорией.")
            raise IsADirectoryError(f"Путь '{path}' является директорией.")
        os.remove(path)
        print(f"[+] Файл удалён: {path}")
    except (FileNotFoundError, IsADirectoryError):
        raise
    except PermissionError as e:
        print(f"[-] Отказано в доступе '{path}'. {e}")
        raise
    except OSError as e:
        print(f"[-] Ошибка при удалении '{path}'. {e}")
        raise
    except Exception as e:
        print(f"[-] Неожиданная ошибка '{path}'. {e}")
        raise


def f_write(path: str, content: str) -> None:
    _validate_path(path)
    if content is None:
        print(f"[-] Содержимое не может быть None.")
        raise ValueError("Содержимое не может быть None.")
    try:
        dir_name = os.path.dirname(path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        if os.path.isdir(path):
            print(f"[-] Путь '{path}' является директорией.")
            raise IsADirectoryError(f"Путь '{path}' является директорией.")
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[+] Текст записан в файл: {path}")
    except IsADirectoryError:
        raise
    except UnicodeEncodeError as e:
        print(f"[-] Ошибка кодировки '{path}'. {e}")
        raise
    except PermissionError as e:
        print(f"[-] Отказано в доступе '{path}'. {e}")
        raise
    except ValueError as e:
        print(f"[-] Некорректный путь '{path}'. {e}")
        raise
    except OSError as e:
        print(f"[-] Ошибка при записи '{path}'. {e}")
        raise
    except Exception as e:
        print(f"[-] Неожиданная ошибка '{path}'. {e}")
        raise


def f_read(path: str) -> str | None:
    _validate_path(path)
    try:
        if not os.path.exists(path):
            print(f"[-] Файл '{path}' не найден.")
            raise FileNotFoundError(f"Файл не найден: '{path}'")
        if not os.path.isfile(path):
            print(f"[-] Путь '{path}' является директорией.")
            raise IsADirectoryError(f"Путь '{path}' является директорией.")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"[+] Содержимое файла '{path}':\n{content}")
        return content
    except (FileNotFoundError, IsADirectoryError):
        raise
    except PermissionError as e:
        print(f"[-] Отказано в доступе '{path}'. {e}")
        raise
    except OSError as e:
        print(f"[-] Ошибка при чтении '{path}'. {e}")
        raise
    except Exception as e:
        print(f"[-] Неожиданная ошибка '{path}'. {e}")
        raise


def f_copy(src: str, dest: str) -> None:
    _validate_path(src)
    _validate_path(dest)
    try:
        if os.path.isdir(src):
            print(f"[-] Источник '{src}' является директорией.")
            raise IsADirectoryError(f"Источник '{src}' является директорией.")
        if not os.path.isfile(src):
            print(f"[-] Файл '{src}' не найден.")
            raise FileNotFoundError(f"Файл не найден: '{src}'")
        if os.path.isdir(dest):
            print(f"[-] Назначение '{dest}' является директорией.")
            raise IsADirectoryError(f"Назначение '{dest}' является директорией.")
        dir_name = os.path.dirname(dest)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        shutil.copyfile(src, dest)
        print(f"[+] Файл скопирован из '{src}' в '{dest}'")
    except (FileNotFoundError, IsADirectoryError):
        raise
    except shutil.SameFileError as e:
        print(f"[-] Источник и назначение совпадают '{src}'. {e}")
        raise
    except PermissionError as e:
        print(f"[-] Отказано в доступе '{src}'. {e}")
        raise
    except ValueError as e:
        print(f"[-] Некорректный путь '{src}'. {e}")
        raise
    except OSError as e:
        print(f"[-] Ошибка при копировании '{src}'. {e}")
        raise
    except Exception as e:
        print(f"[-] Неожиданная ошибка '{src}'. {e}")
        raise


def f_rename(src: str, dest: str) -> None:
    _validate_path(src)
    _validate_path(dest)
    try:
        if os.path.isdir(src):
            print(f"[-] Источник '{src}' является директорией.")
            raise IsADirectoryError(f"Источник '{src}' является директорией.")
        if not os.path.isfile(src):
            print(f"[-] Файл '{src}' не найден.")
            raise FileNotFoundError(f"Файл не найден: '{src}'")
        if os.path.isdir(dest):
            print(f"[-] Назначение '{dest}' является директорией.")
            raise IsADirectoryError(f"Назначение '{dest}' является директорией.")
        dir_name = os.path.dirname(dest)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        os.rename(src, dest)
        print(f"[+] Файл переименован из '{src}' в '{dest}'")
    except (FileNotFoundError, IsADirectoryError):
        raise
    except PermissionError as e:
        print(f"[-] Отказано в доступе '{src}'. {e}")
        raise
    except ValueError as e:
        print(f"[-] Некорректный путь '{src}'. {e}")
        raise
    except OSError as e:
        print(f"[-] Ошибка при переименовании '{src}'. {e}")
        raise
    except Exception as e:
        print(f"[-] Неожиданная ошибка '{src}'. {e}")
        raise


def create_key(key: str) -> None:
    if winreg is None:
        print("[-] Реестр доступен только на Windows.")
        return
    reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
    winreg.CreateKey(reg, f"Software\\{key}")
    print(f"[+] Ключ '{key}' создан")


def delete_key(key: str) -> None:
    if winreg is None:
        print("[-] Реестр доступен только на Windows.")
        return
    reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
    winreg.DeleteKey(reg, f"Software\\{key}")
    print(f"[+] Ключ '{key}' удалён")


def value_key(key: str, name: str, value: str) -> None:
    if winreg is None:
        print("[-] Реестр доступен только на Windows.")
        return
    reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
    open_key = winreg.OpenKeyEx(reg, f"Software\\{key}", 0, winreg.KEY_WRITE)
    winreg.SetValueEx(open_key, name, 0, winreg.REG_SZ, value)
    winreg.CloseKey(reg)
    print(f"[+] Значение '{value}' записано в ячейку '{name}' ключа '{key}'")


def main():
    parser = argparse.ArgumentParser(description="Управление файловой системой и реестром")

    parser.add_argument("-f_create", type=str, help="Создать файл")
    parser.add_argument("-f_delete", type=str, help="Удалить файл")
    parser.add_argument("-f_write",  nargs=2,  type=str, help="Записать в файл: путь текст")
    parser.add_argument("-f_read",   type=str, help="Прочитать файл")
    parser.add_argument("-f_copy",   nargs=2,  type=str, help="Копировать файл: откуда куда")
    parser.add_argument("-f_rename", nargs=2,  type=str, help="Переименовать файл: старое новое")
    parser.add_argument("-key_create", type=str, help="Создать ключ реестра")
    parser.add_argument("-key_delete", type=str, help="Удалить ключ реестра")
    parser.add_argument("-key_value",  nargs=3,  type=str, help="Записать значение: ключ имя значение")

    args = parser.parse_args()

    if args.f_create:     f_create(args.f_create)
    elif args.f_delete:   f_delete(args.f_delete)
    elif args.f_write:    f_write(args.f_write[0], args.f_write[1])
    elif args.f_read:     f_read(args.f_read)
    elif args.f_copy:     f_copy(args.f_copy[0], args.f_copy[1])
    elif args.f_rename:   f_rename(args.f_rename[0], args.f_rename[1])
    elif args.key_create: create_key(args.key_create)
    elif args.key_delete: delete_key(args.key_delete)
    elif args.key_value:  value_key(args.key_value[0], args.key_value[1], args.key_value[2])
    else: print("ОШИБКА: не указан аргумент. Используйте -h для справки.")


if __name__ == "__main__":
    main()