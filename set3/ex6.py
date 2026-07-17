operators = {
    "+": lambda a, b: a + b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "%": lambda a, b: a % b
}


def apply_operator(operator, a, b):
    if operator in operators:
        return operators[operator](a, b)

    return "Invalid operator"


print(apply_operator("+", 10, 5))
print(apply_operator("^", 10, 5))