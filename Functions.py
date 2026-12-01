FILE_TO_OPEN = 'To_Do_List.txt'
import time
print (time.strftime('%m-%d-%y'))
def read_todos(filepath = FILE_TO_OPEN): #To_Do_List.txt is the default parameter for filepath
    with open(filepath, 'r') as file:
        todos = file.readlines()
    return todos


def write_todos(todos, filepath = FILE_TO_OPEN):
    with open(filepath, 'w') as file:
        file.writelines(todos)



if __name__ == '__main__': # if __name__=__main__ means that this portion of the code is only executed
                            # when this code is executed. It is not executed if the code is call by another code
                            # think of it as local code only
    print('Hello from Functions')
    print(read_todos())