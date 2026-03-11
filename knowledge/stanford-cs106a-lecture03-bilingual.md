# CS106A Lecture 3 - 中英对照

## 常见错误与程序设计 | Common Errors and Program Design

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Couple quick announcements before we dive into things. There's one handout, which, hopefully, you should have gotten. It will contain the Karel example we did in class last time, the steeple chase, as well as some more examples that we're gonna go over this time.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 在深入内容之前先说几点通知。有一份讲义，你们应该拿到了。包含上次课的Karel例子（steeple chase），还有一些这节课要讲的例子。

---

### 原文

But I encourage you to actually pay attention to what we do in class rather than sort of looking at it on the handout, because one thing that's always true about programs is once you see the solution to a program, it's easy to lull yourself into thinking oh, I could have done that, it seems so easy.

---

### 中文

但我鼓励你们注意课堂上的内容，而不是只看讲义。因为程序的一个特点是：一旦看到解决方案，很容易觉得"哦，我也能做，好像很简单"。

---

### 原文

But when you're actually sitting there staring at sort of a blank page on your monitor, it's a lot harder to generate the program.

---

### 中文

但当你们坐在那里盯着空白的屏幕时，生成程序就难得多了。

---

### 原文

And we'll actually generate a couple of programs together in class today, so I'd encourage you to sort of take part in that that we do in class, and then you'll have the actual listing for the code to take home with you so you don't need to worry about scribbling everything down quickly.

---

### 中文

今天我们会在课堂上一起写几个程序，你们可以参与，然后拿到代码列表带回家，不用急着一股脑记下来。

---

### 原文

Section sign-ups are open, and if you go to CS106A.Stanford.edu/section, you can sign up for a section. The section sign-ups close on Sunday at 5:00 p.m. You need to sign up for a section in addition to enrolling on Access to actually be enrolled in the course — important thing.

---

### 中文

Section报名已开放，去CS106A.Stanford.edu/section报名。周日下午5点截止。除了在Access上报课，还需要报名section——这点很重要。

---

### 原文

One other thing I would encourage you to do is we haven't been picking up the audio on questions that are asked, so one of the things I'd encourage you all to do right now is you'll notice there should be microphones on the fronts or on the backs of the seat in front of you.

---

### 中文

还有一件事，我们之前没怎么录到提问的声音。现在请你们把麦克风从槽里拿出来放在腿上，这样提问时记得用麦克风。

---

### 原文

So with that said, I wanna take a quick poll, because last time you got your first assignment and the download instructions and everything. How many people have already downloaded Eclipse?

---

### 中文

好了，我想做个调查。上次你们拿到了第一份作业和下载说明。多少人已经下载Eclipse了？

---

### 原文

How many people have gotten the first assignment filed that you needed to get?

---

### 中文

多少人拿到了需要的作业文件？

---

### 原文

And how many people have started on the first assignment?

---

### 中文

多少人开始做第一份作业了？

---

### 原文

Wow, I love that. Oh, that just warms the cockles of my heart. How many people are done with the first assignment?

---

### 中文

太棒了！多少人做完第一份作业了？

---

### 原文

So you've still got a week to do it, but that's a good thing to keep in mind.

---

### 中文

还有一周时间，但最好记住这点。

---

### 原文

So a little bit of additional background on Karel before we dive into the real meat of things, okay? One thing you may have noticed is all the Karel code that you've either started writing, if you're already working on assignment number one or all the code that we write in class is all in file that ends with dot Java.

---

### 中文

在深入核心内容之前先补充一些Karel的背景。你们可能注意到了，所有Karel代码都是.java结尾的文件。

---

### 原文

Because in fact, Karel is all implemented in Java. So one of the things you might be wondering is hey, I know a little Java; can I use some Java in conjunction with Karel?

---

### 中文

因为Karel是用Java实现的。你们可能想问：我懂一点Java，能和Karel一起用吗？

---

### 中文

答案是：不能。Karel作业只用课堂上和Karel书里教的结构。

---

### 原文

And the answer is no. For the purpose of the Karel assignments, you should just use the constructs that you've been shown in class and in the Karel reader, just keep it to those constructs.

---

### 原文

So with that said, any questions to start off with before we dive into something new?

---

### 中文

