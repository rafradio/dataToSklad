import subprocess
import sys

def run_artisan_with_five_inputs():
    # Ответы на 5 последовательных вопросов от команды
    # Порядок должен точно соответствовать тому, что запрашивает artisan!
    answers = [
        "Ivanov",          # 1. Имя
        "Aleksey",
        "alex2@example.com",        # 2. Email
        "1234567",      # 3. Телефон
        "1007"   # 4. Пароль
    ]
    
    # Объединяем ответы в одну строку с символами новой строки
    input_data = "\n".join(answers)

    try:
        # Запускаем команду в текущей директории (где находится artisan)
        process = subprocess.Popen(
            ['php', 'artisan', 'users:create'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8',      # ← КЛЮЧЕВОЙ ПАРАМЕТР
            errors='replace',
            cwd="/var/www/sklad-app"  # ← можно заменить на абсолютный путь при необходимости
        )

        # Передаём ответы в stdin и ждём завершения
        stdout, stderr = process.communicate(input=input_data)

        print(f"Код возврата: {process.returncode}")
        print("\n--- STDOUT ---")
        print(stdout)
        print("\n--- STDERR ---")
        print(stderr)

        # Обработка результата
        if process.returncode == 0:
            print("✅ Пользователь успешно создан!")
            print("\n--- Вывод команды ---")
            print(stdout)
        else:
            print("❌ Ошибка при выполнении команды:", file=sys.stderr)
            print("\n--- stderr ---", file=sys.stderr)
            print(stderr, file=sys.stderr)

    except FileNotFoundError:
        print("❌ Ошибка: PHP не найден. Убедитесь, что он установлен и доступен в PATH.", file=sys.stderr)
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}", file=sys.stderr)

if __name__ == "__main__":
    run_artisan_with_five_inputs()