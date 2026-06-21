#strings in python
str1="Hello, World!"
str2='Python is fun'
str3='''python is a programming language that lets you work quickly and integrate systems more effectively.'''
print(str1)
print(str2)
print(str3)

string concatenation
print(str1+" "+str2)

find the length of the string
size=len(str2)
print(size)
# len("Keshav!")
print(len("Keshav!"))

#string indexing
str="Keshav is learning python programming by Saumya Singh Mam"
print(str[19]);
print(str[0:26])

ques
str=input("Enter a string: ")
print("The length of the string is:", len(str))
print("The first character of the string is:", str[0])
print("The last character of the string is:", str[5])
# str[0]="M"

#String slicing
print(str[0:9])
print(str[10:])

#question 2
str=input("Enter a string: ")
print("The length of the string is:", len(str))
mid=len(str)//2
output=str[mid-1:mid+2]
print("The middle three characters of the string are:", output)
# middle_index=(str[4:9])
middle_index=(str[len(str)//2])

print("The middle character of the string is:", middle_index)





