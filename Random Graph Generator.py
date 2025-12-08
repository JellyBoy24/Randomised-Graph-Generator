import numpy as np
import matplotlib.pyplot as plt
import time as t

def randomise(pList, pHeight):
    
    for item in range(0, len(pList)):
        pList[item] = np.random.randint(1,pHeight)

def display(pList, pHeight):
    #clear plot for next generation
    plt.cla()
    plt.grid(axis='y', linestyle='dotted', alpha=0.7)

    #procedurally generate graph
    for i in range(0, len(pList)):
        plt.stem(i+1, pList[i], linefmt='b-', markerfmt='bo', basefmt='k-')
        
        plt.xlim(0.5, len(pList) + 0.5)
        plt.ylim(0, pHeight)
        
        if len(pList) <= 25:
            x_step = 1
        elif len(pList) <= 50:
            x_step = 10
        elif len(pList) <= 500:
            x_step = 50
        else:
            x_step = 500

        if pHeight <= 25:
            y_step = 1
        elif pHeight <= 50:
            y_step = 10
        elif pHeight <= 500:
            y_step = 50
        else:
            y_step = 500

        
        x_start = 1 if x_step == 1 else x_step
        plt.xticks(np.arange(x_start, len(pList)+1, x_step))

        y_start = 1 if y_step == 1 else y_step
        plt.yticks(np.arange(y_step, pHeight + 1, y_step))
        
        plt.draw()
        plt.pause(0.05)

def displayPrev(pList, pHeight):
    #overlaps graph
    plt.grid(axis='y', linestyle='dotted', alpha=0.7)

    #procedurally generate graph
    for i in range(0, len(pList)):
        plt.stem(i+1, pList[i], linefmt='r-', markerfmt='ro', basefmt='k-')
        
        plt.xlim(0.5, len(pList) + 0.5)
        plt.ylim(0, pHeight)
        
        if len(pList) <= 25:
            x_step = 1
        elif len(pList) <= 50:
            x_step = 10
        elif len(pList) <= 500:
            x_step = 50
        else:
            x_step = 500

        if pHeight <= 25:
            y_step = 1
        elif pHeight <= 50:
            y_step = 10
        elif pHeight <= 500:
            y_step = 50
        else:
            y_step = 500

        
        x_start = 1 if x_step == 1 else x_step
        plt.xticks(np.arange(x_start, len(pList)+1, x_step))

        y_start = 1 if y_step == 1 else y_step
        plt.yticks(np.arange(y_step, pHeight + 1, y_step))
        
        plt.draw()
        plt.pause(0.05)

def clear():
    plt.cla()
    plt.clf()
    plt.draw()

length = 0
height = 0
choice = 0
cont = True
array = []
pArray = []

np_array = np.array(array)

print("PRE MESSAGE: \n"
      "Don't put the numbers over 1,000 it will take too long. \n"
      "you can if you want but it is very laggy\n")
height = int(input("what should the max height be?: "))
length = int(input("how many numbers should the list have?: "))
for i in range(0,length):
    np_array = np.append(np_array, np.random.randint(1, height))
print("generating graph...\n")
t.sleep(1)
display(np_array, height)


while cont == True:

    print("0) Quit \n1)randomise \n2)view previous graph \n3)clear graph")
    choice = int(input("pick a choice: ").lower())
    
    if choice == 0:
        cont = False
    elif choice == 1:
        pArray = list(np_array)
        print("randomising...\n")
        t.sleep(1)
        randomise(np_array, height)
        display(np_array, height)
        
    elif choice == 2:
        print("overlapping previous with current...\n")
        t.sleep(1)
        displayPrev(pArray, height)
        
    elif choice == 3:
        print("clearing...\n")
        t.sleep(1)
        clear()
        
        
print("goodbye")
exit()
