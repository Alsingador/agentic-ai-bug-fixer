from functions.write_file import write_file

hard_tests = [
    ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    ("calculator", "/tmp/temp.txt", "this should not be allowed"),
]

def main(tests):

    for t in tests:
        print(f"Writing to '{t[1]}':")
        print(write_file(*t))

if __name__ == "__main__":
    main(hard_tests)
