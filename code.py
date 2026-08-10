import funfile
import os
import tempCodeRunnerFile
funfile.logo()
while True:
    UserInput=input('''
Enter your choice:''')
    if UserInput=='1':
        tempCodeRunnerFile.find_employ()
    elif UserInput=='2':
        tempCodeRunnerFile.add_employ()
    elif UserInput=='3':
        tempCodeRunnerFile.remove_employ()
    elif UserInput=='4':
        tempCodeRunnerFile.show_employ()
    elif UserInput=='5':
        os.system('clear')
        funfile.logo()
    elif UserInput=='6':
        break
    else:
        print("your enterd keywoed is not in menue please input again!")
        