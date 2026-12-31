# knovative_python

First, Sorting na enna? Searching na enna?
Oru class-la 30 students nikkuraanga-nu vechukko.Sorting na, avangala height order-la nikkavekuraadhu. Chinna height first, periya height last. Illa perusu first, chinnadhu last.Searching na, andha group-la un friend enga nikkuraan-nu theduradhu.Rendum vera vera velai. 

Sorting = order-la vekuradhu. 
Searching = theduradhu

## What is Sorting and Searching?

Think of 30 students standing in a class.

**Sorting** means making them stand in height order. Smallest first, tallest last.

**Searching** means finding where your friend is standing in that group.

Sorting = Arranging in order
Searching = Finding something

---

## Searching

### 1. Linear Search
You go to the first student and ask, "Are you Ravi?"
If not, you go to the next student, then the next, one by one until you find him.

It is slow, but it works even if the students are not in order.

### 2. Binary Search
For this, the students must already be standing in height order. That is the main condition.

You check the student in the middle. Is your friend taller than him? Then search only on the right side. Is he shorter? Then search only on the left side.

Every time, half the students are removed. So it is very fast.

**Summary:**
- Linear Search = Search one by one
- Binary Search = Search by dividing into half, but data must be sorted

| Searching | How it Searches | Sorted Data Needed? |
| :--- | :--- | :--- |
| Linear Search | One by one | No |
| Binary Search | Half by half | Yes, compulsory |

---

## Sorting

### 1. Bubble Sort
Compare two students standing next to each other. Push the taller one to the back.
After one full round, the tallest student will reach the last position, like a bubble rising to the top.

It is easy to understand, but very slow.

### 2. Selection Sort
Find the shortest student in the whole group and make him stand first.
Then find the shortest among the remaining students and make him stand second.
Repeat this again and again.

### 3. Insertion Sort
This is like playing cards in your hand.
When a new card comes, you insert it in the correct place.
In the same way, a new student is inserted in the correct position among the students who are already in order.

### 4. Merge Sort
Divide the group into half, and half again, until only one student is left in each group.
Then merge them back together in correct order.

It is fast, but it needs extra space.

### 5. Quick Sort
Select one student as the **pivot**.
All students shorter than the pivot go to the left side. All students taller than the pivot go to the right side.
Then repeat the same process for the left group and the right group.

It is very fast, so it is used in most real applications.

---

## Sorting Comparison

| Sorting | How it Works | Speed |
| :--- | :--- | :--- |
| Bubble Sort | Compare neighbours and push | Slow |
| Selection Sort | Find smallest and place first | Slow |
| Insertion Sort | Insert in correct place | Medium |
| Merge Sort | Divide, sort, and merge | Fast |
| Quick Sort | Divide using a pivot | Very Fast |

---

## Final Summary

- **Bubble Sort** = Push the biggest to the end
- **Selection Sort** = Pick the smallest first
- **Insertion Sort** = Insert in the correct place
- **Merge Sort** = Divide and merge
- **Quick Sort** = Divide using a pivot
- **Linear Search** = Search one by one
- **Binary Search** = Search half by half

What is a Linked List?
Think of it like a train.
Each coach is called a Node. Every coach has 2 things:
The passenger inside - this is the DataA rope to the next coach - this is called NextThe first coach is called the Head. If you hold the Head, you can reach the whole train. If you lose the Head, you lose the whole train.
Now let's see the types.
1. Singly Linked List
This is a one-way train.
The coaches are connected only in the forward direction. You can go from 1 to 2, and 2 to 3. But you cannot go back from 3 to 2.
Use: For simple work where you only need to move forward.
2. Doubly Linked List
This is a two-way train.
Every coach has a rope to the front coach and also a rope to the back coach. So from the middle, you can go forward or backward.
It's like the Back and Forward buttons in a browser.
Use: When you need to move in both directions. But it uses more memory because it stores two ropes instead of one.
3. Circular Linked List
This is a merry-go-round train.
The last coach is connected back to the first coach. There is no end. You keep going round and round.
It's like a song on repeat mode, or players taking turns in a game again and again.
Use: When you need to come back to the start again and again.
example : music playlist
It also has 2 sub-types:
Circular Singly: Goes in a circle, but only forward.Circular Doubly: Goes in a circle, and you can move both forward and backward.Difference at a GlancePointSinglyDoublyCircularMovementForward onlyForward + BackwardIn a circleLast coachPoints to nothingPoints to nothingPoints to the first coachMemoryLessMoreDepends on the typeDifficultyVery easyA little harderNeed to be carefulExampleOne-way roadTwo-way roadMerry-go-roundRemember it like this:
Singly = One-wayDoubly = Two-wayCircular = Round   