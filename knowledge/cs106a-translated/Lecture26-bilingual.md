# CS106A Lecture 26 - 中英对照

---

## 英文原文

Programming Methodology-Lecture26
 
Instructor (Mehran Sahami): 
All right.  Welcome back to  what kind of day is it going to be in 106a?  Anyone want to  fun-filled and exciting.  It always is.  Thanks for playing along.  So a couple quick announcements before we start.  One announcement is that there is one handout today, so several people have asked in the past, these programs that I make in these classes are kind of cool.  I would like to be able to share them with my friends and relatives and whoever else.  We're going to talk a little bit about how you do that today and what that means underneath the hood, but the handout actually explains it all.  It's this notion of a jar file.  We'll talk more about a jar file as we go along. 

The graphics context, for those of you who are doing it, is due today.  Just wondering, quick show of hands, how many people entered the graphics contest.  Wow.  Not as many as I would've thought.  There could be a couple people who are at home, even if you don't win of getting 100 on the final in a random drawing.  So that's a good sign. 

One thing I do want to check, I just heard a little bit before class that some folks were having some trouble submitting their graphics contest because there actually might have been an issue with the server that takes submissions.  So if you submitted to the graphics contest, whether you're in here or you happen to be watching the video, email me, and let me know what the name of your contest entry was.  That way, I know for sure that we actually got all the contest entries that we think we had, and if we didn't get one, I can email you back.  The thing I would ask you is, if you can't email me any time this weekend because this weekend is actually, when we're going to make the first pass looking over all the contest entries, and then we're going to have a small pool that we'll take to the section leaders.  They will vote and give the winner.  I'll announce the winner in class next week. 

I might show a demo of the winning two as well.  We might do the random drawing in class as well to see who actually gets the third coveted random drawing spot, even if you don't win.  So please email me if you entered the graphics contest, just to make sure.  

One other thing with email for SCPD students, I know it's still a little too early to think about final exams, but if you're an SCPD student, it's not too early.  If you're not an SCPD student, it's not too early, either.  But for SCPD students, if you're taking the final exam, if you plan of taking it at your sites and you're not going to come on campus to take it, email me by 5:00 p.m. December 5, letting me know that you're taking it at your site and the name and email of your site coordinator, just like the midterm.  That way, I can get the information to your site coordinator for the final well before the final.  

If you're planning on coming on campus to take the final, you can feel free to send me an email to say you're coming on campus.  If I don't hear from you, I will assume you're coming on campus.  So you only need to email me if you're taking it at your site, so please do that if you're an SCPD student and you plan on taking it at your site.  

Any questions about anything we've done so far before we dive into our next great topic?  All right. 

One of the things that we've done the whole time in this class is we use these things called the ACM libraries.  The ACM libraries are a set of libraries that are actually created by a task force of people.  The ACM is the Association of Computing Machinery.  We talked about them at the very beginning of the class when we talked about these libraries.  They put together some nice libraries of stuff that are really useful for teaching, which is why we use them. 

Today, what I'm going to do is lift a little bit underneath the hood and talk about standard Java, which is what you would get if you didn't use the ACM libraries and you just used the standard Java libraries.  Now, there's no reason why you can't continue to use the ACM libraries after this class.  They're just another set of libraries that were written by a group of people that you're certainly welcome to use.  

So there's no reason why you should stop using them, but there were a couple important issues related to standard Java.  Now it's time for you to know.  So the first thing that's related to thinking about standard Java is when you're running your programs, when you go into Eclipse and you click on the little running guy to compile your programs.  It give you a list of what classes you actually might want to run. 

If you only have one project, you may only get one choice, but one of the things you kind of think about is in the name surfer program, I actually have four or five different classes.  How come it always knew which class to run?  How come it always knew the name surfer class was the class that I actually should run?  Anyone want to venture a guess? 

 
Student:

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
