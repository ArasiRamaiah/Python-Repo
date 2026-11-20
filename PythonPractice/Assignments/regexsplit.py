# re.split means Split the string wherever the regex pattern is found.
import re
print(re.split(r'\d','Ayub1bala2kani3'))
#['Ayub', 'bala', 'kani', '']
'''
Why is there '' at the end?
Because the string ends with 5:
Ayub1bala2kani3
              ↑
            digit
After removing/splitting at 5, there is nothing after it.
So Python gives you an empty string:
'''
print(re.split(r'[,:]','apple,banana:cherry'))
#['apple', 'banana', 'cherry']
print(re.split(r'[A-Z]','saplitAtCapitals'))
#['saplit', 't', 'apitals']
print(re.split(r'_','split_this_string'))
#['split', 'this', 'string']
#print(re.split(r''))
print(re.split(r'9','2025-07-15'))#['2025-07-15']
'''There is no 9 in this string.
So there is nothing to split.
'''
print(re.split(r'\W','Word1,Word2,Word3!$'))
print(re.findall(r'\d+', 'Find 123 and 456'))
print(re.findall(r'\D+', 'Only words and spaces 123'))
print(re.findall(r'\s+', 'Spaces are \t included \n here'))
print(re.findall(r'\S+', 'Non-space characters only'))
print(re.findall(r'\w+', 'Words_and123numbers'))
print(re.findall(r'\W+', '!!@@##$$ symbols only'))
print(re.findall(r'^Hello', 'Hello there!'))