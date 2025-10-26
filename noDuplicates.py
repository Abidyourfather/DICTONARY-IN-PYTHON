students_data = {
"id1": {"name": "Sara",
        "class": "5",
        "subject_integration": 'english,math,science'
        },
"id2": {"name": "Sara",
        "class": "5",
        "subject_integration": 'english,math,science'
        },
"id3": {"name": "Safi",
        "class": "5",
        "subject_integration": 'english,math,science'
        },
"id4": {"name": "David",
        "class": "5",
        "subject_integration": 'english,math,science'
        },

}

result = {} #empty dictionary
for key,value in students_data.items():
    if value not in result.values():
        result[key] = value
print(result)