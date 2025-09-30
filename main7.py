import os
import subprocess
import sys
import codecs
import time
import csv

file_path = 'emails.csv'
data = []
with open(file_path, 'r', newline='') as csvfile:
    csv_reader = csv.reader(csvfile)
    for row in csv_reader:
        data.append('\t'.join(row))
        print('\t'.join(row))


for row in data:
    new_directory = r"C:\Users\ASUS\Downloads\main-sklad-3" 

    try:
        os.chdir(new_directory)
        print("Directory successfully changed to:", new_directory)
    except FileNotFoundError:
        print(f"Error: The directory '{new_directory}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    started_str = row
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

