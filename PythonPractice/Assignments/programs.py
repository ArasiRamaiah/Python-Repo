#class 8 
#1.Give me one example with != condition 
age=18
if age != 21:
    print("Age is not equal to 21")
else:
    print("Age is 21")

#2.Reverse a string without using the ::-1
word="Python"
print("Given word: ",word)
reverse=""
for char in word :
    reverse=char+reverse

print(reverse)

#3 6 escape characters

#\n — New line
print(f"Hello \n World")

#\t — Tab
print(f"Hello \t World")

#\\ — Backslash
print("c:\\programfiles\\exam[le]")

#\'
print("Hi this is \'Sam\'")

#\"
print("Hi this is \"Sam\"")

#\b

print("Hi this is \bSam\b")

#Without membership operator how we can find the substring in a sentence?

sentence="I am a python developer"
word="python"
if sentence.find(word) != -1:
    print(f"substring {word} found")
else:
    print(f"substring {word} not found")

#try else, finally
