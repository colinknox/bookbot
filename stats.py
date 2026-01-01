def word_count(book_text):
    counter = 0
    
    for word in book_text.split():
        counter += 1

    print(f"Found {counter} total words")

def character_appearance(book_text):
    char_dict = {}
    
    for character in book_text.lower():
        if character not in char_dict:
            char_dict[character] = 1
        else:
            char_dict[character] += 1

    return char_dict

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def sort_on(item):
    return item["num"]

def sorted_characters(dictionary):
    sorted_list = []

    for char in dictionary:
        sorted_dict = {}
        letter, letter_count = char, dictionary[char]
        
        sorted_dict["char"] = letter
        sorted_dict["num"] = letter_count
        
        sorted_list.append(sorted_dict)

    sorted_list.sort(reverse=True, key=sort_on)

    return sorted_list
