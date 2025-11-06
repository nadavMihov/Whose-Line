import os
from statistics import mean


def avg_diff(a: list[int], b: list[int]) -> float:
    """
    returns average difference between elements of a and b
    """
    return mean([abs(a[i] - b[i] - 0.0) for i in range(len(a))])


def no_whitespace(a: list[str]) -> list[str]:
    """
    returns a list of the srings in a with a removed leading whitespaces
    """
    return [i.lstrip() for i in a]


def remove_line_whitespace(a: str) -> str:
    """
    returns the string with removed leading or trailing whitespaces each line
    """
    return R'\n'.join([i.strip() for i in a.split('\n')])


def has_dup(a: list) -> bool:
    """
    returns wether a contains duplicates
    """
    return avg_diff([a.count(i) for i in a], [1, 1, 1, 1]) > 0


def flatten(a: list[list]) -> list:
    """
    concatenates all sub-lists into one big list
    """
    return [i for cur in a for i in cur]


def grep(folder: str, string: str) -> list[str]:
    """
    concatenates all sub-lists into one big list
    """
    # I got a bit confused on that one
    return [(lll) if [lll.remove("") for i in range(lll.count(""))] is None else (lll) for lll in [[((file if desc.close() is None else file) if string in desc.read() else ("" if desc.close() is None else "")) for desc, file in [(open(os.path.join(folder, file)), file) for file in os.listdir(folder)]]]][0]


def main() -> None:
    print("avg_diff([1, 2, 1, 2], [2, 1, 2, 1])")
    print(avg_diff([1, 2, 1, 2], [2, 1, 2, 1]))
    print(R'no_whitespace(["   string", "string   ", "\t\t\tstring\t", " \t"])')
    print(no_whitespace(["   string", "string   ", "\t\t\tstring\t", " \t"]))
    print(('remove_line_whitespace(""'
           "Line\n"
           "    Another Line\t\n"
           "    \tMore lines\n"
           "    \t\t The lines won\'t end!\t\n"
           "\n"
           '"\n")'))
    print(remove_line_whitespace("\n"
                                 "Line\n"
                                 "    Another Line\t\n"
                                 "    \tMore lines\n"
                                 "    \t\t The lines won't end!\t\n"
                                 "\n"
                                 "\n"))
    print('has_dup([1, 2, 3, 4])')
    print(has_dup([1, 2, 3, 4]))
    print('has_dup(["a", "aa", "aa", "b"])')
    print(has_dup(["a", "aa", "aa", "b"]))
    print('flatten([[25, 15, 21], [1, 18, 5], [3, 12, 5, 22, 5, 18]])')
    print(flatten([[25, 15, 21], [1, 18, 5], [3, 12, 5, 22, 5, 18]]))
    print('grep("fold", "cat")')
    print(grep("fold", "cat"))


if __name__ == "__main__":
    main()