好了，在深入新内容之前有什么问题吗？

---

### 原文

Student: How do you stop the program? Like, I had a problem, it goes up into the corner and just kind of like it says an error message.

---

### 中文

学生：怎么停止程序？我遇到一个问题，它跑到角落里然后报错。

---

### 原文

Instructor: And it kept looping there forever?

---

### 中文

讲师：一直循环停不下来？

---

### 原文

Student: Yeah, and I tried making, like, an empty program called Stop, but that didn't really work.

---

### 中文

学生：对，我试过创建一个空的Stop程序，但没用。

---

### 原文

Instructor: No, just go up to the little icon — or the little thing in the top of the window that allows you to close the window and just close the window. Karel will be okay, he knows how to deal with that.

---

### 中文

讲师：不用，直接关掉窗口就行。Karel会没事的。

---

### 原文

As a matter of fact, that's — I am so glad you asked that question. It's just a wonderful thing, because it actually leads into the first topic that I want to talk about, which is common errors.

---

### 中文

其实我很高兴你问这个问题。因为这正好引出我第一个要讲的话题：常见错误。

---

### 原文

And so there are some common errors that may come up, and these are good things to kind of know about. And one of them is the thing you just ran into.

---

### 中文

有些常见错误会出现，知道这些很好。你遇到的就是其中之一。

---

### 原文

But before we actually talk about that at sort of the level of Karel, I wanna ask you a question: another one of these strange questions. How many people have actually read the instructions on a bottle of shampoo?

---

### 中文

在讲Karel层面的错误之前，我问个奇怪的问题：多少人读过洗发水瓶上的说明？

---

### 原文

A few folks — oh, wow. Man, that's more than — I was, like, you've really gotta get out more often, right?

---

### 中文

没几个人——哇哦。你们真该多出去走走！

---

### 原文

But I'm surprised that many. And what do those instructions say? Rinse, right, that's where you rinse your hair, and then you lather, and then you repeat.

---

### 中文

但这么多人让我惊讶。那些说明写什么？冲洗，然后揉搓，然后重复。

---

### 原文

And if anyone actually followed these instructions, you would still be in the shower now. As a matter of fact, you'd be in the shower for the rest of your life. Why? Because you rinse, you lather, and you repeat, which means you rinse, you later, and you repeat.

---

### 中文

如果有人真按说明做，你现在还在淋浴间。实际上你这辈子都会在淋浴间里。为什么？因为你冲洗、揉搓、重复，意味着你永远循环下去。

---

### 原文

And you just keep doing this, and it's like Karel just taking a shower, right? And he's like you keep telling me to rinse — to rinse, rinse and lather together. Rinse, lather, and repeat, right?

---

### 中文

就像Karel在淋浴一样。冲洗、揉搓、重复。

---

### 原文

And this is what we refer to in program-speak as an infinite loop. Which as you can guess is a loop that keeps going forever.

---

### 中文

这就是我们说的**无限循环**。循环一直执行停不下来。

---

### 原文

And this may come up in your Karel programs. Here is an example of an infinite loop. You might be standing somewhere and you might say while front is clear.

---

### 中文

这可能在你们的Karel程序里出现。无限循环的例子：while frontIsClear。

---

### 原文

Oh, well, if your front is clear, I want you to turn left, because, you know, I have this idea that eventually you'll turn and you'll be facing something and your front won't be clear anymore.

---

### 中文

如果前方无墙，我想让你左转，因为你总会转到前方有墙为止。

---

### 原文

And that might be a great idea to have, but what happens is if here's our friend Karel, happens to be standing in the world and guess what? There's no walls around him.

---

### 中文

这是个很好的想法，但如果Karel站在没有墙的地方呢？

---

### 原文

What does he do? He rinse, lathers, and repeats, right? He just keeps sitting there, turning left on this corner, and his front will never become blocked so he'll never get out of that loop, okay?

---

### 中文

他会一直左转，永远不会前方有墙，停不下来。

---

### 原文

That's one of the places where the syntax of the program is perfectly valid, but in terms of our intention for what we wanted the program to do, it didn't work as intended.

---

### 中文

这是语法完全有效，但意图不对的例子。

---

### 原文

