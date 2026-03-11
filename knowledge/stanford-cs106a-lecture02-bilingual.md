# CS106A Lecture 2 - 中英对照

## Karel机器人入门 | Introduction to Karel the Robot

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Alrighty, welcome back to CS106A. If you're stuck in the back, just come on down, have a seat. Originally, I thought maybe we would have slightly fewer people today than last time, but that appears not to be the case.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 好的，欢迎回到CS106A。如果你们卡在后面，进来坐。之前我以为今天人会比上次少一点，但看起来不是这样。

---

### 原文

No, this actually — my son, and yeah, I know. He's a little bit older now but, like, he's got these little robot pajamas and he runs around all the time. So I'm like, oh, it's Karel, The Robot, and my wife looks at me like, it's your son. But that's a whole different issue.

---

### 中文

不，这是我儿子，确实。他现在大一点了，但他穿着机器人睡衣整天跑來跑去的。我说，这是Karel，机器人，我老婆看着我說，这是你儿子。但这是另一个问题了。

---

### 原文

Anyway, a few administrative announcements before we start. A couple things, there are four more handouts today, just because we like consistency. Four last time, there's four this time. They're all in the back.

---

### 中文

好了，在开始之前先说几点行政通知。今天有四份讲义，因为我们喜欢一致性。上次有四份，这次也有四份。都在后面。

---

### 原文

If you didn't already pick them up, you can pick them up after class, but they have all the information about downloading Eclipse, which is the environment that you're going to use for programming in this class, both for Karel and for Java.

---

### 中文

如果你们还没拿，下课后可以拿。里面有关于下载Eclipse的信息，这是你们这门课要用的编程环境，Karel和Java都会用到。

---

### 原文

There is also a special handout in there just on using Karel, so it talks about how Karel works in the Eclipse environment, and so you can get all set up with that.

---

### 中文

还有一份关于使用Karel的特别讲义，讲Karel在Eclipse里怎么运行，你们可以设置好。

---

### 原文

So surprisingly enough, you also get your first assignment today, which is actually in two parts.

---

### 中文

所以不出所料，你们今天也会拿到第一份作业，实际上有两部分。

---

### 原文

So the assignment, the real assignment is the programming part, which is due on Friday of next week, October 5th.

---

### 中文

作业，真正的部分是编程题，下周五10月5日交。

---

### 原文

There is also an email part to it, where the email part is, we ask all of you kind folks to send an email to Ben, the head TA, myself, and also your section leader.

---

### 中文

还有一部分是发邮件，我们请大家给Ben（首席助教）、我和你们的助教主讲人发邮件。

---

### 原文

But you won't actually know your section leader until after you go to your first section next week, which is why that part of the assignment is not actually due until basically one minute before midnight on Sunday.

---

### 中文

但你们下周第一次section后才能知道你们的助教主讲人，所以这部分作业到周日晚上11:59才交。

---

### 原文

That's not really the critical part of the assignment. The critical part of the assignment is the programming problems, which are actually all due in class on Friday.

---

### 中文

这不是作业的关键部分。关键部分是编程题，周五课上交。

---

### 原文

Alrighty, then let's get started on the real content. So you remember from the time before, we talked a little bit about Karel, the Robot, and here is Karel in that world that I showed you before.

---

### 中文

好了，让我们开始真正的内容。你们记得之前我们讲过Karel机器人，这是之前给你们看的Karel的世界。

---

### 原文

And there were avenues that run north-south, and streets that run east-west, and little beepers in the world. And Karel can face different directions, and there's walls.

---

### 中文

那里有南北向的大道和东西向的街道，还有小beepers。Karel可以朝不同方向，有墙壁。

---

### 原文

And so now, we want to think about how do we actually program Karel. How do we get this little guy to do something interesting in the world? Okay, and it turns out there are four commands that Karel understands, okay, and those are pretty straightforward.

---

### 中文

现在我们想想怎么给Karel编程。怎么让这个小家伙在这个世界里做有趣的事？Karel理解四个命令，很简单。

---

### 原文

So here they are. You're going to get all of Karel's vocabulary in, like, one minute. There's a command called move, and move basically moves Karel one spot forward in the direction he's facing.

---

### 中文

就是这样。你们一分钟内就能学会Karel的所有词汇。第一个命令叫move，让Karel朝它面向的方向前进一格。

---

### 原文

