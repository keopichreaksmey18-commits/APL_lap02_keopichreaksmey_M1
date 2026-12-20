amount = int(input("Enter top-up amount (KHR): "))
while amount <= 0:
    print("Invalide amount.")
    amount = int(input("Enter top-up amount again: "))
    
    print("Accepted:", amount, "KHR")
    