with open("Study_data.txt", "a+") as file:
    file.seek(0)
    content = file.read()
    if (content == ""):
        file.write("Subject | Topic | Status\n")
    else:
        print("The file already has data")       
print("=======STUDY TRACKER=======\n")
while True:
    print("1.Add a Study Record\n")
    print("2. View Study Records\n")
    print("3.Exit\n")
    choice = input("Choose an option:\n")
    if choice == "1":
         Subject = input(" Subject: ")
         Topic = input(" Topic: ")
         Status = input(" Status: ")
         Record = f"{Subject} | {Topic} | {Status}"
         with open("Study_data.txt", "a") as file:
             file.write(Record +"\n")
         print("Study Record saved successfully!")  
    elif choice == "2":
        with open("Study_data.txt", "r") as file:
            content = file.read()
            print("\n" + content)
    elif choice == "3":
        print("Exit the Study Tracker")
        break
    else:
        print("Invalid Option, Please choose 1, 2 or 3.")                
# Subject = input(" Subject: ")
# Topic = input(" Topic: ")
# Status = input(" Status: ")
# record = f"{Subject} | {Topic} | {Status}"
# with open("Study_data.txt", "a") as file:
#     file.write(record + "\n")
# with open("Study_data.txt", "r") as file:
#     content = file.read()
#     print(content)
        

       
