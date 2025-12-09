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