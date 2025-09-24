string=input("Enter a word: ")
string2=""
for alpha in string:
    string2=alpha+string2
print("original string is", string)
print("reversed string is", string2)