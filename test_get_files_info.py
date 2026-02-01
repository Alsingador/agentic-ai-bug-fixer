from functions.get_files_info import get_files_info

tests = [
    ("calculator", "."),
    ("calculator", "pkg"),
    ("calculator", "/bin"),
    ("calculator", "../")
]

for t in tests:
    checked_dir = f"'{t[1]}'" 
    if t[1] == ".":
        checked_dir = "current"
    print(f"Result for {checked_dir} directory:")
    print(get_files_info(*t))

