

# ==========================================
# 1. NAIVE STRING MATCHING ALGORITHM
# ==========================================

def naive_string_matching(text, pattern):

    n = len(text)
    m = len(pattern)

    matches = []
    comparisons = 0

    if m == 0:
        raise ValueError("Pattern cannot be empty")

    if m > n:
        return matches, comparisons

    # Check every possible starting position
    for i in range(n - m + 1):

        j = 0

        # Compare pattern characters with text
        while j < m:

            comparisons += 1

            if text[i + j] != pattern[j]:
                break

            j += 1

        # If the complete pattern matches
        if j == m:
            matches.append(i)

    return matches, comparisons


# ==========================================
# 2. COMPUTE LPS ARRAY FOR KMP
# ==========================================

def compute_lps(pattern):

    m = len(pattern)

    lps = [0] * m

    length = 0
    i = 1

    while i < m:

        if pattern[i] == pattern[length]:

            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:

                length = lps[length - 1]

            else:

                lps[i] = 0
                i += 1

    return lps


# ==========================================
# 3. KMP STRING MATCHING ALGORITHM
# ==========================================


def kmp_string_matching(text, pattern):

    n = len(text)
    m = len(pattern)

    matches = []

    if m == 0:
        raise ValueError("Pattern cannot be empty")

    if m > n:
        return matches, 0, 0

    # LPS preprocessing
    preprocessing_comparisons = 0

    lps = [0] * m
    length = 0
    k = 1

    while k < m:

        preprocessing_comparisons += 1

        if pattern[k] == pattern[length]:

            length += 1
            lps[k] = length
            k += 1

        else:

            if length != 0:
                length = lps[length - 1]
            else:
                lps[k] = 0
                k += 1

    # Actual text searching
    comparisons = 0

    i = 0
    j = 0

    while i < n:

        comparisons += 1

        if text[i] == pattern[j]:

            i += 1
            j += 1

            if j == m:

                matches.append(i - j)
                j = lps[j - 1]

        else:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches, comparisons, preprocessing_comparisons




