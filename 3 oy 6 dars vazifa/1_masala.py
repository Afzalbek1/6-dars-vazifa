import json

try: 
  with open("data.json","r") as f: 
    data=json.load(f)
    print(data)
except: 
  print("File Not Found")