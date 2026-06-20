#Take the user name
username = input("Enter the username:")

#First condition
if username == "admin":
    password = input("Enter the password:")

    #Nested condition
    if password == "1234":
        print("login successful")
        else:
        print("wrong password")
else:
    print("Invalid username ")  


          


