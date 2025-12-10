import sys
from stats import words_in_book, get_chars_dict, sort_dict

# Takes a file and returns contents in string
def get_book_text(path):
    with open(path) as f:
        book_contents = f.read()
    return book_contents



def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    sorted_list = sort_dict(get_chars_dict(get_book_text(book_path)))

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {words_in_book(get_book_text(book_path))} total words")
    print("--------- Character Count -------")
    for dictionary in sorted_list:
        character = dictionary["char"]
        count = dictionary["num"]
        if character.isalpha():
            print(f"{character}: {count}")
    print("============= END ===============")

main()