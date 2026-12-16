from tkinter import *
from tkinter import ttk
import random
import time

# Sorting Race
# compares 2 sorting algorithms

lst = []
leftSteps = []
rightSteps = []
leftIndex = 0
rightIndex = 0
running = False
winner = ""

mergeComparisons = 0
mergeSwaps = 0
quickComparisons = 0
quickSwaps = 0


def bubbleSort(lst):
    steps = []
    comparisons = 0
    swaps = 0
    lst2 = []
    for i in range(len(lst)):
        lst2.append(lst[i])
    for i in range(len(lst2)):
        for j in range(len(lst2) - 1):
            comparisons = comparisons + 1
            steps.append([list(lst2), j, j + 1, "orange", comparisons, swaps])
            if lst2[j] > lst2[j + 1]:
                temp = lst2[j]
                lst2[j] = lst2[j + 1]
                lst2[j + 1] = temp
                swaps = swaps + 1
                steps.append([list(lst2), j, j + 1, "red", comparisons, swaps])
    return steps


def selectionSort(lst):
    steps = []
    comparisons = 0
    swaps = 0
    lst2 = []
    for i in range(len(lst)):
        lst2.append(lst[i])
    for i in range(len(lst2)):
        smallest = i
        for j in range(i, len(lst2)):
            comparisons = comparisons + 1
            steps.append([list(lst2), smallest, j, "orange", comparisons, swaps])
            if lst2[j] < lst2[smallest]:
                smallest = j
        temp = lst2[i]
        lst2[i] = lst2[smallest]
        lst2[smallest] = temp
        swaps = swaps + 1
        steps.append([list(lst2), i, smallest, "red", comparisons, swaps])
    return steps


def insertionSort(lst):
    steps = []
    comparisons = 0
    swaps = 0
    lst2 = []
    for i in range(len(lst)):
        lst2.append(lst[i])
    for i in range(1, len(lst2)):
        for j in range(i, 0, -1):
            comparisons = comparisons + 1
            steps.append([list(lst2), j - 1, j, "orange", comparisons, swaps])
            if lst2[j] < lst2[j - 1]:
                temp = lst2[j]
                lst2[j] = lst2[j - 1]
                lst2[j - 1] = temp
                swaps = swaps + 1
                steps.append([list(lst2), j - 1, j, "red", comparisons, swaps])
    return steps


def mergeSort(lst):
    global mergeComparisons, mergeSwaps
    mergeComparisons = 0
    mergeSwaps = 0
    steps = []
    lst2 = []
    for i in range(len(lst)):
        lst2.append(lst[i])
    mergeSortHelper(lst2, 0, len(lst2), steps)
    return steps


def mergeSortHelper(lst2, start, end, steps):
    global mergeComparisons, mergeSwaps
    if end - start < 2:
        return
    mid = (start + end) // 2
    mergeSortHelper(lst2, start, mid, steps)
    mergeSortHelper(lst2, mid, end, steps)
    left = lst2[start:mid]
    right = lst2[mid:end]
    merged = []
    leftTaken = 0
    rightTaken = 0
    while len(left) > 0 and len(right) > 0:
        mergeComparisons = mergeComparisons + 1
        steps.append([list(lst2), start + leftTaken, mid + rightTaken, "orange", mergeComparisons, mergeSwaps])
        if left[0] <= right[0]:
            merged.append(left.pop(0))
            leftTaken = leftTaken + 1
        else:
            merged.append(right.pop(0))
            rightTaken = rightTaken + 1
    for x in left:
        merged.append(x)
    for x in right:
        merged.append(x)
    for k in range(len(merged)):
        lst2[start + k] = merged[k]
        mergeSwaps = mergeSwaps + 1
        steps.append([list(lst2), start + k, start + k, "red", mergeComparisons, mergeSwaps])


def quickSort(lst):
    global quickComparisons, quickSwaps
    quickComparisons = 0
    quickSwaps = 0
    steps = []
    lst2 = []
    for i in range(len(lst)):
        lst2.append(lst[i])
    quickSortHelper(lst2, 0, len(lst2) - 1, steps)
    return steps


def quickSortHelper(lst2, low, high, steps):
    global quickComparisons, quickSwaps
    if low < high:
        pivot = lst2[high]
        i = low
        for j in range(low, high):
            quickComparisons = quickComparisons + 1
            steps.append([list(lst2), j, high, "orange", quickComparisons, quickSwaps])
            if lst2[j] < pivot:
                temp = lst2[i]
                lst2[i] = lst2[j]
                lst2[j] = temp
                quickSwaps = quickSwaps + 1
                steps.append([list(lst2), i, j, "red", quickComparisons, quickSwaps])
                i = i + 1
        temp = lst2[i]
        lst2[i] = lst2[high]
        lst2[high] = temp
        quickSwaps = quickSwaps + 1
        steps.append([list(lst2), i, high, "red", quickComparisons, quickSwaps])
        quickSortHelper(lst2, low, i - 1, steps)
        quickSortHelper(lst2, i + 1, high, steps)


