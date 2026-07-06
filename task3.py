def file_statistics(file_name):
    with open(file_name, "r") as file:
        content = file.read()

    total_lines = content.splitlines()
    number_of_lines = len(total_lines)
    number_of_words = len(content.split())
    number_of_characters = len(content)

    return number_of_lines, number_of_words, number_of_characters


def create_text_file():
    data = (
        "Welcome to Python\n"
        "Today we are learning file operations\n"
        "Practice makes programming easier\n"
    )

    with open("notes.txt", "w") as file:
        file.write(data)

    return "notes.txt"


if __name__ == "__main__":
    filename = create_text_file()

    lines, words, characters = file_statistics(filename)

    print("File Analysis")
    print(f"Total Lines: {lines}")
    print(f"Total Words: {words}")
    print(f"Total Characters: {characters}")