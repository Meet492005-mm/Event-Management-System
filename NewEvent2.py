import mysql.connector
from mysql.connector import Error
import datetime
import matplotlib.pyplot as plt
from tabulate import tabulate
from termcolor import colored
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="Event",
            port="3306"
        )
        if conn.is_connected():
            return conn
    except Error as e:
        print("Error while connecting to MySQL", e)
        return None
conn = connect_db()
if conn:
    cursor = conn.cursor()
else:
    print("Connection failed")
    exit()
class Connect:
    def __init__(self):
        self.connection = connect_db()
        if not self.connection:
            print("Database Connection Failed. Exiting....")
            exit()
        self.cursor = self.connection.cursor()
    def Main(self):
        connection=connect_db()
        if not connection:
            print("Database Connection Failed. Exiting....")
            return
        cursor=connection.cursor()
        while True:    
            print("**********************************")
            print("Welcome To Event Management System")
            print("**********************************")
            options=[
            ["Press 1","To Sign In As New Manager"],
            ["Press 2 ","To Sign In As New Customer"],
            ["Press 3 "," To Sign In As Existing Manager"],
            ["Press 4 ","To Sign In As Existing Customer"],
            ["Press 5 ","TO Generate Report of Manager"],
            ["Press 6 ","TO Exit the System"]
            ]
            print(colored("\n Main Menu","red",attrs=['bold']))
            print(tabulate(options,headers=[colored("Option","blue"),colored("Description","blue")],tablefmt="double_grid"))
            print()
            choice=input("Enter Your Choice....")
            if choice=='1':
                m=Manager(cursor,connection)
                m.login_manager()
            elif choice=='2':
                c=Customer(cursor,connection)
                c.add_customer()
            elif choice=='3':
                m=Manager(cursor,connection)
                m.check_manager()
                while True:
                    manager_options = [ 
                        ["Press 1", "Customer Menu"],
                        ["Press 2", "Event Menu"],
                        ["Press 3", "PartyPlot Menu"],
                        ["Press 4", "Banquet-Hall Menu"],
                        ["Press 5", "Exit"]
                    ]
                    print(colored("\n Manager Menu", "red", attrs=['bold']))
                    print(tabulate(manager_options, headers=[colored("Option", "blue"), colored("Description", "blue")], tablefmt="double_grid"))
                    try:
                        choice = int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                        continue
                    if choice==1:
                        while True:
                            customer_options= [
                                [" Press 1"," Add Customer"],
                                [" Press 2"," Delete Customer"],
                                [" Press 3"," Search Customer"],
                                [" Press 4","View All Customer"],
                                [" Press 5","Update Customer"],
                                [" Press 6","Generate Customer Report"],
                                [" Press 7","Back to Manager Menu"],
                                [" Press 8","Exit"]
                            ]
                            print(colored("\n Customer Menu", "red", attrs=['bold']))
                            print(tabulate(customer_options, headers=[colored("Option", "blue"), colored("Description", "blue")], tablefmt="double_grid"))
                            try:
                                choice = int(input("Enter your choice: "))
                            except ValueError:
                                print("Invalid input. Please enter a number.")
                                continue
                            c=Customer(cursor,connection)
                            if choice==1:
                                Customer(cursor,connection).add_customer()
                            elif choice == 2:
                                Customer(cursor,connection).delete_customer()
                            elif choice == 3:
                                Customer(cursor,connection).search_customer()
                            elif choice == 4:
                                Customer(cursor,connection).view_customer()
                            elif choice == 5:
                                Customer(cursor,connection).update_customer()
                            elif choice==6:
                                Customer(cursor,connection).Generate_Customer_Report()
                            elif choice==7:
                                break
                            elif choice==8:
                                exit()
                            else:
                                print("Invalid Choice...Returning to Main Menu...")
                    elif choice==2:
                        while True:
                            event_options= [
                                [" Press 1"," Add Event"],
                                [" Press 2 ","Delete Event"],
                                [" Press 3","Search Event"],
                                [" Press 4","View All Event"],
                                [" Press 5","Update Event"],
                                [" Press 6","Generate Event Report"],
                                [" Press 7","Back to Manager Menu"],
                                ["Press 8","Exit"]
                            ]
                            print(colored("\n Event Menu", "red", attrs=['bold']))
                            print(tabulate(event_options, headers=[colored("Option", "blue"), colored("Description", "blue")], tablefmt="double_grid"))
                            print()
                            print("Enter Your Choice....")
                            try:
                                choice = int(input("Enter your choice: "))
                            except ValueError:
                                print("Invalid input. Please enter a number.")
                                continue
                            if choice==1:
                                Event(cursor,connection).add_event()
                            elif choice == 2:
                                Event(cursor, connection).delete_event()
                            elif choice == 3:
                                Event(cursor, connection).search_event()
                            elif choice == 4:
                                Event(cursor, connection).view_event()
                            elif choice ==5:
                                Event(cursor, connection).update_event()
                            elif choice == 6:
                                Event(cursor,connection).Generate_Event_Report()
                            elif choice==7:
                                break
                            elif choice==8:
                                exit()
                            else:
                                print("Invalid Choice...")
                    elif choice==3:
                        while True:
                            partyplot_options = [
                            [" Press 1"," Add PartyPlot"],
                            [" Press 2"," Delete PartyPlot"],
                            [" Press 3"," Search PartyPlot"],
                            [" Press 4","Update PartPlot Details"],
                            [" Press 5"," View All PartyPlot"],
                            [" Press 6"," Generate Party Plot Report"],
                            [" Press 7"," Generate Party Plot Graph"],
                            [" Press 8"," Back to Manager Menu"],
                            [ "Press 9","Exit"]
                            ]
                            print(colored("\n PartyPlot Menu", "red", attrs=['bold']))
                            print(tabulate(partyplot_options, headers=[colored("Option", "blue"), colored("Description", "blue")], tablefmt="double_grid"))
                            print("Enter Your Choice....")
                            try:
                                choice = int(input("Enter your choice: "))
                            except ValueError:
                                print("Invalid input. Please enter a number.")
                                continue
                            if choice==1:
                                PartyPlot(cursor,connection).add_party_plot()
                            elif choice == 2:
                                PartyPlot(cursor, connection).delete_party_plot()
                            elif choice == 3:
                                PartyPlot(cursor, connection).search_party_plot()
                            elif choice == 4:
                                PartyPlot(cursor, connection).update_party_plot()
                            elif choice==5:
                                PartyPlot(cursor, connection).view_Party_Plot_List()
                            elif choice == 6:
                                PartyPlot(cursor,connection).Generate_PartyPlot_Report()
                            elif choice == 7:
                                PartyPlot(cursor,connection).PartyPlot_Graph()
                            elif choice==8:
                                break
                            elif choice==9:
                                exit()
                            else:
                                print("Invalid Choice...Returning to Main Menu...")
                    elif choice==4:
                        while True:
                            banquethall_options = [
                                [" Press 1"," Add BanquetHall"],
                                [" Press 2 ","Delete  BanquetHall"],
                                [" Press 3","Search","BanquetHall"],
                                [" Press 4","Update  BanquetHall Details"],
                                [" Press 5","View All  BanquetHall"],
                                [" Press 6"," Generate Banquet Hall Report"],
                                [" Press 7"," Generate Banquet Hall Graph"],
                                [" Press 8","Back to Manager Menu"],
                                [" Press 9"," Exit"]
                            ]
                            print(colored("\n PartyPlot Menu", "red", attrs=['bold']))
                            print(tabulate(banquethall_options, headers=[colored("Option", "blue"), colored("Description", "blue")], tablefmt="double_grid"))
                            print("Enter Your Choice....")
                            try:
                                choice = int(input("Enter your choice: "))
                            except ValueError:
                                print("Invalid input. Please enter a number.")
                                continue
                            if choice ==1:
                                BanquetHall(cursor, connection).add_banquet_hall()
                            elif choice == 2:
                                BanquetHall(cursor, connection).delete_banquet_hall()
                            elif choice == 3:
                                BanquetHall(cursor, connection).search_banquet_hall()
                            elif choice == 4:
                                BanquetHall(cursor, connection).update_banquet_hall()
                            elif choice == 5:
                                BanquetHall(cursor, connection).view_banquet_hall_List()
                            elif choice == 6:
                                BanquetHall(cursor,connection).Generate_BanquetHall_Report()
                            elif choice == 7:
                                BanquetHall(cursor,connection).BanquetHall_Graph()
                            elif choice==8:
                                break
                            elif choice==9:
                                exit()
                            else:
                                print("Invalid Choice...Returning to Main Menu...")
                    elif choice==5:
                        break
                    else:
                        print("Invalid Choice")  
            elif choice=='4':
                c=Customer(cursor,connection)
                c.check_customer()
                while True:
                    customer_options = [
                        [" Press1"," Book Event"],
                        [" Press2","Back to Main Menu"],
                        [" Press 3 ","Exit"]
                    ]
                    print(colored("\n Customer Menu", "red", attrs=['bold']))
                    print(tabulate(customer_options, headers=[colored("Option", "blue"), colored("Description", "blue")], tablefmt="double_grid"))
                    choice=int(input("Enter Your Choice...."))
                    if choice== 1:
                        B=Booking(cursor,connection)
                        B.book_event()
                    elif choice == 2:
                        break
                    elif choice == 3:
                        exit()
                    else:
                        print("Invalid Choice...Returning to Main Menu...")
            elif choice=='5':
                Manager(cursor,connection).Generate_Manager_Report()
            elif choice=='6':
                exit()
            else:
                print("Invalid Choice")
