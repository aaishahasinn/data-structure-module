'''
student=["aisha","adi","ben","john"]
print(student)
print(student[0])

#difference data type
student1=['aisha',8,4.19,True]
print(student1)

#length
print(len(student))
#slicing 
student="Aisha Hasin"
print(student[:5])
#loop
for i in student1:
    print(i)
#append
password=["orange"]
password.append("apple")
print(password)
'''

'''
def match_words(words):
    ctr=0
    lst=[] #list
    for word in words:
        if len(word) > 1 and word[0]== word[-1]:
            ctr += 1
            lst.append(word)
    print("list of words with first and last letters same/n",lst)
    return ctr

count=match_words(["abc","cfc","xyz","aba","1221"])
print("number of words that have first and last letters same:", count)