def drawLeft(numbers, a, b, color):
    leftCanvas.delete("all")
    for i in range(len(numbers)):
        barWidth = 460 / len(numbers)
        tallest = max(numbers)
        x = i * barWidth
        height = numbers[i] / tallest * 250
        c = "#8aa4c8"
        if i == a or i == b:
            c = color
        if color == "green":
            c = "#00a888"
        leftCanvas.create_rectangle(x + 1, 260 - height, x + barWidth - 1, 260, fill=c, outline="")


def drawRight(numbers, a, b, color):
    rightCanvas.delete("all")
    for i in range(len(numbers)):
        barWidth = 460 / len(numbers)
        tallest = max(numbers)
        x = i * barWidth
        height = numbers[i] / tallest * 250
        c = "#8aa4c8"
        if i == a or i == b:
            c = color
        if color == "green":
            c = "#00a888"
        rightCanvas.create_rectangle(x + 1, 260 - height, x + barWidth - 1, 260, fill=c, outline="")


def newList():
    global lst, leftSteps, rightSteps, leftIndex, rightIndex, running, winner
    running = False
    startButton.config(text="Start race")
    size = int(sizeScale.get())
    lst = []
    if listType.get() == "Random":
        for i in range(size):
            lst.append(i + 1)
        random.shuffle(lst)
    elif listType.get() == "Reversed":
        for i in range(size):
            lst.append(size - i)
    elif listType.get() == "Nearly sorted":
        for i in range(size):
            lst.append(i + 1)
        for i in range(size // 10 + 1):
            a = random.randint(0, size - 1)
            b = random.randint(0, size - 1)
            temp = lst[a]
            lst[a] = lst[b]
            lst[b] = temp
    leftSteps = []
    rightSteps = []
    leftIndex = 0
    rightIndex = 0
    winner = ""
    leftLabel.config(text="Comparisons: 0    Swaps/writes: 0")
    rightLabel.config(text="Comparisons: 0    Swaps/writes: 0")
    messageLabel.config(text="Ready. Both sides start from the same list.")
    drawLeft(lst, -1, -1, "")
    drawRight(lst, -1, -1, "")


def makeSteps():
    global leftSteps, rightSteps
    if leftCombo.get() == "Bubble Sort":
        leftSteps = bubbleSort(lst)
        leftTitle.config(text="Bubble Sort   (worst O(n²), best O(n))")
    elif leftCombo.get() == "Selection Sort":
        leftSteps = selectionSort(lst)
        leftTitle.config(text="Selection Sort   (worst O(n²), best O(n²))")
    elif leftCombo.get() == "Insertion Sort":
        leftSteps = insertionSort(lst)
        leftTitle.config(text="Insertion Sort   (worst O(n²), best O(n))")
    elif leftCombo.get() == "Merge Sort":
        leftSteps = mergeSort(lst)
        leftTitle.config(text="Merge Sort   (worst O(n log n), best O(n log n))")
    elif leftCombo.get() == "Quick Sort":
        leftSteps = quickSort(lst)
        leftTitle.config(text="Quick Sort   (worst O(n log n)*, best O(n log n))")

    if rightCombo.get() == "Bubble Sort":
        rightSteps = bubbleSort(lst)
        rightTitle.config(text="Bubble Sort   (worst O(n²), best O(n))")
    elif rightCombo.get() == "Selection Sort":
        rightSteps = selectionSort(lst)
        rightTitle.config(text="Selection Sort   (worst O(n²), best O(n²))")
    elif rightCombo.get() == "Insertion Sort":
        rightSteps = insertionSort(lst)
        rightTitle.config(text="Insertion Sort   (worst O(n²), best O(n))")
    elif rightCombo.get() == "Merge Sort":
        rightSteps = mergeSort(lst)
        rightTitle.config(text="Merge Sort   (worst O(n log n), best O(n log n))")
    elif rightCombo.get() == "Quick Sort":
        rightSteps = quickSort(lst)
        rightTitle.config(text="Quick Sort   (worst O(n log n)*, best O(n log n))")


def doStep():
    global leftIndex, rightIndex, winner, running
    if leftIndex < len(leftSteps):
        s = leftSteps[leftIndex]
        drawLeft(s[0], s[1], s[2], s[3])
        leftLabel.config(text="Comparisons: " + str(s[4]) + "    Swaps/writes: " + str(s[5]))
        leftIndex = leftIndex + 1
        if leftIndex == len(leftSteps):
            drawLeft(s[0], -1, -1, "green")
            if winner == "":
                winner = "left"
                leftCanvas.create_text(10, 10, anchor="nw", text="1st place", font=("Helvetica", 13, "bold"))
            else:
                leftCanvas.create_text(10, 10, anchor="nw", text="2nd place", font=("Helvetica", 13, "bold"))
    if rightIndex < len(rightSteps):
        s = rightSteps[rightIndex]
        drawRight(s[0], s[1], s[2], s[3])
        rightLabel.config(text="Comparisons: " + str(s[4]) + "    Swaps/writes: " + str(s[5]))
        rightIndex = rightIndex + 1
        if rightIndex == len(rightSteps):
            drawRight(s[0], -1, -1, "green")
            if winner == "":
                winner = "right"
                rightCanvas.create_text(10, 10, anchor="nw", text="1st place", font=("Helvetica", 13, "bold"))
            else:
                rightCanvas.create_text(10, 10, anchor="nw", text="2nd place", font=("Helvetica", 13, "bold"))
    if leftIndex == len(leftSteps) and rightIndex == len(rightSteps):
        running = False
        startButton.config(text="Start race")
        leftWork = leftSteps[len(leftSteps) - 1][4] + leftSteps[len(leftSteps) - 1][5]
        rightWork = rightSteps[len(rightSteps) - 1][4] + rightSteps[len(rightSteps) - 1][5]
        if leftWork == rightWork:
            messageLabel.config(text="It's a tie!")
        elif leftWork < rightWork:
            messageLabel.config(text=leftCombo.get() + " wins! It did " + str(round(rightWork / leftWork, 1)) + "x less work (" + str(leftWork) + " vs " + str(rightWork) + " steps).")
        else:
            messageLabel.config(text=rightCombo.get() + " wins! It did " + str(round(leftWork / rightWork, 1)) + "x less work (" + str(rightWork) + " vs " + str(leftWork) + " steps).")


def startRace():
    global running
    if running == True:
        running = False
        startButton.config(text="Start race")
        messageLabel.config(text="Paused.")
        return
    if leftSteps != [] and leftIndex == len(leftSteps) and rightIndex == len(rightSteps):
        newList()
    if leftSteps == [] or rightSteps == []:
        makeSteps()
    running = True
    startButton.config(text="Pause")
    messageLabel.config(text="Racing...")
    while running == True:
        try:
            doStep()
            root.update()
            time.sleep((205 - speedScale.get() * 2) / 1000)
        except:
            break


def stepClick():
    global running
    running = False
    startButton.config(text="Start race")
    if leftSteps == [] or rightSteps == []:
        makeSteps()
    doStep()


root = Tk()
root.title("Sorting Race")

frame1 = Frame(root)
frame1.pack()
Label(frame1, text="Left:").grid(row=0, column=0)
leftCombo = ttk.Combobox(frame1, values=["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort"], width=15)
leftCombo.set("Bubble Sort")
leftCombo.grid(row=0, column=1)
Label(frame1, text="Right:").grid(row=0, column=2)
rightCombo = ttk.Combobox(frame1, values=["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort"], width=15)
rightCombo.set("Merge Sort")
rightCombo.grid(row=0, column=3)
Label(frame1, text="List:").grid(row=0, column=4)
listType = ttk.Combobox(frame1, values=["Random", "Nearly sorted", "Reversed"], width=13)
listType.set("Random")
listType.grid(row=0, column=5)
Label(frame1, text="Size:").grid(row=1, column=0)
sizeScale = Scale(frame1, from_=5, to=80, orient=HORIZONTAL)
sizeScale.set(30)
sizeScale.grid(row=1, column=1)
Label(frame1, text="Speed:").grid(row=1, column=3)
speedScale = Scale(frame1, from_=1, to=100, orient=HORIZONTAL)
speedScale.set(60)
speedScale.grid(row=1, column=4)

frame2 = Frame(root)
frame2.pack()
Button(frame2, text="New list", command=newList).pack(side=LEFT)
startButton = Button(frame2, text="Start race", command=startRace)
startButton.pack(side=LEFT)
Button(frame2, text="Step", command=stepClick).pack(side=LEFT)

frame3 = Frame(root)
frame3.pack()
leftTitle = Label(frame3, text="", font=("Helvetica", 14, "bold"))
leftTitle.grid(row=0, column=0)
rightTitle = Label(frame3, text="", font=("Helvetica", 14, "bold"))
rightTitle.grid(row=0, column=1)
leftCanvas = Canvas(frame3, width=460, height=260, bg="white")
leftCanvas.grid(row=1, column=0)
rightCanvas = Canvas(frame3, width=460, height=260, bg="white")
rightCanvas.grid(row=1, column=1)
leftLabel = Label(frame3, text="Comparisons: 0    Swaps/writes: 0")
leftLabel.grid(row=2, column=0)
rightLabel = Label(frame3, text="Comparisons: 0    Swaps/writes: 0")
rightLabel.grid(row=2, column=1)

messageLabel = Label(root, text="Pick two algorithms, make a list, and press Start.", font=("Helvetica", 12))
messageLabel.pack()

newList()
root.mainloop()
