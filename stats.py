# Finds number of words in book
def words_in_book(text):
    words = text.split()
    return len(words)

def get_chars_dict(text):
    char_count = {}
    words = text.lower()
    for char in words:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sort_dict(unsorted_dict):
    char_list = []
    for key, value in unsorted_dict.items():
        char_dict = {"char": key, "num": value}
        char_list.append(char_dict)
    char_list.sort(reverse=True, key=sort_on)
    return char_list

def sort_on(items):
    return items["num"]