This is the more common thing that you're actually going to need to deal with fixing in your programs as opposed to syntax-type problems.

---

### 中文

这是比语法问题更常见的需要修复的问题。

---

### 原文

So another kind of error that comes up fairly often also has a little affectionate name to it. And this is something that we refer to in programming speak as an off-by-one bug. Or if you take the first letter of that, it becomes an OBOB. And sometimes you'll hear people refer to OBOB, and if you're name is Robert they're not saying, like, oh, Bob. No, that's just referring to the off-by-one bug.

---

### 中文

另一种常见错误叫**off-by-one bug**（差一错误）。首字母是OBOB。

---

### 原文

And what that means is you forgot to do something one more time than you really needed to, even though logically it didn't seem like you needed to.

---

### 中文

意思是 你本该多做一次，但逻辑上你以为不需要。

---

### 原文

So the best way to understand that is with a little concrete example. So let me actually give you a concrete example by going over to the computer.

---

### 中文

最好的理解方式是看具体例子。

---

### 原文

So here's Karel sitting in his world, and one of the things we might wanna do with Karel — whoa — Karel in his world is to say that we actually want Karel to lay down a line of beepers, right? Just whatever row he's in, just lay down a line of beepers till you hit the wall.

---

### 中文

Karel世界里，我们可能想让Karel放一排beepers，直到撞墙。

---

### 原文

Now one way we might be inclined to actually do this if we were to write some code is to say something like hey, I'm gonna, you know, write a new class, I'll call it fill row that extends super Karel. I import all the Karel stuff... So wouldn't it make sense to say while front is clear, right? There's no wall in front of me. Put down a beeper and move to the next corner.

---

### 中文

我们可能这样写：while frontIsClear { putBeeper(); move(); }

---

### 原文

And as long as my front is clear I'll put down another beeper and keep taking another step and doing this over and over, and this seems like — hey, that seems like reasonable code to lay down a line of beepers.

---

### 中文

这看起来合理。

---

### 原文

What happens when I do this? Yeah, so let's actually run it. Let's bring up our buddy Karel. Where'd you go, Karel? Here you are. And run that program.

---

### 中文

运行看看？Karel放beeper，一直放到墙边。

---

### 原文

He moves here, front is no longer clear. Before he puts down the beeper, he says hey, my front isn't clear anymore, I stop. He's off by one because there's one more thing that he needed to do, which was to put down another beeper in this last spot.

---

### 中文

他在墙边停了，但最后一个格子没有放beeper。差一个。

---

### 原文

This is another very common logical error that comes up — you're off by one in terms of what you're thinking.

---

### 中文

这是另一个很常见的逻辑错误：**差一错误**。

---

### 原文

And so lo and behold if we go into the program over here and we look at this comment... it says this is buggy, it's off by one. You need to add a final put beeper.

---

### 中文

需要在循环后加一个putBeeper()。

---

### 原文

And so what we do is we say hey, after you got out of your loop, your front is no longer clear, but you haven't put down a beeper on this corner yet. Put down a beeper, right?

---

### 中文

循环结束后再放一个beeper。

---

### 原文

So any questions about the OBOB or the off-by-one bug? That's another common thing.

---

### 中文

这就是OBOB/差一错误。

---

### 原文

These are just a couple of common things I wanna show you, so, you if they come up in your programs you don't feel like oh, you're out there adrift, all alone. Like, these have been done millions of times by other very qualified programmers. Don't worry, it happens to everyone.

---

### 中文

这是常见的错误，每个程序员都会遇到，别担心。

---

### 原文

All right, so one of the things I just mentioned is this thing called the comment. This thing that's up here in green. What's that all about?

---

### 中文

现在讲**注释**（绿色部分）。

---

### 原文

So as I mentioned to you last time, one of the key software engineering principles is to write programs that are understandable by people, not just by machines.

---

### 中文

软件工程原则之一是写让人能看懂的程序。

---

### 原文

And so what a comment is is a way of being able to put something in your program that another human being reading your program can actually read and understand, and it actually has no impact on the execution of the program at all.

---

### 中文

注释是给人看的，不影响程序执行。

---

### 原文

And so the way the comment works is it starts off with a slash and a star, and now everything you put — it can even span multiple lines — until you put a star and a slash is a comment.

