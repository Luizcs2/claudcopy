import os
from functions.get_files_info import *
from functions.run_python_file import *

def runtests():
    print('1️⃣ run_python_file("calculator", "main.py")')
    print(run_python_file("calculator", "main.py"))
    print("-" * 80)

    print('2️⃣ run_python_file("calculator", "main.py", ["3 + 5"])')
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("-" * 80)

    print('3️⃣ run_python_file("calculator", "tests.py")')
    print(run_python_file("calculator", "tests.py"))
    print("-" * 80)

    print('4️⃣ run_python_file("calculator", "../main.py")')
    print(run_python_file("calculator", "../main.py"))
    print("-" * 80)

    print('5️⃣ run_python_file("calculator", "nonexistent.py")')
    print(run_python_file("calculator", "nonexistent.py"))
    print("-" * 80)

    print('6️⃣ run_python_file("calculator", "lorem.txt")')
    print(run_python_file("calculator", "lorem.txt"))
    print("-" * 80)


if __name__ == "__main__":
    runtests()