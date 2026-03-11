# CS106A Lecture 19 - 中英对照

---

## 英文原文

Programming Methodology-Lecture19

 
Instructor (Mehran Sahami): 
Howdy.  So welcome back to yet another fun filled, exciting day in CS106A.  I dont know if theres any days actually we started where I didnt say that.  I dont know.  Someday, I should go back and watch the video.  But theyre all fun filled and exciting, arent they?  So its not like false advertising.
Theres no handouts today.  A little breather after the four handouts you got last time.  And another quick announcement, if you didnt pick up your midterm already, you can pick it up.  Theyre along the back wall over there in alphabetical order, so hopefully you can pick it up if you havent already gotten yours.
If youre an SITN student and youre worrying about where you can get your midterm, it will be sent back to you through the SITN courier, unless you come into class and you picked it up, in which case it wont be sent back to you because then you already have it.
All righty.  So any questions about anything weve done before we delve into our next great topic?  All right.  So time for our next topic.
And our next topic is really a little bit of a revisiting of an old topic, kind of an old friend of ours, and then were gonna push a little bit further.  So remember our old interface.  I always love it when math books say like recall and they have some concept, and I look at that, and Im like, Oh, recall the interface.  Oh, what good times the interface and I had, like we were holding hands and running through a garden, the interface and I, and I recall our happy times together.  So nows the time to recall the interface.
What was an interface?  Right?  Last time when we talked about interface, we talked about something really generic, which was basically  it was a set of methods.  And this was a set of methods that we sort of designate that some sort of classes actually shares.  So its a common set of functionality  common functionality among a certain set of classes.

And we talked a little bit about how yeah, theres  if you had some notions of [inaudible] classic standing in other class,  you get sort of that same idea, but the real generality of interface is with  that you could have certain things that werent related to each other in an object hierarchy or a class hierarchy that you still wanted to have some common methodology.  
And you sort of saw this all before, so in the days of yore when we talked about G objects.  Remember?  Those little fun graphical objects like the GLabel and the GRect, and all that happy stuff.  And we said there were a bunch of interfaces there.  
Like for example, there was an interface called GFillable, and the GFillable interface had certain methods associated with it, like you could set something to be filled, or you could check to see if it was filled.  And we said some of the objects actually implemented this interface, so for example, GRect, and GOval, and a couple others actually implement this GFillable interface.  And there were other things like GLabel where it didnt make sense to have a filled or unfilled label, so GLabel didnt implement this interface.  Okay?  And it was just kind of a set of functionality.
Were gonna kinda return to this idea of interface to talk about some of the things that weve actually done so far, like array lists, and some new concepts youre gonna learn, and how it relates to our notion of interfaces.  

But the more general thing to take away from interfaces is in terms of thinking about how theyre actually implemented for their syntax.  Sometimes what youll see in the actual code when you see that a particular class implements the methods that are considered part of some interface, the way we write is that is we say public class, and then we have the class name just like we usually do.  So Ill write class name here, and Ill underline it to indicate that this is just a placeholder for the actual name of the class as opposed to writing class name.
And then what we would write is implement  this would all generally be on the same line, much in the same way when youve seen before like your class, my program extends console program, or extends graphics program.  Here we have a notion of implements, which is an actual word in Java, and then the name of the interface that it implements.  So this over here would be the interface name.
So you can imagine somewhere in the definition of the GRect class, there is a GRect class that implements GFillable.  And GFillable is defined to be some interface somewhere which just specifies a set of methods, and any class that implements that interface needs to provide its own version of the methods.  Thats all it means, so for a class to implement some interface just means that that interface specifies some set of methods, and this class provides all of those methods.  By providing all of those methods, it whats called implements the interface.  Okay?
And its perfectly fine for a class to not only implement an interface, but also to extend some o

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