class Manager:
    def __init__(self, cursor, connection):
        self.cursor = cursor
        self.connection = connection
        print('Manager')
    def login_manager(self):
        try:
            ManagerFirstname = input("Enter Your FirstName:")
            ManagerLastname = input("Enter Your LastName:")
            if ManagerFirstname.isalpha() and  ManagerLastname.isalpha():
                print("First name and last name has only alphabets.")
                ManagerPassword = ManagerFirstname[0] + ManagerFirstname[-1] + ManagerLastname[0] + ManagerLastname[-1]
                print("Generated Manager Password:=  "+ManagerPassword)
                while True:
                    ManagerEmail = input("Enter customer email: ")
                    if "@"  in ManagerEmail and "." in ManagerEmail and ManagerEmail.endswith(".com"):
                        print("Your Entered Email is Valid")
                        break
                    else:
                        print("Your Entered Email is Invalid")
                while True:
                    ManagerPhoneno=input("Enter Your Mobile Number")
                    if len(ManagerPhoneno)==10 and ManagerPhoneno.isdigit():
                        break
                    else:
                        print("---Please Enter a Valid Number!---")
                s1 = "INSERT INTO Manager (ManagerFirstname,ManagerLastname,ManagerPassword,ManagerEmail,ManagerPhoneno) VALUES (%s,%s,%s,%s,%s)"
            else:
                print("First name and last name  not containing only alphabets.")
                exit()
            try:
                self.cursor.execute(s1, (ManagerFirstname,ManagerLastname,ManagerPassword,ManagerEmail,ManagerPhoneno))
                self.connection.commit()
                print("Login Successful")
            except:
                print("Invalid Credentials")
                exit()
        except Exception as e:
            print("An error occurred:", str(e))
    def check_manager(self):
        try:
            Manager_Id = input("Enter your Manager ID You Want to Check:")
            if  not Manager_Id.isdigit():
                raise ValueError("Invalid input! Manager Id must be a Integer.")
            query_check="SELECT * FROM Manager WHERE Manager_Id = %s"
            self.cursor.execute(query_check, (Manager_Id,))
            if self.cursor.fetchone():
                print("Manager ID exists in the database.")
                Manager_Password=input("Enter Manager Password:")
                query_check_password="SELECT * FROM Manager WHERE Manager_Id = %s AND ManagerPassword = %s"
                self.cursor.execute(query_check_password, (Manager_Id, Manager_Password))
                if self.cursor.fetchone():
                    print("Manager Password is correct.")
                else:
                    print("Manager Password is incorrect.")
                    exit()         
            else:
                print("Manager ID does not exist in the database.")
                exit()
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
            exit()

    def Generate_Manager_Report(self):
        print("Manager Report")
        try:
            Manager_Id=input("Enter Manager ID:")
            if not Manager_Id.isdigit():
                raise ValueError("Invalid input! Manager_Id must be a number.")
            query_check = "SELECT * FROM Manager WHERE Manager_Id = %s"
            self.cursor.execute(query_check, (Manager_Id,))
            Manager=self.cursor.fetchone()
            if Manager:
                print("Manager found!")
                Manager_details=(
                    f"Manger_ID :{Manager[0]}\n"
                    f"Manger_FirstName :{Manager[1]}\n"
                    f"Manger_LastName :{Manager[2]}\n"
                    f"Manger_Password :{Manager[3]}\n"
                    f"Manger_Email :{Manager[4]}\n"
                    f"Manger_PhoneNo :{Manager[5]}\n"
                )
                file_name=f"Manager_{Manager_Id}.txt"
                try:
                    with open(file_name, "w") as file:
                        file.write(Manager_details)
                    print(f"Employee data has been written to '{file_name}'")
                except ValueError as file_error:
                    print("Error writing to file:", file_error)
            else:
                print("Manager not found!")
        except ValueError as ve:
            print(f"Error: {ve}")


