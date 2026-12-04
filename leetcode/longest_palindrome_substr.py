def find_the_longest_palindrome_substr(s: str):
    n = len(s)
    if n < 2: return s
    long_substr_len = 0
    long_substr = ''
    i = 0
    while(i < n - 1):
        left = right = i
        while((left >= 0 and right < n) and s[left] == s[right]):
            if right - left + 1 > long_substr_len:
                long_substr_len = right - left + 1
                long_substr = s[left:right + 1]
            left -= 1
            right += 1

        left, right = i, i + 1
        while((left >= 0 and right < n) and s[left] == s[right]):
            if right - left + 1 > long_substr_len:
                long_substr_len = right - left + 1
                long_substr = s[left:right + 1]
            left -= 1
            right += 1
        i += 1
        
    return long_substr if long_substr else s[0]

print(find_the_longest_palindrome_substr('dbabc'))