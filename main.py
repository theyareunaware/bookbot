from stats import words_in_book, get_chars_dict

# Takes a file and returns contents in string
def get_book_text(path):
    with open(path) as f:
        book_contents = f.read()
    return book_contents

def main():
    print(f"Found {words_in_book(get_book_text("./books/frankenstein.txt"))} total words")
    print(get_chars_dict(get_book_text("./books/frankenstein.txt")))

main()