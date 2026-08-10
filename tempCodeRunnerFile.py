import funfile
def show_employ():
    emplist=funfile.show_employ()
    for key, value in emplist.items():
        print(key,value)
def add_employ():
        employname=str(input("Please enter employee name:"))
        funfile.add_employ(employname)
def find_employ():
    id=int(input('Please enter the employee Id:'))
    emplist=funfile.show_employ()
    if id in emplist:
        print('Employ found with the name:', emplist.get(id))
    else:
        print("Unable to find employ!")
def remove_employ():
        emplist=funfile.show_employ()
        id=int(input("Please enter employee id:"))
        if id in emplist:
            funfile.delete_employ(id)
            print(f"\nEmployee name:{emplist.get(id)}\nEmployee id:{id}\nDeleted sucessfully!")
        else:
             print("you have enterd wrong id ! please check")