# x = True
# print(x)
# print(type(x))
# def validForLicense(age):
#     return age >=18 and age <=70
# age = int(input("Enter your age: "))
# print(validForLicense(age))
age = int(input("How old are you: "))
if age < 0 or age > 120:
    print("unbelievable!")
elif age < 12:
    print("child")
elif age < 18:
    print("teenager")
else:
    print("mature")