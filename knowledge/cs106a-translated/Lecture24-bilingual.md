# CS106A Lecture 24 - 中英对照

---

## 英文原文

Programming Methodology-Lecture24

Instructor (Mehran Sahami): 
So welcome back!  So yet another fun-filled, exciting day of 26A.  After the break, it almost feels like  I came into the office this morning, not that I wasnt in the office during the entire break, but I came into the office this morning and it felt like a new quarter had started.  And I was like, oh, its been a whole week.  And Im sure for you, it feels like you just wish a new quarter was starting because we still have two weeks left.

So a couple quick announcements before we get into things.  One is there is one handout, which is your section handout for this week.  And kind of one of the themes of this week is bigness.  In some sense writing bigger programs, bigger data structures, thats the whole deal.  And well kind of talk about that as we go along.

Another quick announcement, just wondering how many people tried the Name Surfer demo online and had a problem with it?  You folks, yeah, we updated it.  So evidently there was some issue that only shows up on Windows XP with Java 1.6.  And like, if you had a Mac you didnt see it, if you had Vista, presumably, you didnt see it, if you had Java 1.5 you didnt see it.  But in that one case, it would come up, so the name suffer web applet demo was updated a few days ago, I think on Friday, maybe.  So now it should work for everyone, hopefully.  If you still have an issue, let me know.

The only thing that youll see now, though, if youll try running this applet, is that the interactors, instead of it being on the south border of the screen are on the north border of the screen.  That was just a little hackler we had to put in there to get things to work.  The functionality is exactly the same.

As a matter of fact, if you want, you can put your interactor and border on the north instead of the south.  Itll make no difference to the rest of your program other than where you say south for adding your interactors, you say north, thats the only place it makes a difference.  But you actually see that in the web applet version, the interactors are just in the north border instead of the south.  Otherwise, it doesnt make any difference.  But in case you saw that and was like freaked out, theres nothing to worry about.  Okay.

So also, I hope you had a good break.  Just wondering, how many of you actually enjoyed their week break?  Good time.  And how many were working most of that break?  Yeah.  Good times.  Hopefully, it didnt cause you too much pain, but if it did, hopefully, youre like, all caught up or ahead of the game in all your classes, now, so life is good.

So I want to spend a little bit more time talking about today, well, actually a lot of time talking about today, is thinking about data structures, building large-scale data structures.  And we begin to talk about it just a little bit before the break and its been a while so were going to review it a little bit and kind of build up even more.

But one of the things we talked about, in the past, right, what a lot of our computers do is they manage data.  They manage lots of data.  And in fact, I would venture to guess that theres a whole bunch of applications out there that manage a whole bunch of data about you, but you may not have thought about all the data they actually manage.  So some of the things that actually come up, for example, online stores, right.  Anyone actually bought anything online, just wondering.  Yeah.

Theres a huge amount of datas that involved with that.  Not only the particular transactions you make when you buy something, but keeping track of accurate transactions, figuring out things like people who buy product X also, tend to by produce Y.  All of that is data management.  And what makes those companies successful is they just do a very good job of managing their data.  Okay.

There are other things like, Im almost frightened to ask, but social networks, like, Facebook, or MySpace,  or ORCHID, or Friendster, or Linkdin, or you could just keep going on.  Anyone on a social network?  Just wondering.  Yeah.  Thats good because your next assignment is going to be to implement one so you can see what its actually like.  But that will be coming in a couple of days.  And theyre not that hard, really.  But what it is is a data management problem.  Right?  And it keeps track of things like who you are and information in your profile in the social network, and who your friends are, and all that happy news.

Or you know, even things like a friend web search, right?  Theres a huge amount of data you need to be able to keep track of to be able to web search, right?  So all these things are all about managing data well and so part of this class, right, is youve got a whole bunch experience in terms of building up code, and different kinds of classes, and doing nice things with user interfaces, and the whole deal.  And one of the things that we need to spend a little bit more time on is talking about how do you manage lots of

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
