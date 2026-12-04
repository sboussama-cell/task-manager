tasks = []
try:
  with open("tasks.txt","r") as f:
    for line in f:
      tasks.append(line.strip())
except FileNotFoundError:
  pass
def showـtasks():
 if len(tasks) ==0:
    print("no tasks yet")
 else:
   for i in range(len(tasks)):
     print(i+1,"-",tasks[i])
while True:
 print("1.add task")
 print("2.show tasks")
 print("3.delete task")
 print("4.Quit") 
 choice = input("choice:")
 if choice == "1":
    task = input("task:")
    tasks.append(task)
 elif choice =="2":
   showـtasks()
 elif choice == "3":
   showـtasks()
   try:
    num = int(input("Number to delete:"))
    tasks.pop(num - 1)
   except (ValueError, IndexError):  
    print("Invalid number")
 elif choice == "4":
   with open("tasks.txt","w") as f:
     for i in tasks:
       f.write(i + "\n")
   break
 else:
   print("invalid chioce")
