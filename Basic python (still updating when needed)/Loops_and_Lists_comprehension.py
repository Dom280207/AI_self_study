nameList = "alvbust", "nalsa", "okinawa", "aueu"
# for name in nameList:
#     print(name, end = ' ')
# print("")
# print(range(0,12,3))

# for num in range(0, 21, 2):
#     if num % 2 == 0:
#         print(f"{num} is even!")
#     else: print(f"{num} is odd!")
# Sum = 0
# i = 0
# while i < 101:
#     if i%2 == 0: Sum+=i
#     i+=1
# print(Sum)
data = [-2, 5, -7, 3]
res = [0 if n < 0 else n for n in data]
print(res)
help(any)