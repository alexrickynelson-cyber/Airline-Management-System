import matplotlib.pyplot as plt
import pandas as pd

# Set pandas display options
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

def login():
    while True:
        n = input("ENTER PASSWORD: ")
        p = input("ENTER USER NAME: ")

        if n == 'alex' and p == 'a123':
            print("Valid user")
            print("Logged in successfully")
            break
        else:
            print("Incorrect password or login")
            print("Re-enter")

def show_all():
    df = pd.read_csv("project.csv")
    print(df)

def intro():
    print("\n\n\n\n\n")
    print("* WELCOME TO AIRPORT INFO SYSTEM *")
    print("\t\t\t Designed By: ALEX NELSON")
    print("\t\t\t Class: XII SCIENCE")
    print("\t\t\t Session: 2024-25")
    input("PRESS ANY KEY TO CONTINUE...")  # Wait for user input

def add_new():
    PassengerName = input("Enter Name: ")
    Age = input("Enter Age: ")
    Gender = input("Enter Gender: ")
    FlightName = input("Enter Flight Name: ")
    FlightNumber = input("Enter Flight Number: ")
    DEPARTURE_TIME= input("Enter DEPARTURE_TIME : ")
    ARRIVAL_TIME =input("Enter ARRIVAL_TIME : ")
    TIME_DURATION=input("Enter TIME_DURATION: ")
    FROM=input("Enter FROM : ")
    TO=input("Enter TO: ")


    df = pd.read_csv("project.csv")
    new_record = pd.DataFrame([PassengerName, Age, Gender, FlightName, FlightNumber,DEPARTURE_TIME,ARRIVAL_TIME ,TIME_DURATION,FROM,TO
], 
                               columns=df.columns)
    df = pd.concat([df,new_record], ignore_index=True)
    df.to_csv("project.csv", index=False)
    print("Record added")

def search_passenger_name():
    n = input("ENTER PASSENGER NAME TO SEARCH: ")
    cdf = pd.read_csv("project.csv")
    df = cdf.loc[cdf["Passenger Name"] == n]

    if df.empty:
        print("Invalid name")
    else:
        print(df)

def search_flight_number():
    r = input("Enter Flight Number to search: ")
    qdf = pd.read_csv("project.csv")
    df = qdf.loc[qdf["FlightNumber"] == r]

    if df.empty:
        print("Invalid Flight Number")
    else:
        print(df)

def remove():
    r = input("Enter Passenger Name to delete: ")
    df = pd.read_csv("project.csv")
    df = df[df["PassengerName"] != r]

    df.to_csv("project.csv", index=False)
    print("Record removed")

def clear():
    for _ in range(65):
        print()

def show_graph():
    df = pd.read_csv("project.csv")
    plt.hist(df['FlightName'], bins=10)  # Adjust bins as necessary
    plt.title('Flight Name Distribution')
    plt.xlabel('Flight Name')
    plt.ylabel('Frequency')
    plt.show()

def modify():
    choice = int(input("Enter 1 to remove column and 2 to add column: "))
    df = pd.read_csv("project.csv")

    if choice == 1:
        col_name = input("Enter column name to delete: ")
        if col_name in df.columns:
            df.drop(columns=[col_name], inplace=True)
            print(f"Column '{col_name}' removed.")
        else:
            print("Column not found.")

    elif choice == 2:
        col_name = input("Enter column name to add: ")
        col_value = input("Enter default column value: ")
        df[col_name] = col_value
        print(f"Column '{col_name}' added with default value.")

    df.to_csv("project.csv", index=False)
    print("\n\n\n Press any key to continue...")
    input()

# START OF THE PROGRAM
login()
intro()

ch = 0
while ch != 8:
    # MENU OF PROGRAM
    print("\t\t\t MAIN MENU")
    print("\t1. SHOW ALL")
    print("\t2. ADD DATA")
    print("\t3. SEARCH BY FLIGHT NUMBER")
    print("\t4. SEARCH BY PASSENGER NAME")
    print("\t5. UPDATE DATA")
    print("\t6. DELETE DATA")
    print("\t7. SHOW CHART")
    print("\t8. EXIT")
    ch = int(input("Select Your Option (1-8): "))

    if ch == 1:
        show_all()
        input("PRESS ANY KEY TO CONTINUE............")
    elif ch == 2:
        clear()
        add_new()
    elif ch == 3:
        clear()
        search_flight_number()
    elif ch == 4:
        clear()
        search_passenger_name()
    elif ch == 5:
        clear()
        modify()
    elif ch == 6:
        clear()
        remove()
    elif ch == 7:
        clear()
        show_graph()
    elif ch == 8:
        clear()
        print("Thanks for using the system!")
        break
    else:
        print("Invalid option, please try again.")
