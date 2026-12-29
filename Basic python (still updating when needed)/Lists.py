myFavSong = ["lemon", "uchiage hanabi", "stay", "as it was", "8 letters"]
data = [[1,2,3],[3,1,1],[9,3,1]]
numlist = [1,3,1,45,5,1,3,3]
myFavSong[:2] = ["Kenshi", "Daoko"]
myFavSong[0] = "Lemon"
myFavSong[1] = "Uchiage Hanabi"

def purple(data):
    temp = data[0]
    data[0]= data[-1]
    data[-1] = temp
    pass
purple(data)
print(round(3.5))

