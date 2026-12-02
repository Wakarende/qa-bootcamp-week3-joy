# Dictionary: A collection which is unordered, changeable and indexed. No duplicate members. 

# Create dict 
person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}

# use constructor 
# person2 = dict(first_name = 'Sara', last_name = 'Williams')

# print(person, type(person))
# Get value 
print(person['first_name'])
print(person.get('last_name'))
# print(person2, type(person2))

# Add key/value 
person['phone'] = '12345677'

print(person)

# Get dict keys 
print(person.keys())

# Get dict items 
print(person.items())

# Copy a dictionary 
person2 = person.copy()
person2['city'] = 'Boston'
print(person2)

# Remove an item 
del(person['age'])
print(person)

person.pop('phone')
print(person)

# Clear 
person.clear()
print(person)

# Get length 
print(len(person2))

# List of dict 
people = [
    {'name': 'Martha', 'age': 30},
    {'name': 'Kevin', 'age': 25}
]

print(people[1]['name'])