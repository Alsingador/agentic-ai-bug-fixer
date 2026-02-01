from functions.get_file_content import get_file_content

hard_tests = [
    ("calculator", "main.py"),
    ("calculator", "pkg/calculator.py"),
    ("calculator", "/bin/cat"),
    ("calculator", "pkg/does_not_exist.py")
]

def main(tests):

    for t in tests:
        print(f"Conten in '{t[1]}':")
        print(get_file_content(*t))

if __name__ == "__main__":
    main(hard_tests)
