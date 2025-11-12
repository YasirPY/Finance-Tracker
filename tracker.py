import pandas as pd
import csv
from datetime import datetime
from data_entry import get_amount,get_category,get_date,get_description


class CSV:
    CSV_File = "Finance_Data.csv"
    COLUMNS = ["Date","Amount","Category","Description"]
    FORMAT = "%d-%m-%Y"

    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_File)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_File,index=False)

    @classmethod
    def add_entry(cls,date,amount,category,description):
        new_entry = {
            "Date" : date,
            "Amount" : amount,
            "Category" : category,
            "Description" : description,
        }
        with open(cls.CSV_File,"a",newline="") as csv_file:
            writer = csv.DictWriter(csv_file,fieldnames=cls.COLUMNS)
            writer.writerow(new_entry)
            print("Entry added successfully.")

    @classmethod
    def get_transactions(cls,start_date,end_date):
        df = pd.read_csv(cls.CSV_File)
        df["Date"] = pd.to_datetime(df["Date"],format=CSV.FORMAT)
        start_date = datetime.strptime(start_date,CSV.FORMAT)
        end_date = datetime.strptime(end_date,CSV.FORMAT)

        mask = (df["Date"] >= start_date) & (df["Date"] <= end_date)
        filtered_data = df.loc[mask].copy()


        if filtered_data.empty:
            print("No transactions found in the given date range")
        else:
            filtered_data["Date"] = filtered_data["Date"].dt.strftime(CSV.FORMAT)
            print(f"\nThe transactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)} :")
            print(filtered_data.to_string(index=False))

            total_income = filtered_data[filtered_data["Category"]=="Income"]["Amount"].sum()
            total_expense = filtered_data[filtered_data["Category"]=="Expense"]["Amount"].sum()
            print("\nSummary : ")
            print(f"The total income is : {total_income} Pkr")
            print(f"The total expense is : {total_expense} Pkr")
            if total_expense > total_income:
                print("There are no savings available")
            else:
                print(f"Net savings : {total_income-total_expense} Pkr")

        return filtered_data
            
            
def add():
    CSV.initialize_csv()

    date = get_date("Enter the date of the transaction (dd-mm-yyyy) or press Enter for today's date :",allow_default=True)
    amount = get_amount()
    category = get_category()
    description = get_description()

    df = CSV.add_entry(date,amount,category,description)


def view():
    CSV.initialize_csv()

    while True:
        try:
            start_date = input("Enter the starting date (dd-mm-yyyy): ")
            datetime.strptime(start_date, "%d-%m-%Y") 
            break  
        except ValueError:
            print("Invalid starting date. Please enter the date in (dd-mm-yyyy) format.")

    while True:
        try:
            end_date = input("Enter the ending date (dd-mm-yyyy): ")
            datetime.strptime(end_date, "%d-%m-%Y") 
            break  
        except ValueError:
            print("Invalid ending date. Please enter the date in (dd-mm-yyyy) format.")

    return CSV.get_transactions(start_date, end_date)

def main():
    while True:
        print("\nPress 1 to add a new transaction.")
        print("Press 2 to view transactions and summary within a date range.")
        print("Press 3 to exit.")
        try:
            user_input = input("Enter your choice : ").strip()
            if not user_input:
                raise ValueError("Input cannot be empty")
            choice = int(user_input)
        except ValueError:
            print("Invalid input please enter a number from (1-3)")
            continue
        
        if choice == 1:
            add()
        elif choice == 2:
            view()
        elif choice == 3:
            print("Exiting...")
            break
        else:
            print("Invalid input please enter a numbet from (1-3)")


if __name__ == "__main__":
    main()


