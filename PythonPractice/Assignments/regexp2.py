#his creates a regex pattern and stores it in the variable pattern.
#The regex is:\d+ Remember:
#\d → one digit (0–9)
#+ → one or more
import re
pattern=re.compile(r'\d+')
print(pattern.match('123abc'))

pattern5 = re.compile(r'[A-Z]{4,}')
#Find 4 or more uppercase letters continuously.
print(pattern5.search('abCDLKKK123'))

pattern6 = re.compile(r'.+')
print(pattern6.match(' '))
#<re.Match object; span=(0, 1), match=' '>

pattern7 = re.compile(r'^\d')
print(pattern7.match('121212ssss978787787value'))
#<re.Match object; span=(0, 1), match='1'>
