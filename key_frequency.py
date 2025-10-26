#Initialize dictionary
test_dict = {"Coding" : 2, "is" : 2,  "best" : 3, "Brain" : 2, "Develop" : 7}
#pritnting original dictonary
print("The original dictonary : " + str(test_dict))

# Using a Loop
# Selective key values in dictionary
count = 0
for key in test_dict:
    if test_dict[key] == 2:
        count += 1
#printing result
print("Frequency of K is :" + str(count))