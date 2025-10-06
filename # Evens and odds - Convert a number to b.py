# Evens and odds - Convert a number to binary if it's even, or to hexadecimal if it's odd

def evens_and_odds(n):
    return hex(n)[2:] if n % 2 else bin(n)[2:]

#Convert String to Number
def string_to_number(s):
    return int(s)

#Is there a vowel in there?
def is_vow(inp):
    vowels = {97: 'a', 101: 'e', 105:'i', 111: 'o', 117: 'u'}
    return [vowels.get(n,n) for n in inp]

print(is_vow([100,100,116,105,117,121]))