---

### 中文

注释用/* ... */包裹。

---

### 原文

And so what I would encourage you to do as part of good programming style is all of your programs up at the top should have a comment that says what the name of the file is and has a little bit of an explanation about what your program actually does.

---

### 中文

好的编程风格是程序顶部加注释说明。

---

### 原文

There is also shorthand you can do. There is a comment that's just slash, slash, and that just means everything on the remainder of this line is a comment.

---

### 中文

还有简写：//这一行后面是注释。

---

### 原文

So that's actually — and I love it when everyone just, you know, it's like ringers in the audience. You just lead me into the next topic, and that's a perfect example to say hey, let's actually look in, look at a program that we did last time, which was the steeplechase program, now with comments, okay?

---

### 中文

现在看看上次写的steeplechase程序，带注释的版本。

---

### 原文

So up at the top — sometimes you need to click this little plus sign to expand the comment, because Eclipse has a tendency to sort of minimize the comments automatically.

---

### 中文

Eclipse会自动折叠注释，点+号展开。

---

### 原文

Steeplechase, so we have a nice little comment here at the top of our program. Notice this is a Java file. As I mentioned before, it ends with dot Java, because Karel's actually implemented in Java.

---

### 中文

这是Java文件，因为Karel用Java实现。

---

### 原文

But you should use no features of Java other than what is in the Karel book.

---

### 中文

但只能用Karel书里的特性。

---

### 原文

The other thing that's going on here is you'll notice that inside the program we have comments as well. So this method, the run method, it says to run a race that's nine avenues long. We need to forward or jump eight hurdles eight times.

---

### 中文

run方法里注释说明：跑9条街，跳过8个障碍。

---

### 原文

And that makes it explicit to the person, right? If we didn't have that comment, someone would come along and say hey, the race is nine avenues; why are you only iterating this eight times, right?

---

### 中文

有注释别人才懂：为什么是8次不是9次？

---

### 原文

Another thing related to that is what's referred to as pre-conditions and post-conditions. What did you expect to be true before you called a particular method or before a particular method is invoked, and what's going to be true afterwards?

---

### 中文

还有**前置条件**和**后置条件**的概念。

---

### 原文

So our friend Jump Hurdle here — remember Jump Hurdle from last time? We ascend the hurdle, which means we go up, we move to cross over the top of the hurdle, and we descend hurdle to come back down the other side?

---

### 中文

JumpHurdle方法：跳上障碍，跨过去，跳下来。

---

### 原文

Well, what we needed for that to be true for this to actually work right is the precondition is you're facing east at the bottom of a hurdle. Which means the hurdle was right in front of you and you were facing east in front of it.

---

### 中文

**前置条件**：在障碍底部，面向东。

---

### 原文

So you can assume, after this method is done, that you're facing east again and you're at the bottom of the world in the next avenue after the hurdle.

---

### 中文

**后置条件**：完成后面向东，在障碍后的格子。

---

### 原文

So it makes clear, right, because we don't know what-all stuff is going on inside ascend hurdle and descend hurdle, but a programmer now doesn't need to trace through the execution of your program to figure out what's going on.

---

### 中文

这样程序员不用看代码就知道怎么用。

---

### 原文

This tells him what needs to be true before and what needs to be true after, and it helps you with debugging.

---

### 中文

这帮助调试。

---

### 原文

Notice it's also perfectly fine to have very short, like you know, three-line or in some cases even one-line methods is perfectly fine, because it helps — like here's a two-line method over here — it just helps break the program down, okay?

---

### 中文

短的 method 也可以，两三行都行。

---

### 原文

And that's a process we refer to as decomposition. And so what's decomposition all about, right? We need to think of this in sort of more concrete terms that you may understand from your daily life.

---

### 中文

这叫**分解**（decomposition）。

---

### 原文

So besides reading the bottle of shampoo, another thing that we could talk about is what you did this morning. So if I were to say hey, what did you do before you got up for your — or before you went to your first class this morning? How did you get yourself ready this morning? What did you do?

---

### 中文

除了洗发水说明，说说你们早上干嘛了。

---

### 原文

Student: Basically I basically rolled out of bed, and then —

---

### 中文

学生：起床...

---

### 原文

