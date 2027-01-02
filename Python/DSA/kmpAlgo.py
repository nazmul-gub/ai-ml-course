def build_LPS(pattern):
    m = len(pattern)
    lps = [0]*m

    i, j = 1, 0
    lps[0] = 0

    while(i < m):
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
            i += 1
        else:
            if j == 0:
                lps[i] = 0
                i += 1
            else:
                j = lps[j-1]

    return lps

# arr = ["A", "A", "B", "A", "A", "B", "A", "A", "A", "B"]
# print(arr)

# lps = build_LPS(arr)
# print(lps)

def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)

    lps_arr = build_LPS(pattern)
    matches = []

    if m == 0:
        return []

    i, j = 0, 0  # i tracks text, j tracks pattern

    while i < n :
        if text[i] == pattern[j]:
            i += 1
            j += 1

            # Full pattern matched
            if j == m:
                matches.append(i - j)
                return matches
        else:
            if j == 0:
                i += 1
            else:
                j = lps_arr[j-1]

    return matches


# Example usage
text = "BACDGABCDABACABABC"
pattern = "ABACABAB"
print(kmp_search(text, pattern))