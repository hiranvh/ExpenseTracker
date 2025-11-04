import numpy as np
import pandas as pd
from datetime import datetime 

df = pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Type'])

while True:
    choice = int(input("\nSelect One of the value from below:\n"
    "1.Add Transaction\n"
    "2.View All Transactions\n"
    "3.Generate Monthly Report\n"
    "4.Exit\n"
    "Enter choice:"))

    if choice == 1:
        try:
            input_date = input("Enter date (YYYY-MM-DD):")
            date = datetime.strptime(input_date,"%Y-%m-%d").date()

            input_category = input("Enter category:")

            input_amount = int(input("Enter amount:"))

            while True:
                input_type = (input("Enter type (Income/Expense):")).strip().capitalize()
                if input_type in ["Income","Expense"]:
                    print("✅ Transaction added!")
                    break
                else:
                    print("Invalid type! Please enter either 'Income' or 'Expense'.")
            

            
            df = pd.concat([
                    df,
                    pd.DataFrame({
                        'Date': [date],
                        'Category': [input_category],
                        'Amount': [input_amount],
                        'Type': [input_type]
                    })
                ], ignore_index=True)

    
        except ValueError:
            print("Invalid input! Please try again\n")

    elif choice == 2:
        if df.empty:
            print("No Transaction Found")
        else:
            print("\nAll Transactions:")
            print(df)

    elif choice == 4:
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please select a valid option.")


    

