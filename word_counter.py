import string

def count_words(file_path):
    with open(file_path, "r") as file:
        text = file.read()

    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.lower().split()

    word_count = {}

    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    return word_count


result = count_words("sample.txt")

for word, count in result.items():
    print(word, ":", count)