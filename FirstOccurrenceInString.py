def strStr(haystack: str, needle: str) -> int:
    n, m = len(haystack), len(needle)

    for i in range(n - m + 1):
        if haystack[i:i+m] == needle:
            return i
    return -1
haystack = input("Enter the main string (haystack): ")
needle = input("Enter the substring to find (needle): ")

result = strStr(haystack, needle)

print("Index of first occurrence:", result)