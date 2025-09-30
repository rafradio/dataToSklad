import os
import subprocess
import sys
import codecs
import time
import csv

file_path = 'data.csv'

with open(file_path, 'r', newline='') as csvfile:
    csv_reader = csv.reader(csvfile)

# sys.stdout=codecs.getwriter('utf8')(sys.stdout)
# sys.stderr=codecs.getwriter('utf8')(sys.stderr)
print('Привет')

print("Current working directory before change:", os.getcwd())
new_directory = r"C:\Users\ASUS\Downloads\main-sklad-3" 

try:
    os.chdir(new_directory)
    print("Directory successfully changed to:", new_directory)
except FileNotFoundError:
    print(f"Error: The directory '{new_directory}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")

print("Current working directory after change:", os.getcwd())

# result = subprocess.run(["php", "artisan", "serve"], capture_output=True, text=True, shell=True)
# print("Return Code:", result.returncode)
# print("Output:", result.stdout)

started_str = "PotseluykinaI17@vlg.avangard.ru"
at_index = started_str.find('@')

if at_index != -1:
    surname = started_str[:at_index] + '\n'

process = subprocess.Popen(
    ['php', 'artisan', 'users:create'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    encoding='utf8'
)

process.stdin.write(surname)
process.stdin.flush()
time.sleep(0.3)
# output1 = process.stdout.readline().strip()
# print(f"Child output 1: {output1}")

process.stdin.write(surname)
process.stdin.flush()
time.sleep(0.3)

email = started_str + '\n'
process.stdin.write(email)
process.stdin.flush()
time.sleep(0.3)

process.stdin.write("1234567\n")
process.stdin.flush()
time.sleep(0.3)

process.stdin.write("1007\n")
process.stdin.flush()
time.sleep(0.3)

print("Output: close")
process.stdin.close()
process.wait()
# stdout_data, stderr_data = process.communicate(input='Абдюшев10')

# stdout_str = stdout_data.encode('utf-8')
# stderr_str = stderr_data.encode('utf-8')
# print(f"Child's stdout: {stdout_data.strip()}")

# stdout_data, stderr_data = process.communicate(input='Рафаэль10')
# print(f"Child's stderr: {stdout_data.strip()}")
# print(f"Child's exit code: {process.returncode}")