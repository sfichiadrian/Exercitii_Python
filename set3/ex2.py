def count_characters(text):
    result = {}

    for character in text:
        if character in result:
            result[character] = result[character] + 1
        else:
            result[character] = 1

    return result


print(count_characters("Ana are mere si pere."))