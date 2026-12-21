from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial


TABLE = {
    "": Fraction(1), "1": Fraction(3),
    "12": Fraction(7, 4), "21": Fraction(11, 4),
    "123": Fraction(7, 12), "132": Fraction(1, 3), "213": Fraction(1, 3),
    "231": Fraction(19, 12), "312": Fraction(7, 12), "321": Fraction(13, 12),
}
TABLE.update({key: Fraction(value, 576) for key, value in zip(
    ("".join(items) for items in permutations("1234")),
    (71, 55, 35, 19, 19, 19, 55, 39, 19, 35, 3, 35,
     19, 3, 19, 35, 219, 107, 323, 179, 179, 67, 251, 139))})


def coordinate(word, rank):
    return (TABLE["".join(str(slot + 1) for slot in rank)]
            if all(letter == 1 for letter in word) else Fraction(0))


def inverse(rank):
    return tuple(rank.index(slot) for slot in range(len(rank)))


def shuffles(first, second):
    slots = range(first + second)
    return tuple(left + tuple(slot for slot in slots if slot not in left)
                 for left in combinations(slots, first))


def chamber_rows(word, alpha, beta, printed):
    block = alpha + tuple(len(alpha) + slot for slot in beta)
    pairing = inverse(block) if printed else block
    placements = shuffles(len(alpha), len(beta))
    for row_map in placements:
        old_rows = inverse(row_map)
        yield sum(coordinate(tuple(word[row] for row in old_rows),
                             tuple(column_map[pairing[row]] for row in old_rows))
                  for column_map in placements)


def integral(rank, pattern):
    """Three equal strips per axis, mixed derivative 9 on the pattern."""
    total = Fraction()
    for cuts in combinations(range(len(rank)+2), 2):
        i, j = cuts
        sizes = (i, j-i-1, len(rank)+1-j)
        rows = [a for a, n in enumerate(sizes) for _ in range(n)]
        cols = [pattern[rows[i]] for i in inverse(rank)]
        if sorted(cols) == cols:
            total += Fraction(1, (factorial(sizes[0])*factorial(sizes[1])*factorial(sizes[2]))**2)
    return total


def printed_terms(alpha, beta):
    block = alpha + tuple(len(alpha) + slot for slot in beta)
    pairing = inverse(block)
    placements = shuffles(len(alpha), len(beta))
    for rows, cols in product(placements, repeat=2):
        yield tuple(cols[pairing[i]] for i in inverse(rows))


def associator():
    a, b, pattern = (0,), (1, 2, 0), (1, 2, 0)
    left = sum(integral(term, pattern) for x in printed_terms(a, a)
               for term in printed_terms(x, b))
    right = sum(integral(term, pattern) for x in printed_terms(a, b)
                for term in printed_terms(a, x))
    assert (left, right) == (Fraction(21, 4), Fraction(57, 4))
    print(f"Degree five on the 231 membrane: left {left}, right {right}, difference {left-right}.")


def check():
    assert set(TABLE) == {"".join(p) for r in range(5) for p in permutations("1234"[:r])}
    for key, expected in TABLE.items():
        rank = tuple(int(a)-1 for a in key)
        pattern = (1, 2, 0) if len(key) < 4 else (2, 0, 1)
        assert integral(rank, pattern) == expected, (key, expected, integral(rank, pattern))
    print("All 34 scalar entries agree with the three-cell integrals.")
    indices = [tuple(product(product((1, 2), repeat=degree), permutations(range(degree))))
               for degree in range(5)]
    assert [len(level) for level in indices] == [2**degree * factorial(degree) for degree in range(5)]
    counts = {"unit": 0, "positive": 0}
    for first in range(5):
        for second in range(5 - first):
            for (left, alpha), (right, beta) in product(indices[first], indices[second]):
                lhs = coordinate(left, alpha) * coordinate(right, beta)
                if not first or not second:
                    rhs = coordinate(left + right, alpha + beta)
                    counts["unit"] += 1
                else:
                    rhs = sum(chamber_rows(left + right, alpha, beta, printed=True))
                    counts["positive"] += 1
                assert lhs == rhs, (left, right, alpha, beta, lhs, rhs)
    assert counts == {"unit": 885, "positive": 292}
    alpha, beta = (0,), (1, 2, 0)
    word = (1, 1, 1, 1)
    lhs = coordinate(word[:1], alpha) * coordinate(word[1:], beta)
    printed = sum(chamber_rows(word, alpha, beta, printed=True))
    genuine = sum(chamber_rows(word, alpha, beta, printed=False))
    assert lhs == printed == Fraction(19, 4) and genuine == Fraction(7, 4)
    print("Exact rational equalities: 885 unit and 292 positive-degree ordered pairs.")
    print(f"Bidegree (1,3), ranks 1 and 231: product {lhs}, printed sum {printed}, integral sum {genuine}.")


if __name__ == "__main__":
    check()
    associator()
