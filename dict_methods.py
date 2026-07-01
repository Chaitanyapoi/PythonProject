#Dictionary methods
students={1:'amar',2:'Lio',3:'john',4:'Kim'}
print(students.keys())
print(students.values())
for key,value in students.items():
    print(key,"=",value)
dict1=students
print(dict1)
dict1[1]='Mak'
print(students)



