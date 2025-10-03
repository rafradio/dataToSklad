import subprocess
import sys
import os
import csv

def run_artisan_for_all_users(csv_path='emails1.csv', skip_header=False):
    # Проверка наличия artisan
    # if not os.path.exists('artisan'):
    #     print("❌ Файл 'artisan' не найден в текущей директории!", file=sys.stderr)
    #     print(f"Текущая директория: {os.getcwd()}", file=sys.stderr)
    #     sys.exit(1)

    # Проверка наличия CSV
    if not os.path.exists(csv_path):
        print(f"❌ Файл {csv_path} не найден!", file=sys.stderr)
        sys.exit(1)

    try:
        with open(csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter=';')
            rows = list(reader)

        if skip_header and len(rows) > 0:
            rows = rows[1:]  # пропустить первую строку (заголовок)

        if not rows:
            print("⚠️  Файл CSV пуст — нечего обрабатывать.")
            return

        success_count = 0
        error_count = 0

        for i, row in enumerate(rows, start=1):
            if len(row) < 5:
                print(f"❌ Строка {i}: недостаточно данных (нужно 5 полей), пропущена.")
                error_count += 1
                continue

            answers = row[:5]  # берём первые 5 колонок
            input_data = "\n".join(answers)

            print(f"\n--- Обработка строки {i} ---")
            print(f"Данные: {answers}")

            try:
                process = subprocess.Popen(
                    ['php', 'artisan', 'users:create'],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    cwd=r"C:\Users\ASUS\Downloads\main-sklad-3",
                    encoding='utf-8',
                    errors='replace'
                )

                stdout, stderr = process.communicate(input=input_data)

                if process.returncode == 0:
                    print("✅ Успех")
                    success_count += 1
                else:
                    print("❌ Ошибка")
                    print("stderr:", stderr.strip())
                    error_count += 1

                # Опционально: вывод stdout
                # print("stdout:", stdout.strip())

            except Exception as e:
                print(f"💥 Ошибка при запуске команды для строки {i}: {e}")
                error_count += 1

        # Итог
        print("\n" + "="*50)
        print(f"✅ Успешно обработано: {success_count}")
        print(f"❌ Ошибок: {error_count}")
        print(f"📄 Всего строк: {len(rows)}")

    except UnicodeDecodeError:
        print("❌ Ошибка: файл data.csv не в кодировке UTF-8. Сохраните его как UTF-8.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"💥 Критическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    # Если первый аргумент — имя CSV-файла, используем его
    csv_file = sys.argv[1] if len(sys.argv) > 1 else 'emails1.csv'
    skip_header = False  # ← измените на False, если в CSV нет заголовка

    run_artisan_for_all_users(csv_file, skip_header=skip_header)