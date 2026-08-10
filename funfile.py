import random
def show_employ():
    with open("employdetails.txt","r+")as f:
        data=eval(f.read())
        return data
def add_employ(employ_name):
    with open("employdetails.txt","r+")as f:
        data=eval(f.read())
        newid=random.randint(10000,99999)
        data[newid]=employ_name
        print('New employ id created:',newid)
    with open("employdetails.txt",'w+')as f:
        f.write(str(data))
def delete_employ(id):
    with open("employdetails.txt","r+")as f:
        data=eval(f.read())
        del data[id]
    with open("employdetails.txt",'w+')as f:
        f.write(str(data))#here we are adding new data in our txt file
        f.truncate()#truncate is use to delete old data in our file 
def logo():
    print('''   
      __...--~~~~~-._   _.-~~~~~--...__
    //               `V'               \\ 
   //                 |                 \\ 
  //__...--~~~~~~-._  |  _.-~~~~~~--...__\\ 
 //__.....----~~~~._\ | /_.~~~~----.....__\\
====================\\|//====================
        
------------Options-----------
                
Press 1 to check employee:
Press 2 to add employee:
Press 3 to delete employee:
Press 4 to display all employee:
Press 5 to clear the screen:
Press 6 to exit:''''')