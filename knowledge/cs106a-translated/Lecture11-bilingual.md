# CS106A Lecture 11 - 中英对照

---

## 英文原文

Programming Methodology-Lecture11

Instructor (Mehran Sahami):
Hi, all.  Welcome to CS106A.  Let's go ahead and get started.  If you're on your way in, just feel free to come on in.  You can always get the handouts at the end.

A couple quick announcements before we dive into things.  There's two handouts today.  There's a whole bunch of coding examples.  There's coding examples up the wazoo.  They're sort of like  I gave you a bunch of code that might just be useful for you to look out for Breakout, just because it's good times.

So also related to Breakout  no, I think we just change the way we say this.  It's just Breakout, and so any time you see people on campus  every quarter I come up with some random thing that I wanted to try to get people on campus to say.  And I've never gotten one to take off seriously.  Well, let's see if we can actually get Breakout to work.  So just practice that.  

On the count of three:  One, two, three.

Students:

Breakout.

Instructor (Mehran Sahami):
Yeah, good times.  All right.  See, sometimes you gotta find these little [inaudible] of humor yourself.  

Anyway, the note on Breakout is that first of all, there's actually a version of it that's available on the Web site, so you can actually play around with.  The other one is we've talked a lot about classes so far.  And with the initial project that we give you for Breakout, there's one class in there, you don't actually need to write a whole bunch of separate classes for Breakout.  It's perfectly reasonable to write all your code in that one class.  

If you want to add additional classes and have additional files in the project, and do it like we did in class, that's perfectly fine, and if it makes sense for you.  But you shouldn't necessarily feel obligated that, "Oh, we talked about classes, so we have to do that for Breakout."  For Breakout, you're actually fine.  Classes can potentially provide some [inaudible], but they're not a requirement for the assignment.  

So just couple other quick questions.  In class recently  so now that we've had a few classes, you can sort of get the feel for  we do some stuff on slides.  Occasionally, we do some stuff on the board.  And so I wanna get a preference.  If you have a  if you get a notion  if you have a preference for slide versus board.  

How many people prefer slides? 

How many people prefer the board?

Interesting.  All right.  How many people like some combination of the two?  You can vote again if you want.

All right.  So we'll try to do that.  All righty.  So today's gonna be a little slide-heavy day because we didn't have the vote so far.  But we'll try to do some more board stuff as well.

So here are the class hierarchy you saw before.  And we covered a lot of the class hierarchy last time.  But there were still a few bits that we have left to cover, which is GImage, GPolygon, and GCompound.  So you'll see those.  And then you'll be ready to do all kinds of cool stuff today.  

As a matter of fact, today we're gonna break out things you can do with a mouse and graphic  and more graphics kind of stuff with the mouse.  And it's just a whole bunch fun [inaudible] doing Breakout.  

So GImage:  All the GImage is, and this is a funky way that you can put pictures inside your program, like pictures that you take with a camera or whatever or your phone.  You can just stick them in your program.  And the way you do this is there's a class called GImage.  And so you can create an object of type GImage by saying, "new GImage."  You give it the name of the file.  That's the full file name that with a dot and whatever ending it has, and then the xy location for where you wanna display that image.  The xy is the upper left-hand corner of the image.

So the file  image file is the name of the file containing the image, and x and y, as I just mentioned, are those coordinates.  Now, where you have to stick this file  that's something to remember.  So when it looks for the this file, what it will do is it will look in your current project folder, and if it does not find that file name in your current project folder, then it will look in a subdirectory named "Images."  

So you can have the subfolder if you have a whole bunch of pictures called "Images" inside the folder for your project.  Put all your images there.  It will also look there as well.

If it's not in either one of these places, bad things happen.  And if you wanna know what bad things happen, you can actually try it.  But I wouldn't encourage you to try to do bad things.  So just stick in the folder with your project, and you'll be fine.  And you'll get the image.  

So let me show you an example of what that actually looks like.  Just so you know, both .gif or "jif" formats.  Some people say "jif," even though the "g" stands for "graphics" over here, which is kind of a hard "g," and then .jpg, which is another graphics standard, and you'll see the files either in .jpg or .jpeg, which just another format.  Bo

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
