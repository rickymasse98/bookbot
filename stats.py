# Function to count the number of words in a given text 
def count_words(text):
    words = text.split()
    return f"{len(words)} words found in the document"

# Function to count the occurrences of each character in a given text
def get_num_chars(text):
    num_chars = {}
    for char in text:
        char = char.lower()
        if char in num_chars:
            num_chars[char] += 1
        else:
            num_chars[char] = 1
    return num_chars


# A function that takes a dictionary and returns the value of the "num" key
# This is how the `.sort()` method knows how to sort the list of dictionaries
def sort_on(items):
    return items["num"]

# A function that takes a dictionary of characters and their counts
# and returns a list of dictionaries sorted by the count in descending order
def ordered_char_count(char_dict):
    sorted_records = []
    for key in char_dict:
        item_info = {}
        item_info["char"] = key
        item_info["num"] = char_dict[key]
        sorted_records.append(item_info)
    # print(sorted_records)

    sorted_records.sort(reverse=True, key=sort_on)
    return sorted_records