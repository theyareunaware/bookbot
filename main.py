from stats import words_in_book, get_chars_dict, sort_dict

# Takes a file and returns contents in string
def get_book_text(path):
    with open(path) as f:
        book_contents = f.read()
    return book_contents

sorted_list = sort_dict(get_chars_dict(get_book_text("./books/frankenstein.txt")))

def main():
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {words_in_book(get_book_text("./books/frankenstein.txt"))} total words")
    print("--------- Character Count -------")
    for dictionary in sorted_list:
        character = dictionary["char"]
        count = dictionary["num"]
        if character.isalpha():
            print(f"{character}: {count}")
    print("============= END ===============")

main()