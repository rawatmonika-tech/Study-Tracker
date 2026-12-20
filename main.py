with open("Study_data.txt", "a+") as file:
    file.seek(0)
    content = file.read()
    if (content == ""):
        file.write("Subject | Topic | Status\n")
    else:
        print("The file already has data")       
print("=======STUDY TRACKER=======\n")
while True:
    print("1. Add a Study Record\n")
    print("2. View Study Records\n")
    print("3. Search Study Records\n")
    # print("4. Update a Study Record\n")
    print("4. Exit\n")
    choice = input("Choose an option:\n")
    if choice == "1":
         while True:
             Subject = input("Subject: ").strip()
             if Subject == "":
                 print("Subject cannot be empty , please try again.")
             else:
                 break
         while True:
             Topic = input("Topic: ").strip()
             if Topic == "":
                 print("Topic cannot be empty, please try again.")
             else:
                 break
         while True:
             Status = input("Status: ").strip()
             if Status == "":
                 print("Status cannot be empty, please try again.")
             else:
                 break                      
        #  Subject = input(" Subject: ")
        #  Topic = input(" Topic: ")
        #  Status = input(" Status: ")
         Record = f"{Subject} | {Topic} | {Status}"
         with open("Study_data.txt", "a") as file:
             file.write(Record +"\n")
         print("Study Record saved successfully!")  
    elif choice == "2":
        with open("Study_data.txt", "r") as file:
            content = file.read()
            print("\n" + content)
    elif choice == "3":
        search_term = input("Enter Subject, Topic and Status to search: ").strip() 
        if search_term == "":
            print("\nSearch Term cannot be empty.")
        else:
            found_match = False
            with open("Study_data.txt", "r") as file:
                for line in file:
                    if line.startswith("Subject | Topic | Status"):
                        continue
                    
                    if search_term.lower() in line.lower():
                        print(line, end="")
                        found_match = True
                    # print(line, end="")
                    # found_match = True
            if not found_match:
                print("\nNo matching record is found.") 
    # elif choice == "4":
    #     search_term = input("Enter  Subject, Topic and Status to find the record: ").strip()
    #     if search_term == "":
    #         print("\nSearch Term cannot be empty." )
    #     else:
    #         with open("Study_data.txt","r") as file:
    #             record = file.readlines()
    #         matches = []    

    
     
                     
    elif choice == "4":
        print("Exiting Tracker.")
        break                        
    # elif choice == "3":
    #     print("Exit the Study Tracker")
    #     break
    else:
        print("Invalid Option, Please choose 1, 2, 3, 4 or 5.")                
# Subject = input(" Subject: ")
# Topic = input(" Topic: ")
# Status = input(" Status: ")
# record = f"{Subject} | {Topic} | {Status}"
# with open("Study_data.txt", "a") as file:
#     file.write(record + "\n")
# with open("Study_data.txt", "r") as file:
#     content = file.read()
#     print(content)
        

       
