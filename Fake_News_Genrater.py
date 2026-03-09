#Step 1 for genrating fake news app using python
import random 

#Step 2

print("        -----------------------------------------  ")
print("              Welcome to Fake news app Genrator")
print("        -----------------------------------------  ")

#Step 3

subjects=[
    "Tom Cruise",
    "Bill Gates",
    "Messi",
    "Christanio Ronaldo",
    "PM Shabaz Shareef",
    "Prince Charles",
    "Joe Biden",
    "Cat"]

Actions=[
    "eating samosa",
    "celebrating new year eve",
    "dancing in a",
    "riding a buffalo",
    "playing with monkey",
    "fiffa world cup"]

places=[
    "New york",
    "Trump House",
    "Dehli gate",
    "Effila Tower France",
    "White House",
    "In Kitchen"]

#Step 4

while True:
    subject=random.choice(subjects)
    action=random.choice(Actions)
    place=random.choice(places)

    headline=print(f"\nBreaking News: {subject} {action} {place}")

    choice=input("Do you want to genrate another headline(yes/no):").strip().lower()

    if choice=="no":
        break

print("Thank You for using Fake news Genrating app.")    
