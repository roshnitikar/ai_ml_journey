#Total bill, how many people, tip percentage, prints tip amount, total with tip, how much each person pays
total_bill = float(input("Total bill? "))
total_people = int(input("How many people? "))
tip_percentage = float(input("Tip %? "))
tip_amount = float(total_bill) * tip_percentage/100
total_with_tip = float(total_bill) + tip_amount
per_person_share = round(total_with_tip / total_people,2)
print("Tip amount:Rs.",tip_amount)
print("Total with tip:Rs.",total_with_tip)
print("Each person pays:Rs.", per_person_share)