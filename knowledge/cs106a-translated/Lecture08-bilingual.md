# CS106A Lecture 8 - 中英对照

---

## 英文原文

Programming Methodology-Lecture08

Instructor (Mehran Sahami):
	Alrighty.  Welcome back to yet another day of CS106a.  Couple quick announcements before we start  so first announcement, there is one handout which Im not sure if its here yet, but it will be here momentarily if its not here now.  You can pick it up on the way out.  I think Ben might have just been delayed on the way in.  So there is one handout; hopefully, you can pick it up on the way out if you didnt see it back there now.  Its already posted online as well.  So if you dont get it in class, you can get it online, or you can get it  theres the Handout Hangout as we like to refer to it, which is a bunch of file folders on the first floor of Gates where theres hardcopies of all the handouts that get left over from class.

	So another quick point, its still a little early to talk about plus pluses because some of the programs that youve written are, sort of, simple enough that its difficult to, sort of, way overshoot what were expecting, which is what we want for the plus plus, but I just want to say a little note about plus pluses just because pretty soon thats, hopefully, what youre gonna be going for.  If you think youre gonna add extensions to an assignment beyond the basic functionality, what we ask is that you do two versions.

	You do one version that is your nice, clean, well-decomposed, commented version that is everything that you would need to do to do the assignment well done just as the specification suggests, and then do another  create another file, or you can just copy this file that you started with and start working on that.  You might need to give it a slightly different name for the class like, My extended version of this, or whatever, and thats where you should add all your extensions.

	And the reason we do that is because sometimes in the past when people have added extensions to their assignments, theyve inadvertently made things, in terms of software engineering, really ugly that they didnt mean to, or they ended up actually breaking some piece of the basic functionality because they were trying to do something way more complicated.  And so thats why we ask for two versions if youre gonna go for the plus plus, so we know you were able to do all the basic stuff and do it cleanly, and then if you want to add extensions, we can look at those extensions, and if the extension happen to break something along the way, you wont get penalized because well have your basic version as well.  So if youre going for the plus plus, two versions of the program that you want to submit for the plus plus, the basic version that has all the functionality, everything nice and clean, and then whatever youre gonna do for the extension.

	Alrighty.  So with that said, time to get into the real meat of things, and were gonna do a little bit of review of what we talked about last time.  Remember last time we talked about our friend, the method, and one of the things we said about method was, like, a CD player was like a method, and part of the idea was it had this generalization capability, that it had some parameter of the CD you put in, and out came music, and the music that came out depended on the CD that you actually put in.  

	Now part of the reason, besides just getting generality, is this notion of information hiding.  So when we think about having  this is, kind of, the software engineering principle for the day  when we think about having methods, part of the reason to have a method, and to give it a good name, and to generalize it with parameters is because you dont want the person whos using that method to have to worry about all of the internals of that method.

Here is a simple example.  Most of you have seen the readInt function or the readInt method, and it reads information from the user, and we did a little example in class where the user typed in something that wasnt an integer, and it said, Illegal format, and it asked for it again.  It does all of that for you.  Do you need to know any of the internals of readInts?  No.  You can just use it because its hiding information from you.  Its hiding all of the complexity of being able to get some data from the user, do error checking on that data, give the data back to you.

	And so, as a result, you can write your programs where you just have this one line in there.  You get data from the user, and you dont care what all is going on in order to get that data from the user.  Thats the same kind of mindset you should be thinking about when you write your methods.  Your methods should basically think about solving one problem each, and you want to think about that problem, sort of, being something general that makes sense to hide that information from the user.  So when the user called your method, for example, theres a nice comment that explains what it does, that explains what the parameters are, so they dont need to go into the code of you method to actually figure out what it doe

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
