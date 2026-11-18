user_input = int(input("Enter element: "))

element = []
i = 0
while i < user_input:
    user = int(input("Enter number: "))
    element.append(user)
    i = i+ 1

def max_number(element):
    maximum = element[0]
    for i in element:
        if maximum < i:
            maximum = i
    return maximum

print(max_number(element))
                