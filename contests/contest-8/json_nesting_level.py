import sys


# Implement only this function.
# s is a valid minified JSON object.
# Return the maximum nesting level of an object (the outermost object has level 1).
def maxNestingLevel(s):

    brackets = 0
    quote = False
    ans = 0
    for c in s:
        if c == '"':
            quote = not quote

        if quote:
            continue

        if c == "{":
            brackets += 1

        if c == "}":
            brackets -= 1

        ans = max(ans, brackets)

    return ans


data = sys.stdin.read().split()
ptr = 0
s = data[ptr]

print(maxNestingLevel(s))
