def read_integer() -> int:
    int_val = input("")
    return int_val if type(int_val) is not int else int(int_val)


def read_float() -> float:
    float_val = input("")
    return float_val if type(float_val) is not float else float(int_val)


# do not modify below this line
print(read_integer())
print(read_integer())
print(read_integer())

print(read_float())
print(read_float())
print(read_float())
