from functions.run_python_file import run_python_file

hard_tests = [
    ("calculator", "main.py"),
    ("calculator", "main.py", ["3 + 5"]),
    ("calculator", "tests.py"),
    ("calculator", "../main.py"),
    ("calculator", "nonexistent.py"),
    ("calculator", "lorem.txt"),
]

def main(tests):

    for t in tests:
        print(f"Trying to run '{t[1]}':")
        print(run_python_file(*t))

if __name__ == "__main__":
    main(hard_tests)
