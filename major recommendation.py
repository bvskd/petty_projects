#Input: Name, Age, Gender, Interest(3)
#Output: List of recommended major(2)
#To-do: Compile a list of interests and majors!

name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")
no_int = 3
pi = []
majors = ['computer science', 'Business', 'Art', 'Mechanical Engineering', 'Music', 'Archeology', 'History', 'Education', 'Politics', 'Law', 'Medicine']
interests = ['Stocks', 'Computers', 'Painting', 'Singing', 'Building', 'Dinosauraus', 'Teaching', 'Debate', 'Social Justice', 'Treking', 'Science Fair', 'Biology', 'Procrastination', 'Student Government']
i = 1
while(i<=3):
    inte = input("Enter interest#" + str(i) + ": ")
    if(inte.upper() not in [x.upper() for x in interests]):
        print('Please choose a different interest for the below list')
        print(interests)
    else:
        pi.append(inte)
        i+=1

print('Name: ' + name)
print('Age: ' + age)
print('Gender: ' + gender)
print('Personal Interests: ')
print(pi)