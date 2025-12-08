import numpy as np
import matplotlib.pyplot as plt
import time as t

#randomises numpy array for the next graph   
def randomise(pList, pHeight):
    for item in range(0, len(pList)):
        pList[item] = np.random.randint(1,pHeight)



#clears the graph for refactoring the dimensions and graph type
def clear():
    plt.close('all')
    t.sleep(0.5)
    plt.figure()



#displays numpy array in the marker format
def display_marker_plot(pList, pHeight):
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
        plt.plot(i+1, pList[i], marker='x', c='blue')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)



#displays previous numpy array in the marker format
def display_prev_marker_plot(pList, pHeight):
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
        plt.plot(i+1, pList[i], marker='x', c='red')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)



#displays numpy array as a line graph
def display_line_plot(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.plot(xArr, yArr, linewidth = 2.0, c='blue')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)


#displays previous numpy array as a line graph
def display_prev_line_plot(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.plot(xArr, yArr, linewidth = 2.0, c='red')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)

#displays numpy array as a line + marker graph
def display_linemarker_plot(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.plot(xArr, yArr, marker='o', linewidth = 2.0, c='blue')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)

def display_prev_linemarker_plot(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.plot(xArr, yArr, marker='o', linewidth = 2.0, c='red')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False) 


def display_scatter(pList, pHeight):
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

    xArr = []
    yArr = []

    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
    plt.scatter(xArr, yArr, c='blue')
    plt.show(block=False)
    plt.pause(0.03)

def display_prev_scatter(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.scatter(xArr, yArr, c='red')
    plt.show()
    plt.show(block = False)


def display_bar(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.bar(xArr, yArr, edgecolor='black', color='blue')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)

def display_prev_bar(pList, pHeight):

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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.bar(xArr, yArr, edgecolor='black', color='red')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)
    
def display_stem(pList, pHeight):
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

def display_prev_stem(pList, pHeight):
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

def display_stackplot(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.stackplot(xArr, yArr, color='blue', edgecolor='black')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)


def display_prev_stackplot(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.stackplot(xArr, yArr, color='red', edgecolor='black')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)

def display_stairs(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.stairs(yArr, edgecolor='blue')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)


def display_prev_stairs(pList, pHeight):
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

    xArr = []
    yArr = []

    #procedurally generate graph
    for i in range(0, len(pList)):
        xArr.append(i+1)
        yArr.append(pList[i])
        plt.stairs(yArr, edgecolor='red')
        plt.pause(0.03)
    plt.draw()
    plt.show(block = False)

    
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

print("creating...\n")
t.sleep(1)
plt.show()

print("1)markers \n2)line \n3)line + marker \n4)scatter"
      "\n5)bar \n6)stem \n7)stackplot \n8)stairs")

graph_type = int(input("please choose an graph type: "))
height = int(input("what should the max height be?: "))
length = int(input("how many numbers should the list have?: "))

for i in range(0,length):
    np_array = np.append(np_array, np.random.randint(1, height))
    
print("generating graph...\n")
t.sleep(1)

match graph_type:
    case 1:
        display_marker_plot(np_array, height)
    case 2:
        display_line_plot(np_array, height)
    case 3:
        display_linemarker_plot(np_array, height)
    case 4:
        display_scatter(np_array, height)
    case 5:
        display_bar(np_array, height)
    case 6:
        display_stem(np_array, height)
    case 7:
        display_stackplot(np_array, height)
    case 8:
        display_stairs(np_array, height)


while cont == True:

    print("0)Quit \n1)randomise \n2)view previous graph(MUST RANDOMISE GRAPH FIRST) \n3)refactor graph type \n4)refactor graph values + array")
    action_choice = int(input("pick a choice: "))
    
    match action_choice:
        case 0:
            cont = False
        case 1:
            pArray = list(np_array)
            print("randomising...\n")
            t.sleep(1)
            randomise(np_array, height)
            match graph_type:
                case 1:
                    display_marker_plot(np_array, height)
                case 2:
                    display_line_plot(np_array, height)
                case 3:
                    display_linemarker_plot(np_array, height)
                case 4:
                    display_scatter(np_array, height)
                case 5:
                    display_bar(np_array, height)
                case 6:
                    display_stem(np_array, height)
                case 7:
                    display_stackplot(np_array, height)
                case 8:
                    display_stairs(np_array, height)
        case 2:
            if len(pArray) == 0:
                print("error, you can't do that just yet. randomise first\n")
                continue
            print("overlapping previous with current...\n")
            t.sleep(1)
            match graph_type:
                case 1:
                    display_prev_marker_plot(pArray, height)
                case 2:
                    display_prev_line_plot(pArray, height)
                case 3:
                    display_prev_linemarker_plot(pArray, height)
                case 4:
                    display_prev_scatter(pArray, height)
                case 5:
                    display_prev_bar(pArray, height)
                case 6:
                    display_prev_stem(pArray, height)
                case 7:
                    display_prev_stackplot(pArray, height)
                case 8:
                    display_prev_stairs(pArray, height)
        
        case 3:
            print("removing old graph...\n")
            t.sleep(1)
            clear()

            print("1)markers \n2)line \n3)line + marker \n4)scatter"
                  "\n5)bar \n6)stem \n7)stackplot \n8)stairs")

            graph_type = int(input("please choose an graph type: "))
        
            print("generating graph...\n")
            t.sleep(1)

            match graph_type:
                case 1:
                    display_marker_plot(np_array, height)
                case 2:
                    display_line_plot(np_array, height)
                case 3:
                    display_linemarker_plot(np_array, height)
                case 4:
                    display_scatter(np_array, height)
                case 5:
                    display_bar(np_array, height)
                case 6:
                    display_stem(np_array, height)
                case 7:
                    display_stackplot(np_array, height)
                case 8:
                    display_stairs(np_array, height)
        


print("goodbye")
exit()
