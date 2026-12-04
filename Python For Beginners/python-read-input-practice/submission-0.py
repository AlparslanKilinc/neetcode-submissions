def add_two_numbers() -> int:
    rd = input("")
    sumt = 0
    for i in rd.split(","):
        sumt += int(i)
    return sumt



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
