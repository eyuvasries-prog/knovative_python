# knovative_python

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
It also has 2 sub-types:
Circular Singly: Goes in a circle, but only forward.Circular Doubly: Goes in a circle, and you can move both forward and backward.Difference at a GlancePointSinglyDoublyCircularMovementForward onlyForward + BackwardIn a circleLast coachPoints to nothingPoints to nothingPoints to the first coachMemoryLessMoreDepends on the typeDifficultyVery easyA little harderNeed to be carefulExampleOne-way roadTwo-way roadMerry-go-roundRemember it like this:
Singly = One-wayDoubly = Two-wayCircular = Round