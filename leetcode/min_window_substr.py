from collections import Counter
import math

def minWindow(s: str, t: str) -> str:
    n, m = len(s), len(t)
    elems = Counter(t)
    found, left = 0, 0
    window = {}
    min_len = math.inf
    min_len_str = ''

    for right in range(n):
        window[s[right]] = window.get(s[right], 0) + 1
        if s[right] in elems and window[s[right]] == elems[s[right]]:
            found += 1
        while(left <= right and found == len(elems)):
            if s[left] in elems:
                if min_len > right - left + 1:
                    min_len = right - left + 1
                    min_len_str = s[left:right + 1]
                window[s[left]] -= 1
                if window[s[left]] < elems[s[left]]:
                    found -= 1
            else: 
                window[s[left]] -= 1
            left += 1
    return min_len_str

print(minWindow("ADOBECODEBANC", "ABC"))