from app.io.input import input_text_from_console, read_from_file_builtin, read_from_file_pandas
from app.io.output import output_to_console, write_to_file_builtin


def main():
    text_console = input_text_from_console()
    text_builtin = read_from_file_builtin("data/input.txt")
    text_pandas = read_from_file_pandas("data/input.txt")

    output_to_console(text_console)
    output_to_console(text_builtin)
    output_to_console(text_pandas)

    write_to_file_builtin("data/output.txt", text_console)


if __name__ == "__main__":
    main()