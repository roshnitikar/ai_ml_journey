#Create day6_shopping.py (laptop or Pydroid). It should:

#ask how many items you bought
#use a for loop to ask the price of each item, one by one
#add them up (piggy bank pattern)
#print the total and the average price per item

items = int(input("How many items did you buy? "))
total_price = 0
for i in range(items):
    price = float(input("Enter the price of an item: "))
    total_price+=price

print("Total price: Rs. ", total_price)
average_price = round(total_price/ items , 2)
print("Average price per item: Rs. ", average_price)
