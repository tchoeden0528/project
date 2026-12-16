# Sorting Race

**Demo video:** https://drive.google.com/drive/folders/1zRmOs4TyzYK-kkaeOwnuBAwruiDvy6jg?usp=sharing

## About
This is an interactive game where, given a list, two different sorting methods can go head to head in a race to sort said list. The bars change colour as they are being compared and swapped, and the counters show just how much work each sorting method does.

## Features
- Race any two of: Bubble, Selection, Insertion, Merge and Quick Sort
- Both sides use the same list, so the race is fair
- Colours: yellow = comparing, red = swapping, green = sorted
- Live counters for comparisons and swaps
- List types: Random, Nearly sorted, Reversed
- Sliders for list size and speed, plus Pause and Step buttons
- Shows the Big-O of each algorithm and announces the winner

## Installation
You need Python 3.8 or newer. Nothing else needs to be installed.

## How to run
1. Download or clone this repository: https://github.com/tchoeden0528/project
2. Open a terminal in the project folder.
3. Run: `python sort_race.py`
4. Pick two algorithms and a list type, then press Start race.

## How it works
Each sorting algorithm is written as a Python generator, which pauses after every comparison or swap. The app takes one step from each algorithm at a time and redraws the bars, which creates the animation.

## Lessons Learned
Some things I learned include the abstract thinking required to properly use the many different sorting algorithms, and the different speeds of each method, like how each method is good in its own way. I also learned how Python generators can pause a function, and how to use Tkinter to make buttons and sliders.

## Opportunities
While looking into all these sorting methods, I came across other ones such as heap sort and shell sort, which I think would be a mildly interesting thing to add. Possibly showing the values of the bars with maybe a short text explanation, just so beginners that wish to visually see the process can do so. Allowing the user to create their own list and send it, just as another little thing for beginners or for those interested. Or even maybe posting it online as an app or website so anyone can use it as they please without needing Python.

## Wins
For me, it was sort of difficult to visualize the process myself, and this app really allows me to easily watch how each method works, and it is much easier to actually watch why some algorithms are faster than memorizing Big-O. That both sorting methods in the race actually use the same list for a fair comparison. Actually finalizing the culmination of my hard work and seeing the game on screen fully functional.

## AI Use
I used claude to assist is picking an option(i created a list of different games and it randomly picked one that it deemed manageable), as well as it assisted in the cleaning up and formatting of my code making sure not to change anything actually written by me but just so whoever is marking it has an easier time, assisted in my use of tkinter as in when needing to create a slider it assisted as such. 
