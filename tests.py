from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    working_directory = "calculator"
    print(get_files_info(working_directory, "pkg"))  

    print(get_file_content(working_directory, "pkg/random.txt"))
    print(get_file_content(working_directory, "pkg/calculator.py"))
    print(get_file_content(working_directory, "pkg/non_existent.txt"))

    # print(write_file(working_directory, "pkg/random.txt", "This is a test content."))
    # print(write_file(working_directory, "pkg/new_dir/new_file.txt", "New file content."))
    # print(write_file(working_directory, "pkg/existing_file.txt", "Overwriting existing file content."))

    print(run_python_file(working_directory, "tests.py"))

    print(run_python_file(working_directory, "main.py", ["add", "2", "3"]))

if __name__ == "__main__":
    main() 