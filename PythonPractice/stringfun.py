# name = "Arasi6 "
# print(name.isalpha())   # True
# print(name.isdigit())   # False
# print(name.isalnum())   # True

# sample=" "
# print(sample.isspace()) # True
# sample="    "
# print(sample.isspace()) # True
# sample="\n" 
# print(sample.isspace()) # True
# sample="Hello " 
# print(sample.isspace()) # False
# sample="123 " 
# print(sample.isspace()) # False
# sample="" 
# print(sample.isspace()) # False

#membership checking
# name="Arasi_Ramaiah"
# print("Ramaiah" not in name)
# print("Arasi" in name)
#finding substring
# name="Arasi Ramaiah"
# print(name.find("Ramaiah"))
# sample_str="tttteeewwwwwwh28899"
# print("count of e=",sample_str.count("e"))
# print("count of t=",sample_str.count("t"))

# print("count of w=",sample_str.count("w"))
# don't use == operator
# fruit1 = "apple" 
# fruit2 = "banana" 
# print(fruit1 == fruit2)

# print(not (fruit1 != fruit2))


#counting length of the word without using len()
# word="Amma"
# count=0
# for  char in word:
#     count+=1
# print(f"The no of Charctors in the word {word} is={count}")

# Reverse the string
# word="Amma"
# print(word[::-1])

# if word==word[::-1]:
#     print("The string is palindrome")
# else:
#     print("The string is  ot palindrome")

#Find whether a word exists inside another string

# sentence="I am learning Python"
# print("Python" in sentence)
# print(sentence.find("Python"))# will give the index

#Replace a word

# word="I love .Net"
# print(word.replace(".Net","Python"))

#Remove spaces from the beginning and end

# word=" Python "
# print(word.strip())
#remove space from sentence
# word="I love india"
# print(word.replace(" ",""))

#Join words together words = ["I", "love", "Python"] o/p= I love Python

# words = ["I", "love", "Python"]
# print(" ".join(words))

#Count vowels in a string

# word="education"
# vcount=0
# for char in word:
#     if char in "aeiou":
#         vcount+=1

# print(f'the no of vowels in the word "{word}" is={vcount}')

# #Count consonants
  
# concount=0
# for char in word:
#     if char.isalpha() and char not in "aeiou":
#         concount+=1

# print(f'the no of consonants in the word "{word}" is={concount}')

#Find the first character that appears twice 
# word ="Programming"
# for char in word:
#     if word.count(char)>1:
#         print(char)
#         break

#string Slicing
#String slicing means taking a smaller piece of a string.
word="Computer"
#C->0 o->1 m->2 p->3 u->4 t->5 e->6 r->7
#string[start : stop]
print(word[0:4])
print(word[4:])
print(word[:5])
#negative intex
#C->0 o->-7 m->-6 p->-5 u->-4 t->-3 e->-2 r->-1
print(word[4:-2])
print(word[:-4])
print(word[-2:])
#[start : stop : step]
#C->0 o->1 m->2 p->3 u->4 t->5 e->6 r->7
