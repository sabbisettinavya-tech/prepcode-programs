def reverse string (s):
    if len(s)<=1:
        return s
    return reverse string(s[1:])+[s[0]]
s=["h","e","l","l","o"]
print(reverse string(s))