import random
import string
import os
print(os.path.abspath("password.txt"))

password = {}

#load Existing password File
try:
    with open("password.txt","r") as file:
        for line in file:
            wedsite ,pwd = line.strip().split(":")
            password[wedsite] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("------PERSONAL PASSWORD MANAGER------ ")
    print("1. Save Password ")
    print("2. View Password ")
    print("3. Generate Password")
    print("4. Update Password")
    print("5.Exit")

    choice = input("Enter the Requirment : ")

    if choice == "1":
        site = input("Enter Wedsite : ")
        pwd = input("Enter password : ")

        password[site] = pwd

        with open("password.txt" , "a") as file:
            file.write(f"{site} : {pwd}\n")

        print("Saved")

    elif choice == "2":
        if not password:
            print("No Data")
        else :
            for site, pwd in password.items():
                print(site, ":" ,pwd)

    elif choice == "3":
        print("Generated password", generate_password())

    elif choice == "4":
        site = input("Enter the wedsite : ")

        if site in password:
            new_pwd = input("Enter new Password : ")
            password[site] = new_pwd

            with open("password.txt", "w") as file:
                for site, pwd in password.items():
                    file.write(f"{site} : {pwd}\n")
            print("Password Successfully Updated!")

        else:
            print("Wedsite not Found")

    elif choice == "5":
        print("ok.bye!!")
        break
    else :
        print("Invalid input")