def count_words(file):
    file_list = file.split()
    count = len(file_list)
    return count

def count_chars(words):
    all_chars = {}

    for word in words:
        word = word.lower()
        for letter in word:
            if letter in all_chars:
                all_chars[letter] += 1
            else:
                all_chars[letter] = 1
    return all_chars


def sort_on(item):
    return item['num']

def chars_with_nums(words):
    chars_list = [] 
    
    char_num = count_chars(words)
    for char in char_num:
        char_dict = {}
        char_dict["char"] = char
        char_dict["num"] = char_num[char]
        chars_list.append(char_dict)

    chars_list.sort(reverse=True, key=sort_on) 
    return chars_list

def print_characters(item):
    isChar = item['char'].isalpha()
    if isChar:
        print(f"{item['char']}: {item['num']}")

def report(total_words,letters_with_count,book_name):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_name}...")
    print("----------- Word Count ----------")
    print(f"Found {total_words} total words")
    print("----------- Character Count ----------")
    for letter in letters_with_count:
        print_characters(letter)
    print("============ END ============")

