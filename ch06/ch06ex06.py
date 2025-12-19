phonebook = {    
    "p_list": [
        {"no": 1, "name": "user01", "phone":"010-1111-1111"},
        {"no": 2, "name": "user02", "phone":"010-1111-2222"},
        {"no": 3, "name": "user03", "phone":"010-1111-3333"}
    ],
    "nextNo": 4
}

import json

with open("phonebook.json", "w", encoding="utf-8") as f:
    json.dump(phonebook, f, ensure_ascii=False, indent=2)


with open("phonebook.json", "r", encoding="utf-8") as f:
    loaded_phonebook = json.load(f)


print(loaded_phonebook["p_list"], ":", loaded_phonebook["nextNo"])