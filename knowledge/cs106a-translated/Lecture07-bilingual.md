# CS106A Lecture 7 - 中英对照

---

## 英文原文

Programming Methodology-Lecture07

Instructor (Mehran Sahami)
:Alrighty.  Welcome back to yet another fun-filled exciting day of CS106a.  So a couple quick announcements before we start  first announcement, there are two handouts in the back.  Hopefully, you already got them.  If you didnt already get them, you can get them later.

Second announcement, just a little reminder, microphones, if you go ahead and pick up those microphones right now and keep them in your lap.  Theyre warm.  Theyre cozy.  Theyre fun.  Use them to ask questions.  Just because, looking at the videos, got a, kind of, general reminder that the questions arent actually coming through.  Whoa, or I can just breath real heavily into my microphone.  

All right.  So one real quick point before we dive into the main meat of the lecture, its just a clarification on something we did last time called The Cast.  So remember last time where we had a cast, which was this thing that allowed us to say treat this one data point, or this one data item, this one variable as a different type for one particular operation.

And so last time I told you you could actually do something like int X equals  lets say we had some double up here, like YY, and maybe Y got some value like 3.5, and I said you could do a cast like this, and we put Y here, right?  And so thatll take Y.  Itll truncate it, right?  It drops everything out of the decimal point and assigns it to an int.

And I, sort of, said, misspeaking, actually, that you could drop this part.  It turns out that in Java, any time you do a cast of something, that loses information.  Like, when you go from a double to an integer because it truncates, it drops everything after the decimal point, you have to put in the cast, so you have to make this explicit.

If you go the other way around where youre not losing information, like, if you were to have Y equals X at some point where you know that X is an int and Y is a double, youre not gonna lose information by assigning an int to a double.  So there youre okay.

You can do the explicit cast if you want, and actually I would encourage you, actually, to use the explicit cast, but in this case, you dont need it.  In this case over here you actually do.  So when you lose information, you need to make an explicit cast.  For most of you, it probably wont affect your day-to-day life, but thats just something you should know.  Alrighty.  So any questions about anything weve done up to now?

Were just gonna, kind of, press ahead with something that weve talked about last time.  Remember last time were talking about our friend the while loop?  And the while loop was something that you used when you dont know how many times youre gonna do something.  This is what we refer to as an indefinite loop  not an infinite loop, right?  Its important that you have de in there.  Infinite loop keeps going forever, but an indefinite loop is one that when it starts out, you dont know how many times youre gonna do something.  Youre just gonna do it some number of times.

Well, it turns out theres times in life where youre gonna do something some number of times.  You dont know how many, but you figure you probably want to do it at least once, okay?  This was, kind of, the case of my brother going to college.  Like, he figured, Im gonna go to college.  But when he got there, he didnt know how many degrees he was gonna get, and he just keep going and going, and five degrees later, he was, kind of, like, Okay.  I think Im done now.  So that was his while loop, right?  He didnt know how many times, but he knew he wanted to do it at least once.

Now, the interesting thing is that in programming, this actually happens fairly commonly.  So Ill show you a quick example of this.  If we go over to the computer, theres something we call the loop and a half because in some sense, you want to half of the loop at least once, okay?  Think about it this way.  Lets say we want to take some program that reads in a bunch of numbers from the user until the user enters zero to stop, and it, kind of, computes the sum of all those numbers, so it adds them all together.

So we might have, basically, some sentinel value, right?  Were gonna use our constant, our little friend last time that we talked about, the constant, to define what is that value that the user enters in which point they want to stop entering values.  This, is in programming speak, is often referred to as a sentinel.  Its, kind of, the last thing Im gonna give you that tells you Im done; Im not gonna enter any more values.  But until I give you that sentinel, Im gonna give you a bunch of values that I want you to add together, for example.

So that sentinel we might define as a constant, and so we could have some loop that says well, if Im gonna keep track of some total or some sum of all the values you enter, that homes gonna start at zero.  Im gonna ask you for some value, so Im gonna read in some integer and store it in the little box n

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
