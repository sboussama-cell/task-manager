from datetime import date
class Task:
  def __init__(self, title, done=False, created=None):
    self.title = title
    self.done = done
    self.created = created or str(date.today())
tasks = []
try:
  with open("tasks.txt","r") as f:
    for line in f:
      parts = line.strip().split("|")
      tasks.append(Task(parts[0], parts[1]=="1", parts[2] if len(parts)>2 else None))
except FileNotFoundError:
  pass
def showـtasks():
 if len(tasks) ==0:
    print("no tasks yet")
 else:
   for i in range(len(tasks)):
     print(i+1,"[x]"if tasks[i].done else "[ ]",tasks[i].title, "-",tasks[i].created)
while True:
 print("1.add task")
 print("2.show tasks")
 print("3.delete task")
 print("4.Quit") 
 print("5.complete task")
 choice = input("choice:")
 if choice == "1":
    task = input("task:")
    tasks.append(Task(task))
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
       f.write(i.title + "|" + ("1" if i.done else "0") + "|" + i.created + "\n")
   break
 elif choice == "5":
   showـtasks()
   try:
     num = int(input("Number to complete:"))
     tasks[num - 1].done = True
   except (ValueError, IndexError):
    print("Invalid number")
 else:
   print("invalid chioce")
