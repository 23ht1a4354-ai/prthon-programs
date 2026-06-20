# '''
# check whether a charachter is alphabet or not

# logic flow :

# read the character-->
# ASCIT ---> chr(ch)--> int -- string
# ord(ch) --> string -- int

# A-Z ==>65 -90
# a-z ==>97 -122

# ch = input()
# asci = ord(ch)

# if(65 <= asci <=90) or (97<=asci <=122):
#     print(alphabet)


# '''
# ch = input("Enter a character: ")

# if (ord(ch) >=65 and ord(ch) <=90) or (ord(ch) >= 97 and ord(ch) <= 122):
#     print("It is an alphabet")
# else:
#     print("It is not an alphabet")    


#     '''
#     Find the length of the string
#     without using len()
#     Logic:
#           1.Initialize a count = 0
#                     |
#             Traverse the string
#                     |
#           3.Increament the counter for each char
#                     |
#            4.print(counter)                   
    
    
#     '''
#     string = "Hello"

# count = 0

# for i in string:
#     count += 1

# print("Length of the string is:", count)


# '''
# toggle each character:

# Logic Flow:
          
#           1.Traverse each character
#                      |
#           2.If upper case -> convert to lower
#                     |
#           3.else lowercase ---> uppercase
#  example:
#  PyThon ---> pYtHON         


# '''      

'''
Problem:5
Remove all the characters except alphabets

Example:
input:he123@lo
output:"hello"
logic flow:
           1.traverse over the string
                       |
           2.keep only the alphabet            

'''

# s= "he123@lo"

# result=" "

# for ch in s:
#      if ('a' <= ch <= 'z') or ('A' <= ch <= 'z'):
#         result = result+ch

# print(result)   

'''
problem:6

Remove spaces without using string

Example:
input:hell o
output:hello
'''
# s ="hell o"

# result=" "

# for ch in s:
#     if ch !=" ":.
#          result = result + ch

# print(result)

'''
problem-7

Remove the brackets from algebraic expressions

Example:
input: (a+b)*{c+d}
output:a+b*c+d
'''
# s = "(a+b)*{c+d}"

# result=" "

# for ch in s:
#     if ch !=('()' and '{}' and '[]'):
#         result = result + ch

# print (result)      

'''
problem-8
sum of numbers in a string:

Input: hel123o
output: 6

logic: traverse string --->
identify digits-->do sum and print
'''
s = "hel123o"
total = 0

for ch in s:
    if ch.isdigit():
        total += int(ch)

print(total)

'''
capitalize the first and last character of the word 

Example:
input: hello world
output: HellO WorlD

'''
# s = "hello world"

# words = s.split()
# result = []
# for word in words:
#     if len(word) == 1:
#         result.append(word.upper())   #if we need to add it to the list we need to use append
#     else:
#          new_word = word[0].upper() 
#          word[1:-1] 
#          word[-1].upper()
#         result.append(new_word)

# print(" ".join(result))

'''
check anagram

input: SILENT--->LISTEN

'''
str1 ="SILENT"
str2 ="LISTEN"

if sorted(str1) == sorted(str2):
    print("Anagram")
else:
    print("Not anagram")    



