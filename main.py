def count(word, number):
    count = 0
    for letter in word:
        if letter == number:
            count += 1
    return count