Instructor: All right, so you woke up. Wow, did you even hit the snooze bar at all?

---

### 中文

你按贪睡按钮了吗？

---

### 原文

Student: Twice.

---

### 中文

两次。

---

### 原文

Instructor: Oh, good times. That's always good.

---

### 中文

好样的！

---

### 原文

Student: That's why I set it early.

---

### 中文

所以我设早一点。

---

### 原文

And then what did you do?

---

### 中文

然后干嘛了？

---

### 原文

Student: Okay, and then I brushed my teeth.

---

### 中文

刷牙。

---

### 原文

What else?

---

### 中文

还有什么？

---

### 原文

Student: Go to the bathroom.

---

### 中文

上厕所。

---

### 原文

Student: Clothes, clothes.

---

### 中文

穿衣服。

---

### 原文

And then presumably you probably went out of your room or ate breakfast or — did you get up for breakfast?

---

### 中文

吃早餐了吗？

---

### 原文

Student: No.

---

### 中文

没有。

---

### 中文

大学生都不吃早餐。

---

### 原文

So here's, you know, a standard set of things that we might think about doing. Now it turns out this is a very good list of things that you might want to consider doing. Good hygiene for the morning.

---

### 中文

这是一个标准的早晨流程。

---

### 原文

But in fact, when you think about something like brushing your teeth, brushing your teeth — we all understand what brushing your teeth means.

---

### 中文

刷牙都知道什么意思。

---

### 原文

But if there's someone, like when I, you know, try to get my 1.5-year-old son to brush his teeth, I say hey, William, you need to brush your teeth, he has no idea what I'm talking about.

---

### 中文

但我1岁半的儿子不知道刷牙是什么。

---

### 原文

Because brushing teeth for him involves getting the toothbrush — brush — putting toothpaste on it, and sort of moving it on your teeth, right?

---

### 中文

对他来说，刷牙包括拿牙刷、挤牙膏、刷牙。

---

### 原文

So there's a level at which I need to break this down.

---

### 中文

需要分解。

---

### 原文

And so what happens is we start with a high-level description, and then each one of those steps in the high-level description we break down. And we keep breaking it down until we get to a level of detail, which is sufficient for us to be able to understand minutely.

---

### 中文

从高层描述开始，一层层分解，直到足够细。

---

### 原文

Or if we're doing this on the computer we get to a level of detail at which the computer understands it directly.

---

### 中文

在电脑上要分解到计算机能直接理解的程度。

---

### 原文

What that means is we eventually get to a level of detail where it turns into things like put beeper or move or while something is true, right? So when we get to that level which we call primitives, that's when this process eventually stops.

---

### 中文

最终分解到putBeeper、move、while这些基本指令。

---

### 原文

But this is essentially a process that's called stepwise refinement.

---

### 中文

这叫**逐步求精**（stepwise refinement）。

---

### 原文

Because what we're doing at each step in the process is we're coming up with some steps, and if those steps are not the primitives that we understand we need to refine them into more steps and refine them into more steps until we eventually get to the primitives, okay?

---

### 中文

每步细化，直到变成基本指令。

---

### 原文

So we start at the high level and we break things down. And the notion of breaking things down into their sub-pieces is something that we refer to as decomposition. Decomposition. Which just means taking something big and breaking it down into smaller pieces, which is something you should do with your program. You wanna break them down into smaller pieces, okay?

---

### 中文

**分解**就是化大为小。

---

### 原文

And this whole process, the whole process itself is something we refer to as top-down design. And you'll hear this phrase referred to a lot, and what top-down design is is you start at the highest level, the top, and you go down from there.

---

### 中文

这整个过程叫**自顶向下设计**。

---

### 原文

And that's to be contrasted with something that's referred to as bottom-up design. And what bottom-up design says is hey, I need to go do something in the world. Well, let me start at the primitives. I need to make Karel, you know, go to the end of the wall and put down beepers. What's the first thing I need to do? I need to put a beeper, and then I need to move.

---

### 中文

还有**自底向上设计**：从基本指令开始。

---

### 原文

And it starts with the low-level stuff and this is actually the place most programmers, when they start out, this is what they begin doing is bottom-up design.

---

### 中文

初学者通常用自底向上。

---

*(后续内容继续...)*
