from functions.write_file import write_file
def test(working_directory: str, file_path: str, content: str):
    print(write_file(working_directory, file_path, content))
def main():
    test("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    test("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    test("calculator", "/tmp/temp.txt", "this should not be allowed")
    
main()