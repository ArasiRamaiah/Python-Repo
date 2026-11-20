import re
# print(re.match(r'\d','abc'))
# #None
# #'\w' matches only ONE character.
# print(re.match(r'\w','Hello123'))
# #<re.Match object; span=(0, 1), match='H'>

# #Match one or more word characters.
# print(re.match(r'\w+','Hello13'))
# #[A-Z] -Matches  one uppercase letter from A through Z.
# #[A-Z]+   -Matches  one uppercase letter + one or more characters in the word
# print(re.match(r'[A-Z]','Pythonhjdk123'))
# print(re.match(r'[A-Z]+', 'Python3ajshjdsgasgdasudfgdhsss').group())

# print(re.match(r'abcd','abcde'))
# #<re.Match object; span=(0, 4), match='abcd'>
# print(re.match(r'^\d+','33abc'))
# #<re.Match object; span=(0, 2), match='33'>

# print(re.match(r'^\d','5days'))
# #<re.Match object; span=(0, 1), match='5'>
# print(re.match(r'.+','')) #None

# #/d one digit (0–9) ,{3} means exactly 3 times
# print(re.match(r'\d{3}','4abc12333'))
# #None because there are not 3 digits at the beginning.
# print(re.match(r'\d{3}','467c12333'))

# #The pattern requires 2–4 digits at the beginning.
# print(re.match(r'\d{2,4}','1abc'))
# print(re.match(r'\d{2,4}','134abc'))
# print(re.match(r'\d{2,4}', '12345abc'))

print(re.search(r'\d+','abcxyz')) #None
print(re.search(r'is','The balck cat is here.'))
#<re.Match object; span=(14, 16), match='is'>

print(re.search(r'[a-z]+','helloWorldTest'))
#<re.Match object; span=(0, 5), match='hello'>
print(re.search(r'table$', 'This is the table'))
#re.search() looks for the pattern anywhere in the string
#$ Find table at the end of the string
print(re.search(r'^w+','12 Start123 end'))
#None
print(re.search(r'colou?r','The color is nice'))
#<re.Match object; span=(4, 9), match='color'>

#re.search() looks for the pattern anywhere in the string.
#The ? means:
#The character immediately before ? is optional — it can appear 0 or 1 time.
#So in the word colour u is optional

print(re.search(r'\s','vyvy here'))

#<re.Match object; span=(4, 5), match=' '>

#\s means: one whitespace character Whitespace includes: 
#Space Tab (\t) New line (\n)

