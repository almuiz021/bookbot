import sys

from stats import count_words, count_chars, chars_with_nums, report

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:

    file_to_read = sys.argv[1]
    print(file_to_read)
    def get_book_text(filepath):
        with open(filepath) as f:
            file_contents = f.read()
            num_words = count_words(file_contents)
            # print(f"{num_words} words found in the document")

            all_letters = chars_with_nums(file_contents)

            report(num_words, all_letters, file_to_read)

    get_book_text(file_to_read)