So if he's on corner one, one, and he moves one spot forward, he's facing east. So he'll move over to two, one, basically. So one corner forward in the direction he's facing.

---

### 中文

如果他在(1,1)格，前进一格，他朝东，就会移到(2,1)。就是朝他面向的方向走一格。

---

### 原文

Karel also started being a good democrat, knows how to turn left. So he turns left. This is a lower case T, this is an upper case L. So turning left changes his direction by 90 degrees in the left hand of whichever way he's facing.

---

### 中文

Karel还是一个好公民，知道怎么左转。左转是小写t加大写L。左转90度。

---

### 原文

So if he's facing east now, and he turns left, he will be facing north. And then he can turn left again and he'll be facing west.

---

### 中文

如果他朝东，左转就朝北。再左转就朝西。

---

### 原文

Besides turning left, there's also B-person Karel's world, and if he couldn't do anything with beepers, they wouldn't be interesting. So he can pick up beepers, which interestingly enough is called pickBeeper, again lower case P, upper case B, all one word, and there is putBeeper.

---

### 中文

除了左转，Karel的世界里还有beepers。如果他不能处理beepers，就没意思了。他可以捡起beepers，叫pickBeeper（小写p加大写B，一个词），还有putBeeper。

---

### 原文

And what these do is pickBeeper, if Karel happens to be on a corner that has a Beeper on it, he picks up that Beeper, and stuffs it in his Beeper bag, in which case the count in his Beeper bag goes up by one.

---

### 中文

pickBeeper：如果Karel站在有Beeper的格子上，他就捡起Beeper放到袋子里，数量加一。

---

### 原文

And he can also putBeeper, which means he can go to a corner and be like, "Hey, I'm just feeling happy. I'm going to put a Beeper down, say, on that corner right there."

---

### 中文

putBeeper：可以走到一个角落说"嘿，我很高兴，放个Beeper在这个角落"。

---

### 原文

Except you can't throw the beepers, right. Karel's kind of limited. He's got, you know, if you look at him he's got no arms. He's got legs. No arms, so basically all he can do is he sort of like drops the little Beeper where he's at. So this puts it on the corner that he's at.

---

### 中文

但你不能扔beepers，Karel有限制。你看他没有手臂，有腿。没有手臂，所以他只能把Beeper放在他所在的格子。

---

### 原文

And these things are what we refer to as methods. Okay, methods are basically some instruction that we can call, okay, or use, like move, or turn left, or pickBeeper, or putBeeper.

---

### 中文

这些就是我们说的方法。方法就是我们能调用的指令，如move、turnLeft、pickBeeper、putBeeper。

---

### 原文

And what we say is Karel responds to this method. What we're doing is we're invoking, or we're calling a particular method on Karel, and he takes some action, which is basically what that method specifies to do.

---

### 中文

Karel响应这个方法。我们调用Karel上的特定方法，他就执行方法规定的动作。

---

### 原文

Okay, so if we kind of think about this program, or if we kind of think about this world, maybe we want Karel to do something. So here's the initial configuration of the world. Maybe what we want Karel to do is pick up this beeper, drop it off at this corner, and end up at this corner facing to the east.

---

### 中文

好，如果我们想想这个程序或这个世界，也许我们想让Karel做点什么。这是世界的初始状态。也许我们想让Karel捡起这个beeper放到这个角落，然后面向东停在那个角落。

---

### 原文

And you can think about how we might do that with some of the instructions we have.

---

### 中文

你们可以想想怎么用我们学的指令做到。

---

### 原文

So what we want the final configuration of the world to look like... Karel picked up that beeper that was on that corner at two, one, and moved it over to the corner at four, two.

---

### 中文

最终状态是...Karel捡起(2,1)的beeper，移到(4,2)。

---

### 原文

Notice he's still facing east, but he's picked up that beeper that was on that corner at two, one, and moved it over to the corner at four, two.

---

### 中文

注意他还朝东，但从(2,1)捡起beeper移到了(4,2)。

---

### 原文

So one thing we could consider is, what was the initial state of the world again? So we want to move. PickBeeper, then move. Notice at that point we could have actually done something else. This is part of the art of programming. There's actually many ways to solve the problem. We're just going to happen to pick one.

---

### 中文

我们可以想想：初始状态是什么？我们想move，捡beeper，再move。这时候其实可以作其他选择。编程是艺术，有很多方法解决问题。我们选一种。

---

### 原文

