import sys
from stats import get_num_words, count_chars

def get_book_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
  filename = sys.argv[1]
  text = get_book_text(filename)
  num_words = get_num_words(text)

  charcount = count_chars(text)

  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {filename}...")
  print("----------- Word Count ----------")
  print(f"Found {num_words} total words")
  print("--------- Character Count -------")
  for item in charcount:
    print(f"{item['char']}: {item['count']}")
  print("============= END ===============")

main()