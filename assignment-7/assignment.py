# '''
# count the frequency of the character

# Example:

# input:aaabc
# output:
# a:3
# b:1
# c:1

# dict ={'a':10,'b':3}

# '''
'''
string = "aaabc"
    dict = {}
for ch in string:
      if ch in dict:
          dict[ch] +=1
      else:
           dict[ch] = 1
for key in dict:
    print(dict[key])  
'''

    '''
    find the maximum frequency
    example:
    input:aaabcd
    a:3
    b:1
    c:1
    d:1
    '''

    string = "aaabcd"
       freq = {}
    for ch in string:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
     max_freq = 0
    max_char                              
        
    for key in freq:
        if freq[key] > max_freq:
            # freq[a] > 0  
            max_freq = freq [key]
            max_char = key
    print(max_freq)        







   