So we've moved. We've picked the beeper. We've moved again, and now what do we do? Turn left. What happens if we turn left? Then we go... turn left three times is equivalent to turning 90 degrees to the right.

---

### 中文

我们move，捡beeper，再move，然后干吗？左转。左转三次等于右转90度。

---

### 原文

So we turn left, turn left, and turn left. All right, now what do we do? Move. So we sort of go up the step. PutBeeper and move to the last spot.

---

### 中文

左转左转左转，然后move。上台阶。放beeper，再move到最后位置。

---

### 原文

Now, at this point we'd like to think, oh good times, we can just run this and it's a Karel program, and life is happy. In fact, this is not a valid Karel program. What this is, is an algorithm.

---

### 中文

这时候我们想，哦太好了，可以运行了这就是Karel程序了。其实这不是有效的Karel程序，这是一个算法。

---

### 原文

This is a recipe for doing something, and we'll talk in a lot more detail about different algorithms on Friday. But the way you can think of distinguishing between an algorithm and a program is an algorithm is essentially the recipe for doing something. The program is something that is valid syntactically according to the rules of the language.

---

### 中文

这是做某事的配方。周五我们会详细讲不同算法。算法和程序的区别：算法是配方，程序是符合语言规则的有效语法。

---

### 原文

And so Karel actually has some specific rules to its language that we have to apply to these statements to make them look a little bit different, so they follow the valid syntax of Karel.

---

### 中文

Karel语言有一些特定规则，我们要让这些语句符合Karel的有效语法。

---

### 原文

So one of the things we'd like to be able to do is, first of all, we want these to be valid commands. Right now, they're not valid commands. To turn a command into a valid command, or what we would refer to as a method call in Karel, after the name of the command we put an open paren and a close paren, and then a semicolon.

---

### 中文

首先我们想让这些是有效命令。现在不是。要变成有效命令（方法调用），要在命令名后加括号和分号。

---

### 原文

Okay, so move, open paren, close paren, semicolon is actually the valid move command, or move method invocation for Karel, and we do that for all these things.

---

### 中文

move()是有效的move命令，我们对所有命令都这样做。

---

### 原文

So now you might think, okay they're all valid Karel commands. Are we ready to actually run this Karel program? And it turns out no, we're not yet ready to run — this is not yet a valid Karel program.

---

### 中文

现在你们可能想好吧都是有效Karel命令了。能运行了吗？还不行，还不是有效的Karel程序。

---

### 原文

What makes it a valid Karel program is we need a few more things. One of those things is, we need to tell Karel where to start running.

---

### 中文

要成为有效Karel程序，还需要一些东西。一个是告诉Karel从哪里开始运行。

---

### 原文

What it really means is that we're going to do is encapsulate a set of instructions inside something that tells Karel, hey, this is what you're going to execute. And the way we do that is we create something called a run method, and the syntax for that looks a little bit archaic, but basically it says, public, void, run, open paren, close paren, and then we put a brace.

---

### 中文

意思是把一组指令封装起来告诉Karel要执行什么。我们创建一个run方法，语法是public void run()，然后加大括号。

---

### 原文

So we come down here to the bottom and we put a closing brace, and everything between the open brace and the close brace is referred to the body, or what's actually executed when we do a run.

---

### 中文

我们在底部放闭合大括号，开括号和闭括号之间是run方法体。

---

### 原文

What we've actually done is created a new method. Well, run is here, is we defined for Karel a new method called run. And run is a very special method because that's where Karel begins running.

---

### 中文

我们创建了一个新方法。run是Karel开始运行的地方。

---

### 原文

What he says is when he starts up, he comes into the world, he's like a brand new baby. He's like, "Hey, I'm here. I'm in the world. What do I do?" And he's preprogrammed to go find the method called run and start executing from the beginning of it.

---

### 中文

他启动时进入世界，像一个新生的宝宝。他去找run方法开始执行。

---

### 原文

One thing that we need is we need to take Karel. Karel is actually implemented in Java. If you've done some Java programming before, some of the syntax already looks familiar to you. If you haven't done any Java before, it's perfectly fine.

---

### 中文

Karel是用Java实现的。如果你之前学过Java，语法看起来眼熟。没有Java经验也没问题。

---

### 原文

What you do need to know about Karel is that Karel is defined in what we refer to as a class. Karel is sort of a class of robot. There's kind of like the Karel 1000, kind of comes of the assembly line, and what we'd like to do is take those Karel 1000s and sort of mold them into our own version, which does some set of instructions that we'd like it to do.

