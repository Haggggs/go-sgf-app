# CS106A Lecture 23 - 中英对照

---

## 英文原文

Programming Methodology-Lecture23

Instructor (Mehran Sahami): 
So welcome to the 106A lecture just before Thanksgiving.  I thought attendance might not be spectacular today.  People are still filtering in, but its good to see so many of you here, though.  Im sure some of you have already headed home.

You may be wondering who I am.  I would have thought before we got back mid-quarter evaluations that you stood a chance of recognizing me as the TA of your class, but the comment of more than half of the people who responded to the question of how is Ben doing was, I dont know Ben.  Ive never interacted with Ben.  So I assume hes doing a great job.

Most of you jumped to that conclusion.

But  so I sort of chased at this, but not much.  I realize, though, that I would enjoy the opportunity to develop a little more exposure.  And so Maron and I decided to switch roles for today.  In fact, hes making copies as we speak, and theres going to be one handout thats sort of pertinent to what youll be doing for [inaudible] the next assignment.  And he should be back any time, but I certainly cant blame him for being  running a little late since I was supposed to make the copies before class myself.

So anyway, in my capacity as Maron, I dont hope to be as spontaneous or as funny as he is, but I do hope to talk about something that is a little bit off of the sort of charted path of CS106As curriculum.

So one way of describing the things that youre learning in 106A is that youre learning how to take the ways that you already know of doing things that may take you some time and maybe error-prone in the doing of them and tell a computer precisely how to do them so that you reap the benefits of a machine being able to execute those instructions.  And theyll be faster.  Therell be fewer errors as long as you get the instructions right in the first place.  

And thats got to be an exhilarating feeling.  Its got to be empowering, or at least it was when I was sitting in your place as a freshman, to know that, all of a sudden, if you have a good idea  if you can come up with a procedure for solving a problem that youve always had and tell a computer how to do it, then the computer will be able to do that over and over and over again.

All right?  So thats 106A in a nutshell.  So its sort of  its not a perfect metaphor.  What does it mean to run breakout by hands?  I dont know.  

So what I  the distinction Im trying to make between what youve been learning so far and what you will learn, hopefully, in this lecture  and certainly if you go on to CS106B  is that there are things that computers can do that you couldnt possibly have simulated by hand.  Computers can handle so much more data than you could ever manage to sort through on your own manually that its worth youre learning a bit about how to make them do that  how to think about instructing a computer to do something that you couldnt possibly have done.  

So today, were going to talk about two of the most important kinds of those problems in computer science, and Im going to stop just talking at you and show you some examples in a second.  But those two topics are searching and sorting.  How do you find something in a set of things that you have?  And how, if you could impose some structure on that set, would you both find it more quickly, and  I guess I got ahead of myself  how would you go about imposing the sort of structure that would help you find it more quickly?

All right.  So if Im seeming to ramble, that stops now.  

So searching and sorting  I say they are important, and I hope you believe me, and you think that for that reason, its worth talking about for an entire lecture.  But they really are just a way of getting to talk about something a little deeper, which is this concept of algorithmic efficiency that we havent said much about in the class so far.  So thats the third part of this two-part lecture.

Whats the deal with searching?  Well, searching doesnt quite fit the mold as something you couldnt do by hand.  You find things all the time.  Chapter 12 of the book looks at two operations of the searching and sorting.  This is pretty generic.  All right.

So searching is simpler.  You can define a search problem  say you have an array or some other collection of things, and you have something you want to find.  The typical way this is done is that you want to find the index into the array  where that element was  or, in a more generic case, you want to find out if that element is even in the array.  So you want to have some way of determining that it wasnt actually found.  

And that may be all you care about.  It may be the case that, if the search routine returns anything other than negative one, you dont actually care what its value was.  But we adopt  I will adopt the convention for this lecture that if you dont find what youre searching for, then the method that you wrote to do the search should return a negative value since thats not a valid index

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
