from stats import word_count, character_appearance, sorted_characters, get_book_text
import sys

def main():
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_book}...")
    print("----------- Word Count ----------")
    
    book_text = get_book_text(path_to_book)
    word_count(book_text)
    
    print("--------- Character Count -------")
    
    char_count = character_appearance(book_text)
    sorted = sorted_characters(char_count)
        
    for dict in sorted:
        if dict["char"].isalpha():
            print(f"{dict["char"]}: {dict["num"]}")

    print("============= END ===============")

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

path_to_book = sys.argv[1]

main()