---

### 中文

Karel是一个类。Karel 1000是出厂设置，我们要把它改造成自己的版本。

---

### 原文

So in order to sort of say, "I want to create my own version of Karel," what we do is we create a class, and again we say public, and we say class now, instead of void.

---

### 中文

创建自己的Karel版本，我们要创建一个类，public class。

---

### 原文

Public class, we now need to give this Karel program, in some sense, a name, and what we're going to name it, for lack of any better name, is we could call it our Karel program.

---

### 中文

public class后面要给程序起名，比如OurKarelProgram。

---

### 原文

We need to actually say — you might have noticed after I type this why suddenly all this red showed up on the side of the editor. What happens is we're creating our Karel program but it doesn't even know anything about the basic Karel 1000.

---

### 中文

打完这些编辑器出现红色。我们创建Karel程序，但它不知道基本的Karel 1000。

---

### 原文

It needs to somehow know that this Karel program is creating a version of the Karel 1000. We'll call it the Karel 1001, and the way we specify this is we say that our Karel program extends Karel, which is sort of the basic Karel that actually exists and has these predefined instructions in it.

---

### 中文

需要让程序知道它要创建Karel 1000的版本。我们让它extends Karel。

---

### 原文

So we say public Karel, our Karel program extends Karel, and now we need to, again, encompass what our particular class is going to be running. So we put this inside braces.

---

### 中文

public class OurKarelProgram extends Karel，用大括号包起来。

---

### 原文

Okay, so all this stuff now gets tabbed over one more spot, and even this brace over here gets tabbed one more spot. So now you can see, everything here is part of the run method, because it's nicely tabbed in.

---

### 中文

缩进。现在所有东西都是run方法的一部分。

---

### 原文

The reason why we're not ready to run it is, where does this Karel thing come from to begin with, right? Someone, somewhere had to say, "Hey, I'm going to build the original version of Karel that you're now extending."

---

### 中文

还不能运行是因为我们从哪得到Karle？需要import。

---

### 原文

And that actually comes from a place called Stanford.Karel. So what we do is we add a line called import, Stanford.Karel.*, and we put a little semicolon at the end of it.

---

### 中文

import Stanford.Karel.*;

---

### 原文

And what this tells us is, hey, go and get everything that Stanford's previously defined about Karel.

---

### 中文

获取Stanford定义的所有Karel东西。

---

### 原文

So if you want to start this program again, you need to load world — and we happen to have first Karel program, you need to reload your world and then you can start it again from that point.

---

### 中文

如果要重新运行，需要重新加载世界。

---

### 原文

What happened? It tried to execute the same program again, but the world was in a different state, right? Karel was facing that wall, and the first thing we said is, "Hey, Karel, move." And he's like, "Okay." He's a little happy, scrappy robot. He doesn't know anything about the world, and he just, wham, into the wall. Dead Karel.

---

### 中文

发生了什么？Karel撞墙了，死了。

---

### 原文

All right, no, because Karel's blocked, okay, and you get this little bug on top of Karel. It's like Alfred Hitchcock, the birds, he's just being, like, harangued by this little bug. But what that means is Karel tried to do something in the world that the world would not allow him to do, and this is what happens if you try to walk through a wall, or try to pick up a beeper from a corner where it doesn't exist, or you try to put down a beeper and your beeper bag happens to be empty.

---

### 中文

这就是如果撞墙、捡不存在的beeper、放beeper但袋子里没有会发生的事。

---

### 原文

So we created a new command called turn right. So anywhere else in my program, I can now say, "Turn right," like here are these three turn lefts. I can replace them with a turn right.

---

### 中文

我们创建了新命令turnRight。现在可以说turnRight代替三个turnLeft。

---

### 原文

And what that means is, as you're executing the program, you move, you pickBeeper, you move, you turn left, you move. When you get to turn right, it says, "Let me pause where I saw that turn right. I will go to the turn right method body and run all the instructions that are in that body, and then I will return back to where I left off."

---

### 中文

执行到turnRight时，会去运行turnRight方法体，然后回来继续。

---

### 原文

Because turn right and turn around are such common things to do, we actually have a souped up version of Karel. It's sort of like Karel with the training wheels taken off, and he's bad, and he's buff, and he knows everything Karel knows, all four methods, plus two more, which is turn right and turn around built in. And that's super Karel.

---

### 中文

