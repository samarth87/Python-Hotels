print("Hello! Welcome to management system of Python Hotels.")
print("\n1. Dine-In Order System")
print("2. Payment System")
print("3. Booking System")
print("4. Complaint System")
print("5. Online Order\n")

choice = int(input("Enter Your Choice: "))

# ---------------- DINE-IN ----------------
if choice == 1:
    print("\n================= || Python Cafe || =================")
    print("                     || Food Menu ||\n")
    print("|| Starters ||                          || Drinks ||")
    print("1. Manchurian Dry : 180            9. Fresh Lime   : 90")
    print("2. French Fries   : 120            10. Oreo Shake  : 120")
    print("3. Spring Rolls   : 120            11. Banana Shake: 120")
    print("4. Kurkure Momos  : 170            12. Mango Shake : 150")
    print("\n|| Main Course ||                        || Dessert ||")
    print("5. Dal Makhani   : 280            13. Rasmalai   : 80")
    print("6. Kadai Paneer  : 320            14. Ice Cream  : 40")
    print("7. Mix Veg       : 180            15. Pastry     : 35")
    print("8. Aloo 2 Pyaza  : 220            16. Rabree     : 90")
    print("\nHalf Plate = Half Price | GST Inclusive\n")

    prices = [180, 120, 120, 170, 280, 320, 180, 220,
              90, 120, 120, 150, 80, 40, 35, 90]
    dishes = ["Manchurian Dry", "French Fries", "Spring Rolls", "Kurkure Momos",
              "Dal Makhani", "Kadai Paneer", "Mix Veg", "Aloo 2 Pyaza",
              "Fresh Lime", "Oreo Shake", "Banana Shake", "Mango Shake",
              "Rasmalai", "Ice Cream", "Pastry", "Rabree"]

    fdd = int(input("Enter total no of dishes: "))
    total = 0
    for i in range(fdd):
        d = input("Enter dish name (case-sensitive): ")
        if d not in dishes:
            print("Invalid dish! Skipping...")
            continue
        idx = dishes.index(d)
        qty_type = input("Half or Full? ").lower()
        if qty_type == "half":
            total += prices[idx] / 2
        else:
            total += prices[idx]

    print("\nYour Bill: ₹", total)

    # ------ PAYMENT AFTER DINE-IN ------
    # print("\nProceed to Payment:")
    # name = input("Enter Your Name: ")
    # print("Payment Options:\n1. Credit Card\n2. Debit Card\n3. UPI")
    # method = int(input("Choose method: "))
    # if method in [1, 2]:
    #     card = input("Enter Card Number: ")
    #     cvv = input("Enter CVV: ")
    #     otp = input("Enter OTP: ")
    # elif method == 3:
    #     vpa = input("Enter UPI ID: ")
    #     print("Approve in your UPI app within 5 minutes.")
    # else:
    #     print("Invalid method.")
    #     exit()
    # print(f"Thank You {name}, Your Payment of ₹{total} was Successful!")

# ---------------- PAYMENT ----------------
elif choice == 2:
    print("\nWelcome to Payment Gateway of Python Cafe")
    name = input("Enter Your Name: ")
    amount = int(input("Enter Bill Amount: "))
    print("Payment Options:\n1. Credit Card\n2. Debit Card\n3. UPI")
    method = int(input("Choose method: "))

    if method in [1, 2]:
        card = input("Enter Card Number: ")
        cvv = input("Enter CVV: ")
        otp = input("Enter OTP: ")
    elif method == 3:
        vpa = input("Enter UPI ID: ")
        print("Approve in your UPI app within 5 minutes.")
    else:
        print("Invalid method.")
        exit()

    print(f"Thank You {name}, Your Payment of ₹{amount} was Successful!")

# # ---------------- BOOKING ----------------
# elif choice == 3:
#     print("\nWelcome to Booking System of Python Cafe")
#     print("1. Room Booking\n2. Table Reservation\n3. Hall/Lawn Booking")
#     b = int(input("Enter your choice: "))

#     if b == 1:
#         print("1. AC Single : 1200\n2. AC Double : 1500\n3. Non-AC Single: 800\n4. Non-AC Double: 1000")
#         room = int(input("Choose Room: "))
#         cost = [1200, 1500, 800, 1000]
#         if 1 <= room <= 4:
#             print(f"Great Choice! Pay ₹{cost[room-1]} at check-in.")
#         else:
#             print("Invalid choice.")
#     elif b == 2:
#         name = input("Enter Your Name: ")
#         guests = int(input("No of Guests: "))
#         time = input("Arrival Time: ")
#         print(f"Dear {name}, Your Table for {guests} Guests is reserved at {time}.")
#     elif b == 3:
#         print("1. Lawn Booking\n2. Hall Booking\n3. Both")
#         occ = int(input("Enter choice: "))
#         if occ in [1, 2, 3]:
#             print("Thank You! Your Booking is Successful.")
#         else:
#             print("Invalid choice.")

