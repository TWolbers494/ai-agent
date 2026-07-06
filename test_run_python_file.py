from functions.run_python_file import run_python_file
def test(working_directory: str, file_path: str, args: list[str] | None = None):
    print(run_python_file(working_directory, file_path, args))
def main():
    test("calculator", "main.py")
    test("calculator", "main.py", ["3 + 5"])
    test("calculator", "tests.py")
    test("calculator", "../main.py")
    test("calculator", "nonexistent.py")
    test("calculator", "lorem.txt")



    
main()