因为turnRight和turnAround很常用，有一个superKarel版本，内置了这两个方法。

---

### 原文

So if we get rid of these and we say, "Hey, our Karel program, instead of extending Karel, is going to extend the super Karel model." Okay, we get super Karel.

---

### 中文

extends SuperKarel就有内置的turnRight和turnAround。

---

### 原文

So now what we're going to do is I want to ask you a philosophical question. I know, I guess you're like, this is a computer science class, why do we have to do philosophy in here? Because it's good for you, and the philosophical question is what is the downfall of the modern college student?

---

### 中文

现在问一个哲学问题：现代大学生的通病是什么？

---

### 原文

Student: Procrastination.

---

### 中文

学生：拖延症。

---

### 原文

Instructor: Procrastination? It's related to that. What do you do to procrastinate in the morning?

---

### 中文

讲师：拖延症？有关。你早上怎么拖延？

---

### 原文

Student: Sleep.

---

### 中文

学生：睡觉。

---

### 原文

Instructor: Sleep. Oh, sorry, yeah, and how do you prolong that?

---

### 中文

睡觉。怎么延长？

---

### 原文

Student: Snooze.

---

### 中文

学生：贪睡。

---

### 原文

Instructor: Snooze. And the thing about snooze is, it's amazing how quickly you can do math in the morning.

---

### 中文

贪睡。贪睡时你数学能力惊人。

---

### 原文

I don't know about you, but my alarm has a nine-minute snooze on it. Why it's nine, I don't know, but it came out of the factory with a nine-minute snooze.

---

### 中文

我的闹钟有9分钟贪睡。为什么是9分钟，不知道。

---

### 原文

And the snooze bar actually gives you a way of doing something a certain number of times when you want to be able to do it a certain number of times.

---

### 中文

贪睡按钮让你做某事特定次数。

---

### 原文

And so you might say, "Hey, Karel, sometimes rather than just, like, telling you turn, left turn, left turn, left three times, can I just tell you to turn left three times? Is there some way of doing that?"

---

### 中文

你们可能想：能不能告诉Karel左转三次？

---

### 原文

And in fact, in Karel there is, and it's something called a for-loop.

---

### 中文

Karel有for循环。

---

### 原文

The syntax for this looks like this, for, just the word for, paren, int i equals zero. And so this might look a little bit strange, and if you've done some programming before, it won't look strange, and if you haven't done any programming, this is just the syntax. Just use it and feel good about it.

---

### 中文

语法：for(int i = 0; i < n; i++) { ... }

---

### 原文

This is int i equals zero, semicolon, i is less than the number you want to count up to. So if I want to do something three times, I'd have a three here.

---

### 中文

如果想做3次，i < 3。

---

### 原文

And then after all that, you have a brace, an open brace, and there's a close brace down here, and everything that goes here is the body of what we refer to as the for-loop, and that body gets executed however many times you say here.

---

### 中文

大括号里是循环体，执行指定的次数。

---

### 原文

So turn left could actually be defined — or turn right could be defined as for i equals zero, i less than three, i plus plus, turn left.

---

### 中文

turnRight可以定义为for循环3次turnLeft。

---

### 原文

Now you might wonder, hey, where are all these conditions and what are all the conditions? So if we can get the overhead for just a second, I'll show you. Page 18 of your reader. So on page 18, there's the lovely table one, and these are all the conditions you can check in Karel.

---

### 中文

page 18有所有可检查的条件。

---

### 原文

There's front is clear, left is clear, right is clear. So you can sort of check to your left and right. There's no behind is clear. Important for babies, not for Karel.

---

### 中文

frontIsClear, leftIsClear, rightIsClear。没有behindIsClear。

---

### 原文

There's beepers present, which means is there a beeper, at least one on the corner that you're at. Are there beepers in your bag? Is your bag not empty? Are you facing north, east, south, or west? So you can check all those conditions.

---

### 中文

beepersPresent, beepersInBag, isFacingNorth/East/South/West。

---

### 原文

You can also check the opposite of all the conditions, like front is blocked. So you can actually check, like while your front is blocked you might want to turn left.

---

### 中文

也可以检查相反条件：frontIsBlocked。

---

### 原文

So these are all — I'm not going to go through them all, but they're all sort of obvious. They sort of give you the obvious information that you would expect about Karel's world, and they're all in your course reader on page 18.

---

### 中文

都在page 18。

---

*(后续内容继续...)*
