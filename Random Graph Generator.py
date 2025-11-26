import numpy as np
import matplotlib.pyplot as plt
import time as t


    
def randomise(pList, pHeight):
    
    for item in range(0, len(pList)):
        pList[item] = np.random.randint(1,pHeight)

def displayStem(pList, pHeight):
    #clear plot for next generation
    plt.clf()
    plt.grid(axis='y', linestyle='dotted', alpha=0.7)

    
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

    #procedurally generate graph
    for i in range(0, len(pList)):

        plt.stem(i+1, pList[i], linefmt='b-', markerfmt='bo', basefmt='k-')
        plt.pause(0.03)
    plt.draw()

def displayPrevStem(pList, pHeight):
    #overlap
    plt.grid(axis='y', linestyle='dotted', alpha=0.7)

    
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

    #procedurally generate graph
    for i in range(0, len(pList)):

        plt.stem(i+1, pList[i], linefmt='r-', markerfmt='ro', basefmt='k-')
        plt.pause(0.03)
    plt.draw()


def clear():
    plt.close('all')
    t.sleep(0.5)
    plt.figure()

length = 0
height = 0
graph_type = 0
action_choice = 0
cont = True
array = []
pArray = []

np_array = np.array(array)

print("PRE MESSAGE: \n"
      "Don't put the numbers over 500 it will take too long. \n"
      "you can if you want but it is very laggy\n")
height = int(input("what should the max height be?: "))
length = int(input("how many numbers should the list have?: "))
for i in range(0,length):
    np_array = np.append(np_array, np.random.randint(1, height))
print("generating graph...\n")
t.sleep(1)
displayStem(np_array, height)


while cont == True:

    print("0)Quit \n1)randomise \n2)view previous graph(MUST RANDOMISE GRAPH FIRST) \n3)remake graph scale")
    action_choice = int(input("pick a choice: "))
    
    if action_choice == 0:
        
        cont = False
    elif action_choice == 1:
        pArray = list(np_array)
        print("randomising...\n")
        t.sleep(1)
        randomise(np_array, height)
        displayStem(np_array, height)
        
    elif action_choice == 2:
        if len(pArray) == 0:
            print("error, you can't do that just yet. randomise first\n")
            continue
        print("overlapping previous with current...\n")
        t.sleep(1)
        displayPrevStem(pArray, height)
        
    elif action_choice == 3:
        print("removing old graph...\n")
        t.sleep(1)
        clear()
        array = []
        np_array = np.array(array)

        height = int(input("what should the max height be?: "))
        length = int(input("how many numbers should the list have?: "))
        for i in range(0,length):
            np_array = np.append(np_array, np.random.randint(1, height))
        print("generating graph...\n")
        t.sleep(1)
        displayStem(np_array, height)
        
        


print("goodbye")
exit()
