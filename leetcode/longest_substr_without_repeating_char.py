def lengthOfLongestSubstring(s: str) -> int:
    #Using a hash set to track the characters in the current window
    hash_set = set()
    left = 0
    max_len = 0
    for right, char in enumerate(s):
        while char in hash_set:
            hash_set.remove(s[left])
            left += 1
        hash_set.add(s[right])
        max_len = max(max_len, right - left + 1)
    return max_len

def lengthOfLongestSubstring(self, s: str) -> int:
    #Using a hash map to track the last index of each character better time complexity
    hash_map = {}
    left = 0
    max_len = 0
    for right, char in enumerate(s):
        if char in hash_map and hash_map[char] >= left:
            left = hash_map[char] + 1
        hash_map[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len
print(lengthOfLongestSubstring('abcdabcd'))