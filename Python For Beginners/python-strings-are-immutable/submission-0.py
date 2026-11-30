def remove_fourth_character(word: str) -> str:
    string_1 = word[:3]
    string_2 = word[4:]
    return string_1 + string_2


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
