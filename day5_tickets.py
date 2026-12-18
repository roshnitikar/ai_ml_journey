# Movie ticket price based on age

# Age            Price
# under 5        Free
# 5 to 12        Rs 100
# 60 and above   Rs 120 (senior)
# everyone else  Rs 200

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age entered.")
elif age < 5:
    print("Ticket price: Free")
elif age <= 12:
    print("Ticket price: Rs 100")
elif age >= 60:
    print("Ticket price: Rs 120 (senior)")
else:
    print("Ticket price: Rs 200")