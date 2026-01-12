"""program a python code, where the price input should be taken from the user. 
condition 1. amount>=1000 = 10% discount
          2. amount>=5000 = 20% discount
          3. amount>=10000 = 25% discount+flat 500rs off
          4. amount<1000 = no discount  """



amount = int(input("Enter total purchase amount:"))

if amount < 1000:
    final_amount = amount
elif amount < 5000:
    final_amount = amount-(amount * 0.10)
elif amount <10000:
    final_amount = amount-(amount* 0.20)
else:
    final_amount = amount-(amount*0.25)-500

print("Final amount to be paid:",int(final_amount))