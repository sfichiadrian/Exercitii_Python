def combinations(values, k):
    result = []

    def build_combination(start, current):
        if len(current) == k:
            result.append(tuple(current))
            return

        for i in range(start, len(values)):
            current.append(values[i])
            build_combination(i + 1, current)
            current.pop()

    build_combination(0, [])

    return result


print(combinations([1, 2, 3, 4], 3))