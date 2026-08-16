#collecting personal information from the user
FirstName = input("Enter your name:")
surname = input("Enter your surname:")
print(f"Welcome {FirstName.upper().title()} {surname.upper().title()}!")

age = int(input("Enter your age:"))
print(f"Your are {age} years old.")

favouriteNumber = float(input("Enter your Favourite number:"))
print(f"Your Favourite number is {round(favouriteNumber, 2)}.")

#calculate and display the age in months
age_in_months = age * 12
print("Your age in months is", age_in_months)

type(FirstName)
type(surname) 
type(age)
type(favouriteNumber)