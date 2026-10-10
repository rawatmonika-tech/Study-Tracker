with open("Study_data.txt", "a+") as file:
    file.seek(0)
    content = file.read()
    if (content == ""):
        file.write("Subject | Topic | Status\n")
    else:
        print("The file already has data")       
print("=======STUDY TRACKER=======\n")
Subject = input(" Subject: ")
Topic = input(" Topic: ")
Status = input(" Status: ")
record = f"{Subject} | {Topic} | {Status}"
with open("Study_data.txt", "a") as file:
    file.write(record + "\n")

       
