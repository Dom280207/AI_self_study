#link video: https://www.youtube.com/watch?v=q5uM4VKywbA
# this file is for testing code. Theory will be written in my note book
import csv
# writing
# with open("writtenFile.csv", "w") as wf:
#     fieldNames = ["name", "age", "ID"]
#     csv_writer = csv.DictWriter(wf, fieldnames = fieldNames)
#     csv_writer.writeheader()
#     csv_writer.writerow({"name": "dat", "age":"19", "ID":"26125017"})
# with open("writtenFile.csv", "a") as wf:
#     csv_writer = csv.writer(wf)
#     csv_writer.writerow(["Tien", "18", "26515010"])
#     csv_writer.writerow(["Thanh", "20", "24157801"])


# reading
# with open("writtenFile.csv", "r") as rf:
#     csv_reader = csv.reader(rf, delimiter = ',')
#     next(csv_reader)
#     for line in csv_reader:
#         print(line[0], line[2], sep = " ")

# with open("writtenFile.csv", "r") as rf:
#     csv_reader = csv.DictReader(rf, delimiter = ",")
#     for line in csv_reader:
#         print(line["name"], line["ID"], sep = " ")
