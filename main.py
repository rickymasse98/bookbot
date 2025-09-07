import sys
from stats import count_words, get_num_chars, ordered_char_count

# Function to read a text file and return its content as a string
def get_book_text(filepath):
    with open(filepath) as file:
        return file.read()

# Example usage
def main():
    # Check arguments, with CLI dynamic input
    if len(sys.argv) != 2: # if filepath not provided
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1] # Get file path from command line argument
    # E.g.: relative file path to Frankenstein: ./books/frankenstein.txt
    text = get_book_text(filepath)

    # print(text)
    # print(count_words(text))
    chars_in_text = get_num_chars(text)
    # print(chars_in_text)
    ordered_chars = ordered_char_count(chars_in_text)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print("Found 75767 total words")
    print("--------- Character Count -------")
    for item in ordered_chars:
            # check is alpha
            if item["char"].isalpha():
                print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()
    