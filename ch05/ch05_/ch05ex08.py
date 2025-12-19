p_list = [
    {"no": 1, "name":"hong", "phone":"010-1111-1111"},
    {"no": 2, "name":"kim", "phone":"010-1111-1112"},
    {"no": 3, "name":"lee", "phone":"010-1111-1113"},
    {"no": 4, "name":"park", "phone":"010-1111-1114"}
]

seq = 5

name = input("성명: ")
phone = input("전화번호: ")
person2 = {
    "no": seq,
    "name": name,
    "phone": phone
}

p_list.append(person2)
seq += 1

print(p_list)