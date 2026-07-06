from functions.get_file_content import get_file_content

def test(working_directory: str, file_path: str):
    result = get_file_content(working_directory, file_path)
    print(f"{file_path} length: {len(result)}")
    print(f"{file_path} truncated: {'truncated' in result}")
    if not 'truncated' in result:
        print(result)


def main():
    #Testcases
    test("calculator", "lorem.txt")
    test("calculator", "main.py")
    test("calculator", "pkg/calculator.py")
    test("calculator", "/bin/cat")
    test("calculator", "pkg/does_not_exist.py")



main()