# ---------------- BOOKING ----------------
elif choice == 3:
    print("\nWelcome to Booking System of Python Cafe")
    print("1. Room Booking\n2. Table Reservation\n3. Hall/Lawn Booking")
    b = int(input("Enter your choice: "))

    if b == 1:
        print("1. AC Single : 1200\n2. AC Double : 1500\n3. Non-AC Single: 800\n4. Non-AC Double: 1000")
        room = int(input("Choose Room: "))
        cost = [1200, 1500, 800, 1000]
        if 1 <= room <= 4:
            print(f"Great Choice! Pay ₹{cost[room-1]} at check-in.")
            
            # Payment Option
            print("\n--- Payment Options ---")
            print("1. UPI\n2. Debit/Credit Card\n3. Net Banking\n4. Pay at Counter")
            pay = int(input("Choose Payment Method: "))
            if pay in [1, 2, 3]:
                print("Payment Successful ✅")
            elif pay == 4:
                print("Please pay at counter during check-in.")
            else:
                print("Invalid payment option.")

        else:
            print("Invalid choice.")

    elif b == 2:
        name = input("Enter Your Name: ")
        guests = int(input("No of Guests: "))
        time = input("Arrival Time: ")
        print(f"Dear {name}, Your Table for {guests} Guests is reserved at {time}.")
        
        # Payment Option
        print("\n--- Payment Options ---")
        print("1. UPI\n2. Debit/Credit Card\n3. Net Banking\n4. Pay at Counter")
        pay = int(input("Choose Payment Method: "))
        if pay in [1, 2, 3]:
            print("Payment Successful ✅")
        elif pay == 4:
            print("Please pay at counter when you arrive.")
        else:
            print("Invalid payment option.")

    elif b == 3:
        print("1. Lawn Booking\n2. Hall Booking\n3. Both")
        occ = int(input("Enter choice: "))
        if occ in [1, 2, 3]:
            print("Thank You! Your Booking is Successful.")
            
            # Payment Option
            print("\n--- Payment Options ---")
            print("1. UPI\n2. Debit/Credit Card\n3. Net Banking\n4. Pay at Counter")
            pay = int(input("Choose Payment Method: "))
            if pay in [1, 2, 3]:
                print("Payment Successful ✅")
            elif pay == 4:
                print("Please pay at counter.")
            else:
                print("Invalid payment option.")
        else:
            print("Invalid choice.")



# ---------------- COMPLAINT ----------------
elif choice == 4:
    name = input("Enter your name: ")
    print("Complaint against:\n1. Waiter\n2. Booking\n3. Payment\n4. Other")
    comp = int(input("Enter choice: "))
    detail = input("Enter complaint details: ")
    print(f"Sorry {name}, we will resolve your issue soon.")

# ---------------- ONLINE ORDER ----------------
elif choice == 5:
    print("\nWelcome to Python Cafe - Online Order")
    print("============== Online Menu ==============")
    print("1. Manchurian Dry : 240")
    print("2. French Fries   : 240")
    print("3. Spring Rolls   : 240")
    print("4. Kurkure Momos  : 240")
    print("5. Dal Makhani    : 240")
    print("6. Kadai Paneer   : 240")
    print("7. Mix Veg        : 240")
    print("8. Aloo 2 Pyaza   : 240")
    print("9. Fresh Lime     : 240")
    print("10. Oreo Shake    : 240")
    print("11. Banana Shake  : 240")
    print("12. Mango Shake   : 240")
    print("13. Rasmalai      : 240")
    print("14. Ice Cream     : 240")
    print("15. Pastry        : 240")
    print("16. Rabree        : 240")
    print("=========================================")

    dishes = ["Manchurian Dry", "French Fries", "Spring Rolls", "Kurkure Momos",
              "Dal Makhani", "Kadai Paneer", "Mix Veg", "Aloo 2 Pyaza",
              "Fresh Lime", "Oreo Shake", "Banana Shake", "Mango Shake",
              "Rasmalai", "Ice Cream", "Pastry", "Rabree"]
    prices = [240] * 16

    fdd = int(input("Enter total no of dishes: "))
    total = 0
    for i in range(fdd):
        d = input("Enter dish name (case-sensitive): ")
        if d not in dishes:
            print("Invalid dish! Skipping...")
            continue
        idx = dishes.index(d)
        qty_type = input("Half or Full? ").lower()
        if qty_type == "half":
            total += prices[idx] / 2
        else:
            total += prices[idx]

    print("\nYour Bill: ₹", total)

    # ------ PAYMENT AFTER ONLINE ORDER ------
    print("\nProceed to Payment:")
    name = input("Enter Your Name: ")
    print("Payment Options:\n1. Credit Card\n2. Debit Card\n3. UPI\n4. Cash on Delivery")
    method = int(input("Choose method: "))
    if method in [1, 2]:
        card = input("Enter Card Number: ")
        cvv = input("Enter CVV: ")
        otp = input("Enter OTP: ")
    elif method == 3:
        vpa = input("Enter UPI ID: ")
        print("Approve in your UPI app within 5 minutes.")
    elif method == 4:
        print("Pay cash when your order arrives.")
    else:
        print("Invalid method.")
        exit()
    print(f"Thank You {name}, Your Online Order Payment of ₹{total} is Successful!")

else:
    print("Invalid option!")
1