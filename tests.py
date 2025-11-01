from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def run_tests():
    # 1. Test current directory
    print('get_files_info("calculator", "."):')
    print("Result for current directory:")
    result = get_files_info("calculator", ".")
    print(f" {result.replace(chr(10), chr(10) + ' ')}\n")

    # 2. Test pkg directory
    print('get_files_info("calculator", "pkg"):')
    print("Result for 'pkg' directory:")
    result = get_files_info("calculator", "pkg")
    print(f" {result.replace(chr(10), chr(10) + ' ')}\n")

    # 3. Test absolute path outside working directory
    print('get_files_info("calculator", "/bin"):')
    print("Result for '/bin' directory:")
    result = get_files_info("calculator", "/bin")
    print(f"    {result}\n")

    # 4. Test parent directory traversal attempt
    print('get_files_info("calculator", "../"):')
    print("Result for '../' directory:")
    result = get_files_info("calculator", "../")
    print(f"    {result}\n")



    print('get_file_content("calculator", "main.py"):')
    result = get_file_content("calculator", "main.py")
    print(f"Result:\n{result}\n")

    print('get_file_content("calculator", "pkg/calculator.py"):')
    result = get_file_content("calculator", "pkg/calculator.py")
    print(f"Result:\n{result}\n")

    print('get_file_content("calculator", "/bin/cat"):')
    result = get_file_content("calculator", "/bin/cat")
    print(f"Result:\n{result}\n")

    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f"Result:\n{result}\n")


    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


    print('run_python_file("calculator", "main.py"):')
    print(run_python_file("calculator", "main.py"))
    print()

    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()

    print('run_python_file("calculator", "tests.py"):')
    print(run_python_file("calculator", "tests.py"))
    print()

    print('run_python_file("calculator", "../main.py"):')
    print(run_python_file("calculator", "../main.py"))
    print()

    print('run_python_file("calculator", "nonexistent.py"):')
    print(run_python_file("calculator", "nonexistent.py"))
    print()

    print('run_python_file("calculator", "lorem.txt"):')
    print(run_python_file("calculator", "lorem.txt"))
if __name__ == "__main__":
    run_tests()