class Customer:
    def __init__(self,cursor,connection):
        self.cursor = cursor
        self.connection = connection
    def add_customer(self):
        try:
            CustomerFirstName = input("Enter Customer First Name:= ")
            CustomerLastName=input("Enter Customer Last Name:= ")
            if  CustomerFirstName.isalpha() and  CustomerLastName.isalpha():
                print("First name and last name has only alphabets.")
                CustomerPassword = CustomerFirstName[0] + CustomerFirstName[-1] + CustomerLastName[0] + CustomerLastName[-1]
                print("Generated Customer Password:=  "+CustomerPassword)  
                while True:
                    CustomerEmail = input("Enter customer email:= ")
                    if "@"  in CustomerEmail and "." in CustomerEmail and CustomerEmail.endswith(".com"):
                        print("Your Entered Email is Valid")
                        break
                    else:   
                        print("Your Entered Email is Invalid")
                while True:
                    CustomerPhoneno = input("Enter customer phone number:=")
                    if len(CustomerPhoneno)==10 and CustomerPhoneno.isdigit():
                        break
                    else:
                        print("---Please Enter a Valid Number!---") 
                query = "INSERT INTO Customer (CustomerFirstName,CustomerLastName, CustomerPassword, CustomerEmail,  CustomerPhoneno) VALUES (%s, %s, %s,%s,%s)"
            else:
                print("First name and last name  not containing only alphabets.")
                exit()  
            self.cursor.execute(query, (CustomerFirstName, CustomerLastName,CustomerPassword,CustomerEmail, CustomerPhoneno))
            self.connection.commit()
            print("*****************************")
            print("Customer added successfully!")
            print("*****************************")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
    def delete_customer(self):
        try:
            CustomerId = input("Enter customer ID to delete: ")
            if not CustomerId.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")    
            query_check = "SELECT * FROM Customer WHERE CustomerId = %s"
            self.cursor.execute(query_check, (CustomerId,))
            if self.cursor.fetchone():
                query = "DELETE FROM Customer WHERE CustomerId = %s"
                self.cursor.execute(query, (CustomerId,))
                self.connection.commit()
                print("Customer deleted successfully!")
            else:
                print("Customer ID not found.")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
    def search_customer(self):
        try:
            CustomerId = input("Enter customer ID to search: ")
            if not CustomerId.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")
            query_check = "SELECT * FROM Customer WHERE CustomerId = %s"
            self.cursor.execute(query_check, (CustomerId,))
            customer=self.cursor.fetchone()
            if customer:
                print("Customer ID: ", customer[0])
                print("Customer First Name: ", customer[1])
                print("Customer Last Name: ", customer[2])
                print("Customer Password: ", customer[3])
                print("Customer Email: ", customer[4])
                print("Customer Phone Number: ", customer[5])
                print("Customer found!")
            else:
                print("Customer ID not found.")
                print("Enter Correct Customer ID.....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
    def view_customer(self):
        try:
            query = "SELECT * FROM Customer"
            self.cursor.execute(query)
            rows = self.cursor.fetchall()
            for row in rows:
                print(row)
        except Exception as e:
            print("An error occurred:", str(e))
    def update_customer(self):
        try:
            CustomerId = input("Enter customer ID to update: ")
            if not CustomerId.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")
            query_check = "SELECT * FROM Customer WHERE CustomerId = %s"
            self.cursor.execute(query_check, (CustomerId,))
            if self.cursor.fetchone():
                print("Customer found!")
                CustomerFirstName = input("Enter new first name: ")
                CustomerLastName = input("Enter new last name: ")
                if CustomerFirstName.isalpha() and CustomerLastName.isalpha():
                    CustomerPassword = CustomerFirstName[0] + CustomerFirstName[-1] + CustomerLastName[0] + CustomerLastName[-1]
                    print("Generated Manager Password:=  "+CustomerPassword)
                    while True:
                        CustomerEmail = input("Enter customer new email: ")
                        if "@"  in CustomerEmail and "." in CustomerEmail and CustomerEmail.endswith(".com"):
                            print("Your Entered Email is Valid")
                            break
                        else:
                            print("Your Entered Email is Invalid")
                    while True:
                        CustomerPhoneno=input("Enter Your Mobile Number")
                        if len(CustomerPhoneno)==10 and CustomerPhoneno.isdigit():
                            break
                        else:
                            print("---Please Enter a Valid Number!---")
                    query = "UPDATE Customer SET CustomerFirstName = %s, CustomerLastName = %s, CustomerPassword = %s, CustomerEmail = %s, CustomerPhoneno = %s WHERE CustomerId = %s"
                    self.cursor.execute(query, (CustomerFirstName, CustomerLastName, CustomerPassword, CustomerEmail, CustomerPhoneno, CustomerId))
                    self.connection.commit()
                    print("Customer updated successfully!")
                else:
                    print("First name and last name  not containing only alphabets.")
            else:
                print("Customer ID not found.")
                print("Enter Correct Customer ID.....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")

    def View_Event_List(self):
        query = "SELECT * FROM Event"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        for row in rows:
            print(row)
    
    def check_customer(self):
        try:
            Customer_Id = input("Enter your Customer ID You Want to Check:")
            if  not Customer_Id.isdigit():
                raise ValueError("Invalid input! Customer Id must be a Integer.")
            query_check="SELECT * FROM Customer WHERE CustomerId = %s"
            self.cursor.execute(query_check, (Customer_Id,))
            if self.cursor.fetchone():
                print("Customer ID exists in the database.")
                Customer_Password=input("Enter Customer Password:")
                query_check_password="SELECT * FROM Customer WHERE CustomerId = %s AND CustomerPassword = %s"
                self.cursor.execute(query_check_password, (Customer_Id, Customer_Password))
                if self.cursor.fetchone():
                    print("Customer Password is correct.")
                else:
                    print("Customer Password is incorrect.")
                    exit()         
            else:
                print("Customer ID does not exist in the database.")
                exit()
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
            exit()

    def Generate_Customer_Report(self):
        print("Customer Report")
        try:
            Customer_Id=input("Enter Customer ID:")
            if not Customer_Id.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")
            query_check = "SELECT * FROM Customer WHERE CustomerId = %s"
            self.cursor.execute(query_check, (Customer_Id,))
            Customer=self.cursor.fetchone()
            if Customer:
                print("Customer found!")
                Customer_details=(
                    f"Customer_ID :{Customer[0]}\n"
                    f"Customer_FirstName :{Customer[1]}\n"
                    f"Customer_LastName :{Customer[2]}\n"
                    f"Customer_Password :{Customer[3]}\n"
                    f"Customer_Email :{Customer[4]}\n"
                    f"Customer_PhoneNo :{Customer[5]}\n"
                )
                file_name=f"Customer_{Customer_Id}.txt"
                try:
                    with open(file_name, "w") as file:
                        file.write(Customer_details)
                    print(f"Customer data has been written to '{file_name}'")
                except IOError as file_error:
                    print("Error writing to file:", file_error)
            else:
                print("Customer not found!")
        except ValueError as ve:
            print(f"Error: {ve}")

    
class Event:
    def __init__(self,  cursor, connection):
        self.cursor = cursor
        self.connection = connection
    def add_event(self):
        try:
            EventName = input("Enter event name: ").strip()
            if EventName.isalpha():
                query = "INSERT INTO Event (EventName) VALUES (%s)"
                self.cursor.execute(query, (EventName,))
                self.connection.commit()
                print("Event added successfully!")
            else:
                 print("Invalid input ")
        except  ValueError as err:
            print(f"Error: {err}")
    def delete_event(self):
        try:
            EventId = input("Enter event ID to delete: ")
            if not EventId.isdigit():
                raise ValueError("Invalid input! Event ID must be a number.")    
            query_check = "SELECT * FROM Event WHERE EventId = %s"
            self.cursor.execute(query_check, (EventId,))
            if self.cursor.fetchone():
                query = "DELETE FROM Event WHERE EventId = %s"
                self.cursor.execute(query, (EventId,))
                self.connection.commit()
                print("Event deleted successfully!")
            else:
                print("Event ID not found.")
                print("Enter Correct Event ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
        
    def search_event(self):
        try:
            EventId = input("Enter event ID to search: ")
            if not EventId.isdigit():
                raise ValueError("Invalid input! Event ID must be a number.")
            query_check = "SELECT * FROM Event WHERE EventId = %s"
            self.cursor.execute(query_check, (EventId,))
            event=self.cursor.fetchone()
            if event:
                print(f"Event ID: {event[0]}")
                print(f"Event Name: {event[1]}")
                print("Event found!")
            else:
                print("Event ID not found.")
                print("Enter Correct Event ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
      
    def view_event(self):
        try:
            query = "SELECT * FROM Event"
            self.cursor.execute(query)
            rows = self.cursor.fetchall()
            for row in rows:
                print(row)
        except Exception as e:
            print("An error occurred:", str(e))

    def update_event(self):
        try:
            EventId = input("Enter event ID to update: ")
            if not EventId.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")
            query_check="SELECT * FROM Event WHERE EventId = %s"
            self.cursor.execute(query_check, (EventId,))
            if self.cursor.fetchone():
                print("Event Found")
                EventName = input("Enter new event name: ").strip()
                if all(word.isalpha() for word in EventName.split()):
                    print("First name and last name has only alphabets.")
                    query = "UPDATE Event SET EventName = %s WHERE EventId=%s"
                    self.cursor.execute(query, (EventName, EventId))
                    self.connection.commit()
                    print("Event updated successfully!")
                else:
                    print(" Event Name  Should Contain Only Alphabets")
            else:
                print("Event ID not found.")
                print("Enter Correct Event ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")

    def Generate_Event_Report(self):
        print("Event Report")
        try:
            Event_Id=input("Enter Event ID:")
            if not Event_Id.isdigit():
                raise ValueError("Invalid input! Event ID must be a number.")
            query_check = "SELECT * FROM Event WHERE EventId = %s"
            self.cursor.execute(query_check, (Event_Id,))
            Event=self.cursor.fetchone()
            if Event:
                print("Event found!")
                Event_details=(
                    f"Event_ID :{Event[0]}\n"
                    f"Event Name :{Event[1]}\n"
                )
                file_name=f"Event_{Event_Id}.txt"
                try:
                    with open(file_name, "w") as file:
                        file.write(Event_details)
                    print(f"Event data has been written to '{file_name}'")
                except IOError as file_error:
                    print("Error writing to file:", file_error)
            else:
                print("Event not found!")
        except ValueError as ve:
            print(f"Error: {ve}")


class PartyPlot(Event):
    def __init__(self, cursor, connection):
        super().__init__(cursor, connection)

    def add_party_plot(self):
        try:
            EventId = input("Enter Event ID: ")
            if  not EventId.isdigit():
                raise ValueError("Invalid input! Event ID must be a number.")    
            query_check="SELECT * FROM Event WHERE EventId = %s"
            self.cursor.execute(query_check, (EventId,))
            if self.cursor.fetchone():
                PartyPlotName = input("Enter Party Plot Name: ")
                PartyPlotLocation = input("Enter Party Plot Location: ")
                if PartyPlotName.isalpha() and PartyPlotLocation.isalpha():
                    Capacity = input("Enter Capacity: ")
                    Price = input("Enter Price: ")
                    if  not Capacity.isdigit() and Price.isdigit():
                        raise ValueError("Invalid input! Capacity and Price must be numbers.")
                    query = "INSERT INTO PartyPlot (EventId, PartyPlotName, PartyPlotLocation,Capacity, Price) VALUES (%s, %s, %s, %s, %s)"
                    self.cursor.execute(query, (EventId, PartyPlotName, PartyPlotLocation, Capacity,Price))
                    self.connection.commit()
                    print("Party Plot added successfully!")
                else:
                    print("PartyPlotName and PartyPlotLocation Should Contain Only Alphabets")
            else:
                print("Event ID does not exist!")
                exit()
        except ValueError as ve:
            print()
            print(f"Error: {ve}")


    def delete_party_plot(self):
        try:
            PartyPlot_Id = input("Enter partyplot ID to delete: ")
            if not PartyPlot_Id.isdigit():
                raise ValueError("Invalid input! Party Plot  must be a number.")    
            query_check = "SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
            self.cursor.execute(query_check, (PartyPlot_Id,))
            if self.cursor.fetchone():
                query = "DELETE FROM PartyPlot WHERE PartyPlot_Id = %s"
                self.cursor.execute(query, (PartyPlot_Id,))
                self.connection.commit()
                print("PartyPlot deleted successfully!")
            else:
                print("PartyPlot ID not found.")
                print("Enter Correct Party Plot ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
    def search_party_plot(self):
        try:
            PartyPlot_ID=input("Enter PartyPlot ID to search: ")
            if not PartyPlot_ID.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")
            query_check = "SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
            self.cursor.execute(query_check, (PartyPlot_ID,))
            if self.cursor.fetchone():
                query = "SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
                self.cursor.execute(query, (PartyPlot_ID,))
                result = self.cursor.fetchone()
                print("Party Plot Found")
                print("PartyPlot ID: ", result[0])
                print("Event ID: ", result[1])
                print("PartyPlot Name: ", result[2])
                print("PartyPlot Location: ", result[3])
                print("Capacity: ", result[4])
                print("Price: ", result[5])
            else:
                print("PartyPlot ID not found.")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
    def update_party_plot(self):
        try:
            PartyPlot_ID = input("Enter PartyPlot ID to update: ")
            if not PartyPlot_ID.isdigit():
                raise ValueError("Invalid input! PartyPlot Id must be a number.")
            query_check = "SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
            self.cursor.execute(query_check, (PartyPlot_ID,))
            if self.cursor.fetchone():
                print("Party Plot ID Found.. ")
                print()
                Event_ID = input("Enter Event ID: ")
                if  Event_ID.isdigit(): 
                    PartyPlot_Name = input("Enter PartyPlot Name: ")
                    PartyPlot_Location = input("Enter PartyPlot Location: ")
                    if PartyPlot_Name.isalpha() and PartyPlot_Location.isalpha():
                        Capacity =input("Enter Capacity: ")
                        Price =input("Enter Price: ")
                        if Capacity.isdigit() and Price.isdigit():
                            query = "UPDATE PartyPlot SET EventId = %s, PartyPlotName = %s,PartyPlotLocation = %s, Capacity = %s, Price = %s WHERE PartyPlot_Id = %s"
                            self.cursor.execute(query, (Event_ID, PartyPlot_Name, PartyPlot_Location, Capacity,Price, PartyPlot_ID))
                            self.connection.commit()
                            print("PartyPlot updated successfully!")
                        else:
                            print("Capacity and Price Should not be Alphabets.")
                    else:
                        print("Party-Plot Name and Party-Plot Location Should only Contain Alphabets ")
                else:
                    print("Event Id Must be entered in integer only...")
            else:
                print("PartyPlot ID not found.")
                print("Enter Correct Party Plot ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
    def view_Party_Plot_List(self):
        query = "SELECT * FROM PartyPlot"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        for row in rows:
            print(row)
    
    def Generate_PartyPlot_Report(self):
        print("PartyPlot Report")
        try:
            PartyPlot_Id=input("Enter PartypLot ID:")
            if not PartyPlot_Id.isdigit():
                raise ValueError("Invalid input! PartyPlot_Id must be a number.")
            query_check = "SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
            self.cursor.execute(query_check, (PartyPlot_Id,))
            PartyPlot=self.cursor.fetchone()
            if PartyPlot:
                print("Party Plot found!")
                PartyPlot_details=(
                    f"PartyPlot_ID: {PartyPlot[0]}\n"
                    f"Event_ID: {PartyPlot[1]}\n"
                    f"Party Plot Name: {PartyPlot[2]}\n"
                    f"Party Plot Location: {PartyPlot[3]}\n"
                    f"Capacity: {PartyPlot[4]}\n"
                    f"Price: {PartyPlot[5]}\n"
                )
                file_name=f"Party Plot_{PartyPlot_Id}.txt"
                try:
                    with open(file_name, "w") as file:
                        file.write(PartyPlot_details)
                    print(f"Party Plot data has been written to '{file_name}'")
                except ValueError as file_error:
                    print("Error writing to file:", file_error)
            else:
                print("Party Plot not found!")
        except ValueError as ve:
            print(f"Error: {ve}")
    
    def PartyPlot_Graph(self):
        query = "SELECT PartyPlotName, Capacity FROM PartyPlot"
        self.cursor.execute(query)
        data = self.cursor.fetchall()
        if data:
            PartyPlot_Names = [row[0] for row in data]
            Capacities = [row[1] for row in data]

            plt.figure(figsize=(10, 6))
            plt.bar(PartyPlot_Names, Capacities, color='red')
            plt.title("Party Plot Capacity Graph")
            plt.xlabel("Party Plot Name")
            plt.ylabel("Capacity")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        else:
            print("No data available to generate graph.")
        

class BanquetHall(Event):
    def __init__(self,cursor, connection):
        self.cursor=cursor
        self.connection=connection
        
    def add_banquet_hall(self):
        try:
            EventId = input("Enter Event ID: ")
            if  not EventId.isdigit():
                raise ValueError("Invalid input! Event ID must be a number.")
            query_check="SELECT * FROM Event WHERE EventId= %s"
            self.cursor.execute(query_check, (EventId,))
            if self.cursor.fetchone():
                BanquetHallName = input("Enter Banquet Name: ")
                BanquetHallLocation = input("Ente Banquet Location: ")
                if BanquetHallName.isalpha() and BanquetHallLocation.isalpha():
                    Capacity = input("Enter Capacity: ")
                    Price = input("Enter Price: ")
                    if Capacity.isdigit() and Price.isdigit():
                        query = "INSERT INTO BanquetHall (EventId, BanquetHallName,BanquetHallLocation,Capacity, Price) VALUES (%s, %s, %s, %s, %s)"
                        self.cursor.execute(query, (EventId,BanquetHallName, BanquetHallLocation, Capacity,Price))
                        self.connection.commit()
                        print("Banquet Hall added successfully!")
                    else:
                        print("Capacity and Price Should be Integer.")
                else:
                    print(" BanquetHallName and BanquetHallLocation Should Only have Alphabets..")
            else:
                print("Event ID does not exist!")
                exit()
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
              
    def delete_banquet_hall(self):
        try:
            BanquetHall_Id = input("Enter BanquetHall ID to delete: ")
            if not BanquetHall_Id.isdigit():
                raise ValueError("Invalid input! BanquetHall Id  must be a number.")    
            query_check = "SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
            self.cursor.execute(query_check, (BanquetHall_Id,))
            if self.cursor.fetchone():
                query = "DELETE FROM BanquetHall WHERE BanquetHall_Id = %s"
                self.cursor.execute(query, (BanquetHall_Id,))
                self.connection.commit()
                print("Banquet Hall deleted successfully!")
            else:
                print("Banquet Hall ID not found.")
                print("Enter Correct Banquet Hall ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")

    def search_banquet_hall(self):
        try:
            BanquetHall_ID=input("Enter Banquet Hall ID to search: ")
            if not BanquetHall_ID.isdigit():
                raise ValueError("Invalid input! Customer ID must be a number.")
            query_check = "SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
            self.cursor.execute(query_check, (BanquetHall_ID,))
            if self.cursor.fetchone():
                query = "SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
                self.cursor.execute(query, (BanquetHall_ID,))
                result = self.cursor.fetchone()
                print("Banquet Hall ID: ", result[0])
                print("Event ID: ", result[1])
                print("Banquet Hall Name: ", result[2])
                print("Banquet Hall Location: ", result[3])
                print("Capacity: ", result[4])
                print("Price: ", result[5])
            else:
                print("BanquetHall ID not found.")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")

    def update_banquet_hall(self):
        try:
            BanquetHall_ID = input("Enter Banquet Hall ID to update: ")
            if not BanquetHall_ID.isdigit():
                raise ValueError("Invalid input! PartyPlot Id must be a number.")
            query_check = "SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
            self.cursor.execute(query_check, (BanquetHall_ID,))
            if self.cursor.fetchone():
                print(" Banquet Hall  ID Found")
                Event_ID = input("Enter Event ID: ")
                if  Event_ID.isdigit():
                    BanquetHall_Name = input("Enter Banquet Hall Name: ")
                    BanquetHall_Location = input("Enter Banquet Hall Location: ")
                    if BanquetHall_Name.isalpha() and BanquetHall_Location.isalpha():
                        Capacity = input("Enter Capacity: ")
                        Price = input("Enter Price: ")
                        if Capacity.isdigit() and Price.isdigit():
                            query = "UPDATE BanquetHall SET EventId = %s, BanquetHallName = %s,BanquetHallLocation = %s, Capacity = %s, Price = %s WHERE BanquetHall_Id = %s"
                            self.cursor.execute(query, (Event_ID, BanquetHall_Name, BanquetHall_Location, Capacity,Price, BanquetHall_ID))
                            self.connection.commit()
                            print("Banquet Hall updated successfully!")
                        else:
                            print("Capacity and Price Should not be Alphabets.")
                    else:
                        print("Banquet Hall Name and Banquet Hall Location Should only Contain Alphabets ")
                else:
                    print("Event Id Must be entered in integer only...")
            else:
                print("BanquetHall ID not found.")
                print("Enter Correct Banquet Hall ID....")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")

    def view_banquet_hall_List(self):
        query = "SELECT * FROM BanquetHall"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        for row in rows:
            print(row)
    
    def Generate_BanquetHall_Report(self):
        print("Banquet Hall Report")
        try:
            BanquetHall_Id=input("Enter BanquetHall ID:")
            if not BanquetHall_Id.isdigit():
                raise ValueError("Invalid input! BanquetHall_Id must be a number.")
            query_check = "SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
            self.cursor.execute(query_check, (BanquetHall_Id,))
            BanquetHall=self.cursor.fetchone()
            if BanquetHall:
                print("Banquet Hall found!")
                BanquetHall_details=(
                    f"Banquet Hall_ID: {BanquetHall[0]}\n"
                    f"Event_ID: {BanquetHall[1]}\n"
                    f"Banquet Hall Name: {BanquetHall[2]}\n"
                    f"Banquet Hall Location: {BanquetHall[3]}\n"
                    f"Capacity: {BanquetHall[4]}\n"
                    f"Price: {BanquetHall[5]}\n"
                )
                file_name=f"Banquet Hall_{BanquetHall_Id}.txt"
                try:
                    with open(file_name, "w") as file:
                        file.write(BanquetHall_details)
                    print(f"Banquet Hall data has been written to '{file_name}'")
                except ValueError as file_error:
                    print("Error writing to file:", file_error)
            else:
                print("Banquet Hall not found!")
        except ValueError as ve:
            print(f"Error: {ve}")
    
    def BanquetHall_Graph(self):
        query = "SELECT BanquetHallName, Capacity FROM BanquetHall"
        self.cursor.execute(query)
        data = self.cursor.fetchall()
        if data:
            BanquetHall_Names = [row[0] for row in data]
            Capacities = [row[1] for row in data]

            plt.figure(figsize=(10, 6))
            plt.bar(BanquetHall_Names, Capacities, color='red')
            plt.title("Banquet Hall Capacity Graph")
            plt.xlabel("Banquet Hall Name")
            plt.ylabel("Capacity")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        else:
            print("No data available to generate graph.")
    

class Booking:
    def __init__(self, cursor, connection):
        self.cursor = cursor
        self.connection = connection
    def book_event(self):
        query = "SELECT * FROM Event"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        print("****Event List****")
        for row in rows:
            print(row)
            print("****************")
        try:
            EventId=input("Enter Event ID You Want to Book:= ")
            if  EventId.isdigit():
                query_check = "SELECT * FROM Event WHERE EventId = %s"
                self.cursor.execute(query_check, (EventId,))
                if self.cursor.fetchone():
                    CustomerId=input("Enter Customer ID:=")
                    if CustomerId.isdigit():
                        query_check = "SELECT * FROM Customer WHERE CustomerId = %s"
                        self.cursor.execute(query_check, (CustomerId,))
                        if self.cursor.fetchone():
                            query="SELECT * FROM Manager"
                            self.cursor.execute(query)
                            rows = self.cursor.fetchall()
                            print("****Manager List****")
                            for row in rows:
                                print(row)
                                print("****************")
                            Manager_ID=input("Enter Manager ID:= ")
                            if Manager_ID.isdigit():
                                query_check = "SELECT * FROM Manager WHERE Manager_Id = %s"
                                self.cursor.execute(query_check, (Manager_ID,))
                                if self.cursor.fetchone():
                                    while True:
                                        print("****************************")
                                        print("Press 1 Booking Party Plot")
                                        print("****************************")
                                        print("Press 2 Booking Banquet Hall")
                                        print("*****************************")
                                        print("Press 3 Back to Main Menu")
                                        print("***************************")
                                        choice=int(input("Enter Your Chocie.."))
                                        if choice==1:
                                            p=PartyPlot(self.cursor,self.connection)
                                            p.view_Party_Plot_List()
                                            PartyPlot_ID=input("Enter Party Plot ID You Want Book:=")
                                            if PartyPlot_ID.isdigit():
                                                query_check="SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
                                                self.cursor.execute(query_check, (PartyPlot_ID,))
                                                if self.cursor.fetchone():
                                                    query = "SELECT * FROM PartyPlot WHERE PartyPlot_Id = %s"
                                                    self.cursor.execute(query, (PartyPlot_ID,))
                                                    result = self.cursor.fetchone()
                                                    print("PartyPlot ID: ", result[0])
                                                    print("PartyPlot Name: ", result[2])
                                                    print("PartyPlot Location: ", result[3])
                                                    print("Capacity: ", result[4])
                                                    print("Price: ", result[5])
                                                    Person=input("enter total person in party plot:")
                                                    if Person.isdigit():
                                                        if int(Person)<=result[4]:
                                                            
                                                            while True:
                                                                Start_Booking_Date = input("Enter a start date (YYYY-MM-DD): ")
                                                                try:
                                                                    start_date = datetime.datetime.strptime(Start_Booking_Date, "%Y-%m-%d")
                                                                    print("Valid start date!")
                                                                    break
                                                                except ValueError:
                                                                    print("Invalid format! Use YYYY-MM-DD.")
                    
                                                            while True:
                                                                End_Booking_Date = input("Enter an end date (YYYY-MM-DD): ")
                                                                try:
                                                                    end_date = datetime.datetime.strptime(End_Booking_Date, "%Y-%m-%d")
                                                                    if end_date > start_date:
                                                                        print("Valid end date!")
                                                                        break
                                                                    else:
                                                                        print("End date must be later than the start date!")
                                                                except ValueError:
                                                                    print("Invalid format! Use YYYY-MM-DD.")
                                                            # Calculate number of days between start and end date
                                                            query_conflict = """SELECT * FROM Booking WHERE PartyPlot_ID = %s AND ((Start_Booking_Date BETWEEN %s AND %s) OR (End_Booking_Date BETWEEN %s AND %s))"""
                                                            self.cursor.execute(query_conflict, (PartyPlot_ID, Start_Booking_Date, End_Booking_Date, Start_Booking_Date, End_Booking_Date))
                                                            conflict = self.cursor.fetchone()
                                                            if conflict:
                                                                print("This Party Plot is already booked for the given dates. Try another date or Party Plot.")
                                                                return
                                                            Total_Days = (end_date - start_date).days
                                                            print(f"Total number of days booked: {Total_Days}")
                                                            print()
                                                            Amount=int(Total_Days)*int(result[5])
                                                            print()
                                                            print(f"Total Amount: {Amount}")
                                                            query = "INSERT INTO Booking (CustomerId,EventId,Manager_ID,PartyPlot_Id,Person,Start_Booking_Date,End_Booking_Date,Total_Days,Amount) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                                                            self.cursor.execute(query, (CustomerId,EventId,Manager_ID,PartyPlot_ID,Person,Start_Booking_Date,End_Booking_Date,Total_Days,Amount))
                                                            self.connection.commit()
                                                            cursor.execute("SELECT ManagerFirstname FROM Manager WHERE Manager_ID = %s", (Manager_ID,))
                                                            ManagerName = cursor.fetchone()[0]
                                                            cursor.execute("SELECT CustomerFirstname FROM Customer WHERE CustomerId = %s", (CustomerId,))
                                                            CustomerName = cursor.fetchone()[0]
                                                            print("Booking Successful")
                                                            print("*******************************")
                                                            print("Bill Details")
                                                            print("*******************************")
                                                            print("Customer ID: ", CustomerId)
                                                            print("Event ID: ", EventId)
                                                            print("Manager ID: ", Manager_ID)
                                                            print(" Manager Name: ", ManagerName)
                                                            print(" Customer Name: ", CustomerName)
                                                            print("PartyPlot ID: ", result[0])
                                                            print("PartyPlot Name: ", result[2])
                                                            print("PartyPlot Location: ", result[3])
                                                            print("Start Date: ", Start_Booking_Date)
                                                            print("End Date: ", End_Booking_Date)
                                                            print("Capacity: ", result[4])
                                                            print("Price: ", result[5])
                                                            print("Total Amount: ", Amount)
                                                            print("Total Days: ", Total_Days)
                                                        else:
                                                            print("Number of Person Exceeds in the Party Plot")   
                                                    else:
                                                        print("Enter Person in Int Only..")
                                                else:
                                                    print("Party Plot ID Not Found")
                                            else:
                                                print("Enter Party Plot in Int Only...")
                                        elif choice==2:
                                            b=BanquetHall(self.cursor,self.connection)
                                            b.view_banquet_hall_List()
                                            BanquetHall_ID=input("Enter Banquet Hall ID You Want Book:=")
                                            if BanquetHall_ID.isdigit():
                                                query_check="SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
                                                self.cursor.execute(query_check, (BanquetHall_ID,))
                                                if self.cursor.fetchone():
                                                    query = "SELECT * FROM BanquetHall WHERE BanquetHall_Id = %s"
                                                    self.cursor.execute(query, (BanquetHall_ID,))
                                                    result = self.cursor.fetchone()
                                                    print(" BanquetHall ID: ", result[0])
                                                    print("BanquetHall Name: ", result[2])
                                                    print("BanquetHall Location: ", result[3])
                                                    print("Capacity: ", result[4])
                                                    print("Price: ", result[5])
                                                    Person=input("enter total person in Banquet Hall:")
                                                    if Person.isdigit():
                                                        if int(Person)<=result[4]:
                                                            
                                                            while True:
                                                                Start_Booking_Date = input("Enter a start date (YYYY-MM-DD): ")
                                                                try:
                                                                    start_date = datetime.datetime.strptime(Start_Booking_Date, "%Y-%m-%d")
                                                                    print("Valid start date!")
                                                                    break
                                                                except ValueError:
                                                                    print("Invalid format! Use YYYY-MM-DD.")
                    
                                                            while True:
                                                                End_Booking_Date = input("Enter an end date (YYYY-MM-DD): ")
                                                                try:
                                                                    end_date = datetime.datetime.strptime(End_Booking_Date, "%Y-%m-%d")
                                                                    if end_date > start_date:
                                                                        print("Valid end date!")
                                                                        break
                                                                    else:
                                                                        print("End date must be later than the start date!")
                                                                except ValueError:
                                                                    print("Invalid format! Use YYYY-MM-DD.")
                    
                                                            # Calculate number of days between start and end date
                                                            query_conflict = """SELECT * FROM Booking WHERE BanquetHall_ID = %s AND ((Start_Booking_Date BETWEEN %s AND %s) OR (End_Booking_Date BETWEEN %s AND %s))"""
                                                            self.cursor.execute(query_conflict, (BanquetHall_ID, Start_Booking_Date, End_Booking_Date, Start_Booking_Date, End_Booking_Date))
                                                            conflict = self.cursor.fetchone()
                                                            Total_Days = (end_date - start_date).days
                                                            print()
                                                            print(f"Total number of days booked: {Total_Days}")
                                                            Amount=int(Total_Days)*int(result[5])
                                                            print()
                                                            if conflict:
                                                                print("This Banquet Hall is already booked for the given dates. Try another date or Banquet Hall.")
                                                                return
                                                                                                                      
                                                            query = "INSERT INTO Booking (CustomerId,EventId,Manager_ID,BanquetHall_Id,Person,Start_Booking_Date,End_Booking_Date,Total_Days,Amount) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                                                            self.cursor.execute(query, (CustomerId,EventId,Manager_ID,BanquetHall_ID,Person,Start_Booking_Date,End_Booking_Date,Total_Days,Amount))
                                                            self.connection.commit()
                                                            cursor.execute("SELECT ManagerFirstname FROM Manager WHERE Manager_ID = %s", (Manager_ID,))
                                                            ManagerName = cursor.fetchone()[0]
                                                            cursor.execute("SELECT CustomerFirstname FROM Customer WHERE CustomerId = %s", (CustomerId,))
                                                            CustomerName = cursor.fetchone()[0]
                                                            print(f"Total Amount: {Amount}")
                                                            print("Booking Successful")
                                                            print("*******************************")
                                                            print("Bill Details")
                                                            print("*******************************")
                                                            print("Customer ID: ", CustomerId)
                                                            print("Event ID: ", EventId)
                                                            print("Manager ID: ", Manager_ID)
                                                            print("Manager Name:", ManagerName)
                                                            print("Customer Name:", CustomerName)
                                                            print("BanquetHall ID: ", result[0])
                                                            print("BanquetHall Name: ", result[2])
                                                            print("BanquetHall Location: ", result[3])
                                                            print("Start Date: ", Start_Booking_Date)
                                                            print("End Date: ", End_Booking_Date)
                                                            print("Capacity: ", result[4])
                                                            print("Price: ", result[5])
                                                            print("Total Amount: ", Amount)
                                                            print("Total Days: ", Total_Days)
                                                            break
                                                    else:
                                                        print("Enter Person in Int Only..")
                                                else:
                                                    print("Banquet Hall ID Not Found")
                                            else:
                                                print("Enter Banquet Hall in Int Only...") 
                                        elif choice==3:
                                            break
                                        else:
                                            print("Invalid Choice")                            
                                else:
                                    print("Manager ID not Found")
                            else:
                                print("Enter Manager Id in Int Only...")

                        else:
                            print("Customer ID not Found")
                    else:
                        print("Enter Customer Id in Int Only...")   
                else:
                    print(" Event ID Not Found")
            else:
                print("Enter Event Id in Int Only...")
        except ValueError as ve:
            print()
            print(f"Error: {ve}")
                   
if __name__ == "__main__": 

    connect = Connect()
    connect.Main()
