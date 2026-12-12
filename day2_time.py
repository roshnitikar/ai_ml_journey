#a food-delivery app shows the time as minutes. Ask the user for a number of minutes and print it as hours and minutes.

number_of_minutes = int(input("Number of minutes? "))
hours = number_of_minutes // 60
minutes = number_of_minutes % 60
print("Number of minutes:", number_of_minutes)
print("In hours and minutes: ", hours,"hrs", minutes,"minutes")