# theory will be written in Notebook
# this file is just for testing code
import json
# people_string = '''
# {
#   "people": [
#     {
#       "name": "John Smith",
#       "phone": "615-555-7164",
#       "emails": ["johnsmith@bogusemail.com", "john.smith@work-place.com"],
#       "has_license": false
#     },
#     {
#       "name": "Jane Doe",
#       "phone": "560-555-5153",
#       "emails": null,
#       "has_license": true
#     }
#   ]
# }
# '''
# data = json.loads(people_string)
# print(data['people'][1]['name'])
# new_string = json.dumps(data, indent = 2)
# print(new_string)

with open("Python_with_files/JSON_data/test.json", "r") as f:
    data = json.load(f)
for student in data['students']:
    del student["is_active"]
with open("Python_with_files/JSON_data/new_file.json", "w") as f:
    json.dump(data, f, indent=2)