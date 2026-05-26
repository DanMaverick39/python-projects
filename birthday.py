import datetime
current_year = datetime.datetime.now().year

name = input("What is your name?: \n")
age = int(input(f"How old are you {name}?\n"))
birth_year = current_year - age
print(f"Wow {name}, you were born in the year {birth_year}")
print(f"And you'll be 100 years in the year {birth_year + 100} ")
