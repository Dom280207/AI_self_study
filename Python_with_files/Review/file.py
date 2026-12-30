import json
with open("Python_with_files/Review/jsonfile.json", "r") as rf:
    with open("Python_with_files/Review/jsonfile_copy.json", "w") as wf:
        data = json.load(rf)
        json.dump(data, wf, indent = 2)
    