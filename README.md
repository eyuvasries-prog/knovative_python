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

###############################################################################################################3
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
###########################################################################################################
# Linked List

A Linked List is a linear data structure where elements, called nodes, are stored in separate memory locations and connected using pointers. Unlike an array, a linked list does not require contiguous memory, so its size can grow or shrink dynamically during runtime.

Each node contains two parts:
- **Data** - the value stored in the node
- **Next** - a pointer/reference to the next node in the list

The first node is called the **head**. If the list is empty, the head points to `None`.

## Types of Linked List

### 1. Singly Linked List
In a singly linked list, each node points to the next node, so traversal is possible in only one direction (forward).

`10 -> 20 -> 30 -> None`

- The last node points to `None`, which marks the end of the list.
- We cannot move backwards to the previous node.
- It uses less memory compared to a doubly linked list.

### 2. Doubly Linked List
In a doubly linked list, each node contains a pointer to both the next node and the previous node, so traversal is possible in both directions.

`None <- 10 <-> 20 <-> 30 -> None`

- We can move forward and backward.
- Insertion and deletion are easier because we have access to the previous node.
- It uses extra memory for storing the previous pointer.

### 3. Circular Linked List
In a circular linked list, the last node does not point to `None`. Instead, it points back to the first node (head), forming a circle.

`10 -> 20 -> 30 -> 10 -> 20 -> ...`

- There is no end in the list; traversal can continue in a loop.
- It is useful in applications like round-robin scheduling and repeating playlists.
- A circular linked list can be singly or doubly linked.

## Basic Operations

### Insertion
A new node can be inserted at three positions:

| Position | Description | Time Complexity |
| :--- | :--- | :--- |
| At the Beginning | The new node becomes the new head. No traversal is needed. | O(1) |
| At the End | We traverse to the last node and attach the new node after it. | O(n) |
| At a Given Position | We traverse to the required position and insert the node there. | O(n) |

### Deletion
A node can be deleted from the beginning, end, or a given position. To delete a node, the previous node's `next` pointer is updated to point to the node after the deleted node.

| Position | Time Complexity |
| :--- | :--- |
| At the Beginning | O(1) |
| At the End | O(n) |
| At a Given Position | O(n) |

### Traversal
Visiting every node one by one, starting from the head, until we reach `None`. Time complexity is O(n).

### Searching
Checking each node one by one to find a target value. In the worst case, we may check all nodes, so time complexity is O(n).

## Important Problems

### 1. Reverse a Linked List
Reversing means changing the direction of all pointers so that the last node becomes the head.

Before: `10 -> 20 -> 30 -> None`
After:  `30 -> 20 -> 10 -> None`

This is done using three pointers: `prev`, `curr`, and `next`.
- Time Complexity: O(n)
- Space Complexity: O(1)

### 2. Detect a Loop in a Linked List
A loop exists when a node points back to a previous node instead of `None`, causing infinite traversal.

This is solved using **Floyd's Cycle Detection Algorithm** (Slow and Fast Pointer method):
- The `slow` pointer moves 1 step at a time.
- The `fast` pointer moves 2 steps at a time.
- If both pointers meet at the same node, a loop exists.
- If the `fast` pointer reaches `None`, there is no loop.

- Time Complexity: O(n)
- Space Complexity: O(1)

## Advantages
- Dynamic size; it can grow or shrink as needed.
- Insertion and deletion at the beginning are fast (O(1)).
- No memory is wasted, as memory is allocated only when a node is created.

## Disadvantages
- Random access is not possible; we must traverse from the head to reach any node.
- Extra memory is required to store pointers.
- Searching takes O(n) time.

## Time Complexity Summary

| Operation | Singly Linked List |
| :--- | :--- |
| Access / Search | O(n) |
| Insert at Beginning | O(1) |
| Insert at End | O(n) |
| Delete at Beginning | O(1) |
| Delete at End | O(n) |

# searching , sorting and linked list memory table 
Memory Table
Topic	Story keyword
Linear search   	    Room by room, onnu onnu-a paaru
Binary search           Nadu paaru, half thookku (sorted venum)
Bubble	                Pakkathu books swap, bubble mele varum
Selection	            Sinna book select, front-la vai
Insertion	            Card hand-la insert
Merge	                Pirichu, apram merge
Quick	                Pivot, left sinna, right periya
Linked list	            Train coaches + links
Singly	                One-way
Doubly	                Two-way
Circular	            Merry-go-round
Reverse	                Train-a thirumbu
Insertion               (LL)	Puthu coach, connect order mukkiyam
Deletion                (LL)	Reconnect first, remove later
Loop	                 Aamai and muyal, last link cut