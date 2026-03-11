# CS106A Lecture 4 - 中英对照

## Java世界与计算机历史 | Java World and Computing History

---

### 原文 (English)

**Instructor (Mehran Sahami)**: So welcome back. Now we're officially started with the class. I hope you had a good weekend.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 欢迎回来。课程正式开始了。希望你们周末过得好。

---

### 原文

So a couple of quick announcements: There's one handout, which is your section handout for this week. Make sure you get that.

---

### 中文

几点通知：本周有section讲义，一定要拿。

---

### 原文

What I'll do every week that we have a section, is that week, you'll get a handout on Monday, which is a problem that you're going to go over in section.

---

### 中文

每周有section的那周，周一会拿到讲义，是你们section要讨论的题目。

---

### 原文

This gives you a chance to think about it before section. It's not required that you do it. It's not extra homework; it's just something and if you want to read through it to get familiar with what you want to do with section or possibly do it yourself if you want more practice to be prepared for section, you can do that and then you'll go to section; you'll cover the problem and actually in section, you'll get solutions to the problem, as well, so you'll get examples of code for all the section problems.

---

### 中文

让你们在section前先思考。不要求做。不是额外作业。如果你想熟悉或练习，可以做。然后section会讲这道题和解答。

---

### 原文

Section assignments — hopefully you should have signed up. The deadline for signing up was Sunday at 5:00 p.m. Section assignments will be mailed out to you tomorrow night so you'll know which section you've been assigned to and you can go to sections this week.

---

### 中文

Section报名截止时间是周日5点。明晚你们会收到邮件知道自己被分到哪个section。

---

### 原文

So let's go ahead and get started with the actual content. And so today is the day where we make a little bit of a transition. It's like one of our transition points in life. It's kind of like coming to college.

---

### 中文

好了开始今天的内容。今天是一个过渡的日子，就像人生中上大学的转变。

---

### 原文

And the transition point we make is you now come into the Java world, and you're like, "But I'm still doing Karel." Yeah, in lectures, we're going to start to wave bye bye to Karel and Karel's like, "Yeah, I'll be there in your dreams when you're actually programming, right."

---

### 中文

我们要从Karel过渡到Java了。你们会说"我还在用Karel呢"。我们会开始和Karel说再见。

---

### 原文

So Karel's not really gone until you're done with the Assignment No. 1. But now, we sort of graduate into the world of Java and you'll actually see that a lot of things that exists in Karel's world will come back because we give them to in a gentle form in Karel's world and then the Java world, they come full steam.

---

### 中文

Karel要到作业1做完才真正结束。现在我们要进入Java世界。Karel世界里的很多东西会以更完整的形式回来。

---

### 原文

So before we dive into that, I want you to get a little notion of the history of computing. Okay, and we'll go over this very briefly, but computing actually has a very long history and it dates back about 4,000 years, okay.

---

### 中文

在深入之前，我想让你们了解一下计算机历史。计算机历史很长，可以追溯到4000年前。

---

### 原文

So roughly 4,000 years ago, the first one we think of is computing device was made available, but then you want to know what that was? Advocates.

---

### 中文

4000年前第一个计算设备出现了。是算盘。

---

### 原文

The first computing device allowed you to do some fairly rudimentary arithmetic on it, but it actually was something that allowed people to compute a lot faster than they could by keeping track of stuff in their head.

---

### 中文

算盘让人能比心算更快做算术。

---

### 原文

The real sort of advances in what we think of as computing actually came around in the 1800s. That was someone by the name Charles Babbage. Anyone heard of Charles Babbage, by the way, a just quick show of hands. We can just call him Chuck.

---

### 中文

计算的真正发展在19世纪。查尔斯·巴贝奇。有人知道他吗？可以叫他Chuck。

---

### 原文

He was actually a very well learned and well-known person in his day. He had the Lucasian chair, which is the same chair at university that actually Steven Hawking has now that Sir Isaac Newton had at one point.

---

### 中文

他是当时很有名的人。有卢卡斯教授席位——就是霍金现在坐的那个位置，牛顿也曾坐过。

---

### 原文

So, pretty smart dude, and he came up with this notion of something called the Difference Engine, which is a way of being able to automatically... compute tables.

---

### 中文

他提出了差分机的概念，自动计算表格。

---

### 原文

And in those days, right, they didn't have silicon. Well, they had silicon, but it was in the form of sand, and they didn't have computers in the way we think of computers, so he wanted to build a mechanical device like with real, actual, you know, mechanics and pieces of woods that's been around, and in his time, he thought is would be powered by steam, right, because this is sort of pre thinking about electronic computers that would do automated calculation.

---

### 中文

那时候没有硅（只有沙子），没有计算机。他想造一个机械装置，用蒸汽驱动。

---

### 原文

And he designed something called the Difference Engine and then he designed something called the Analytic Engine, which was supposed to be even more powerful, and interestingly enough neither one of them was actually built during his lifetime.

---

### 中文

他设计了差分机和分析机。分析机更强大。但有趣的是，他生前都没能造出来。

---

### 原文

It turns out that years later, the difference engine was actually built from a bunch of wheels and rotors and stuff and now the things, you know, that he would have liked to think of as the Analytic Engine is actually these puppies.

---

### 中文

多年后差分机被造出来了。分析机的概念就是现在电脑的原型。

---

### 原文

It actually turned in the 1800s; he had a lot of the same ideas that are in our laptops or in our computers today strangely enough.

---

### 中文

19世纪他就有和今天笔记本一样的想法了。

---

### 原文

But, so that's kind of where our computing we think of the notion of computing is really coming from, and it turns out the first programmer was a woman by the name of Ada Byron, actually Augusta Ada Byron and if the Byron looks familiar, too, is because she was the daughter of Lord Byron, the English poet and she was actually very taken by the designs of Charles Babbage's machines and actually wrote programs.

---

### 中文

第一个程序员是艾达·拜伦——拜伦勋爵的女儿。她为巴贝奇的机器写了程序。

---

### 原文

And she actually devised various programs for Charles Babbage's Analytical Engine.

---

### 中文

她为分析机设计了各种程序。

---

### 原文

And you might be sitting there and you might think, "But Marion, you've just told me that the Analytical Engine was never actually built in their lifetime, so what's she doing writing programs for a computer that doesn't exist," and that's actually something that happens today. People write programs for computers that don't exist and you might wonder why.

---

### 中文

你们可能想：分析机没造出来，她写什么程序？这就像今天为不存在的计算机写程序一样。

---

### 原文

Well, guess what, if the next generation of computers is going to come out while it's still being designed before it's actually manufactured and built, someone needs to figure out what kind of programs you want to run on that machine, so there are actually programmers today who actually write programs for machines that aren't built.

---

### 中文

下一代计算机还在设计时就需要人写程序。

---

### 原文

But as a result, Ada Byron is in some sense, the first programmer, right, because she was actually writing programs for in some sense, a general purpose computational device over 100 years ago, which is kind of an astounding thing if you think about it.

---

### 中文

所以艾达·拜伦是世界上第一个程序员，100多年前为通用计算机写程序。

---

### 原文

Now it turns out computing actually got its first real, you know, what we think more closely of as computing devices in the 1930s. I should put 19 here just so we're clear — 1930s and 40s, they were sort of the first prototypes of electro mechanical computers that were actually built at the time.

---

### 中文

计算机在1930-40年代真正出现，是电动机械计算机的原型。

---

### 原文

There was a computer that was built at Iowa State by Atanasoff and Berry.

---

### 中文

爱荷华州的Atanasoff和Berry造了计算机。

---

### 原文

Started sort of in this era with sort of prototypes and then the one machine you may have actually heard of by 1946, there was a machine called ENIAC, which was actually built by Elkhart and McCauley at U Penn which was standard for, if I can remember this, for electronic, numerical integrator and calculator.

---

### 中文

1946年ENIAC出现了——电子数值积分计算机。

---

### 原文

And basically with one of these big things, you know, sat in a big warehouse, a few tons, but it actually did computational, you know, the kinds of things we would think of as computation and it was really in some sense the first large-scale electro magnetic computer that we think about.

---

### 中文

ENIAC占据一个大仓库，几吨重，是第一台大型电子计算机。

---

### 原文

And then really it was in 1971, that the first microprocessor came around, so we come to fairly modern time, right, so it's not all that long ago, like we're talking 36 years, the microprocessors have actually been around.

---

### 中文

1971年第一个微处理器出现。才36年。

---

### 原文

And so the first microprocessor and one of the folks who was on that team who built the first microprocessor, Ted Hawk, is actually Stanford alum, interestingly enough, it was built at Intel. The Intel 4004 was the name of that microprocessor.

---

### 中文

第一个微处理器是Intel 4004。团队里的Ted Hawk是斯坦福校友。

---

### 原文

And at the time, no one actually thought that having a single chip microprocessor was going to be that interesting.

---

### 中文

当时没人觉得单芯片微处理器会有多重要。

---

### 原文

And as you can imagine in the last 35 years or so, there's just been an astounding amount of development in computing and computer science, right, so really this field is like hundreds or thousands years old, if you think about it, but really it's kind of in your lifetime that all the interesting stuff is really happening, which is also why it's exciting to be alive now and be a computer scientist because you're in this acceleration phase, right.

---

### 中文

过去35年计算机科学飞速发展。这个领域可以说上千年历史，但真正有趣的事发生在你们这个时代。

---

### 原文

Think about what's going to happen, like all the stuff that happened in the last 36 years, you're gonna be around to see the next 36 years and you're gonna be doing the next 36 years, so that's just an exciting thing that I think about.

---

### 中文

想想未来36年会发生什么，很激动人心。

---

### 原文

But another thing that comes up when you think about this, what is computer science, right, like why do we — we've been talking about Karel programming and a lot of this class we're gonna learn about software development and Java programming and so a lot of people tend to equate computer science with programming and they think, "Well, why isn't a major just called, you know, computer programming and why is there really a science to it in some sense."

---

### 中文

另一个问题：什么是计算机科学？很多人把计算机科学等同于编程。为什么它是一门"科学"？

---

### 原文

That's something that people actually would use to debate. They don't really debate it so much anymore. Is there a real science to computing or is it just programming and in fact, the difference between the two is that computer science or CS as we'll just affectionately refer to it, really is the science or in some sense, the study of problem solving with computers, and you don't need to write his all down; it's just for your edification, with computers or I should say, computational devices.

---

### 中文

计算机科学是研究用计算机解决问题，不只是编程。

---

### 原文

Computational — I'll even say methods because some people actually look at, you know, theoretically what's possible without even necessarily thinking that it's real life in hardware, right.

---

### 中文

有些人研究理论上可能的事，不一定考虑硬件。

---

### 原文

Turns out it actually surprises people there are some functions that you can prove are not computable. I'm like, "Really, you can?" Yeah, and it's good to know about them before you go and try to write a program to actually compute them because in theory they're not computable and you can prove that.

---

### 中文

有些函数被证明是不可计算的。上CS103或CS154会学到。

---

### 原文

But that's really what the science is, is thinking about problem-solving and the approaches to problem-solving, how you analyze how efficient a solution is to a problem, how solvable it actually is, the different approaches you take to it.

---

### 中文

科学是研究问题解决的方法、效率、可解性。

---

### 原文

So, notice the word programming doesn't show up here. Programming is an artifact. It's something we do to realize that particular problem-solving technique in a computer or some computational method. It's just something we do as part of the process, right. It's not what the whole thing is really about.

---

### 中文

编程不是核心，只是一种实现手段。

---

### 原文

In some sense, there is actually this famous quote that computer science is just as much about programming as astronomy is about building telescopes. Right, astronomy is about far more than building telescopes. It's really sort of a science of celestial bodies. Telescopes is the mechanism by which you actually look at them.

---

### 中文

名言：计算机科学和编程的关系，就像天文学和造望远镜的关系。望远镜是工具，天文学是研究天体。

---

### 原文

All right, so with that's kind of the quick tour of a couple hundred years of computer science history, it turns out when we get into modern day, when we actually think about computing, what does a computer really understand and what are the programs that you write on it and how do they turn into something that the computer understands.

---

### 中文

好了，快速过完计算机历史。现在说现代计算机理解什么。

---

### 原文

So it turns out that the computer actually understands zeros and ones. And so we like to think of that as binary, right. Binary is just a number system that only has zeros and ones. It's base two numbers basically and that's all that computers understands, zeros and ones on and off.

---

### 中文

计算机只懂0和1，即二进制。

---

### 原文

So how do we take these things like move or turn left and turn them into ones and zeros, and so there's something called machine language that is what a computer understands or in some sense what the microprocessor understands, right. The machine languages is defined by what chip you have inside your computer. That's eventually going to boil down into a bunch of ones and zeros.

---

### 中文

机器语言是CPU理解的，最终变成0和1。

---

### 原文

People are real bad at writing ones and zeros in a form that computers can understand. So we program what's known as a high-level language, okay. And there's all kinds of high-level languages, so one of the ones that you're gonna learn in this class is Java and there's some other ones you may have heard like C or C++ or Basic or Fortran or whatever the case may be.

---

### 中文

人写不了0和1，所以用高级语言：Java、C、C++、Basic、Fortran。

---

### 原文

These are all high-level languages, because they're at a higher level than what the machine understands, and so there's this question that's actually part of the science of computing is how do you go from this high-level language into something the machine understands, right. What is this translation process because there actually is some translation that needs to happen and this process going form the high-level language to the machine language is something we refer to as compilation, right.

---

### 中文

怎么从高级语言翻译成机器语言？这个过程叫**编译**（compilation）。

---

### 原文

So compilation is something, strangely enough, that's done by a compiler and Eclipse which you've been using this whole time is in fact a compiler. It takes the instructions that you write in some high-level language and converts them into some form that the machine understands.

---

### 中文

Eclipse就是一个编译器。

---

### 原文

Now it turns out that the process for doing this in some languages is actually slightly different than other languages, so I want to show you a quick little overview of how that looks in Java just so you can get a real sense of what's going on between the time you write a program and the time the machine executes it so you sort of understand it at a low level.

---

### 中文

不同语言编译过程略有不同。看Java的流程。

---

### 原文

As programmers, you write what's called source code. Know it, learn it, live it, love it. Source code — that's what you're gonna write. When you were writing Karel programs, you were writing source code. When you write Java, you're going to write source code. What the machine understands, these zeros and ones here, it's something that's called objects code.

---

### 中文

你写的是**源代码**（source code）。机器懂的是**目标代码**（object code）。

---

### 原文

An object code is essentially just the low-level instructions, the machine instructions that the computer understands and so going from source code to object code is basically what the compiler does. It's the translation from this to this.

---

### 中文

编译器把源代码翻译成目标代码。

---

### 原文

Now in regular languages, that might look — shouldn't say regular language. In some classical languages, it might look something like this, you write some source code in what we refer to as the source file.

---

### 中文

传统语言的过程：源代码文件 → 编译器 → 目标文件。

---

### 原文

The source file is just a file that contains source code. So you write your program that goes into some compiler, say Eclipse, which is the compiler you're using and what might come out of it is an object file because what is contained in that file is just essentially object code or in this case a bunch of zeros and ones that the computer understands.

---

### 中文

源代码进编译器，出目标文件（0和1）。

---

### 原文

And there might have been other programs that someone wrote along the way like some libraries you might make use of like you did with Karel, right, all the basic Karel functionality might be in some other library and so there's other files that contain object code and all of this stuff gets linked together into one big set of object code which we refer to as the executable or the application.

---

### 中文

还有其他库文件。所有目标代码链接成**可执行文件**。

---

### 原文

That's the thing that, say, when you double click on your word processor on your computer and it runs, you're running some executable file, which is just basically a file of a bunch of ones and zeros that eventually or as some time ago, someone wrote and source code and it got compiled down in this executable file.

---

### 中文

双击运行程序就是运行可执行文件。

---

### 原文

And for a lot of languages like C or C++, this is the process that actually happens.

---

### 中文

C和C++是这样。

---

### 原文

Now the people who did Java thought of things slightly differently and here is kind of where things get funky in Java, okay?

---

### 中文

Java做法不同。

---

### 原文

In Java's world, part of what's going on is actually run on a virtual machine. What does that mean; it means you write some source file in Java, okay, that goes through some compiler and what comes out of it is not an object file, but something called a class file.

---

### 中文

Java运行在**虚拟机**上。Java文件经过编译器产生.class文件。

---

### 原文

It takes all of the high-level stuff that you write in Java or in this case, you could say Karel because it's the same thing, and turns it into some set of numerical instructions that are not yet ones and zeros that the computer understands but are some intermediate language, which is just a numerical language.

---

### 中文

变成**字节码**（bytecode）——一种中间语言，不是0和1。

---

### 原文

And sometimes you refer to this as Java bite code, but the name is actually not important. It's some intermediate language, and guess what, there's other classes just like there were before that contain instructions in this intermediate language and those all get linked together in some big file that we call a jar archive which just stands for jar just means Java archive, strangely enough.

---

### 中文

所有class文件打包成**jar文件**（Java Archive）。

---

### 原文

All right, and then this whole thing is now instead of this intermediate language, it's something that neither the human really understands — okay, there's a few humans in the world that might and they're a little weird and we won't talk about them. Most people don't understand this and the computer doesn't understand it directly either.

---

### 中文

人和电脑都不能直接理解字节码。

---

### 原文

So you say, "Well, that's the most useless thing ever. Why would I ever do that?" These instructions go to something called the Java Virtual Machine, the JVM, and what the Java Virtual Machine says, it says, "Hey, guess what? I'm going to be pretending like I'm a machine that understands this as my object code. I understand this stuff as the basic language I speak, and I take that and when I run it, I do something on your computer."

---

### 中文

字节码进入**JVM**（Java虚拟机），JVM把它翻译成具体电脑能懂的指令。

---

### 原文

And you might say, "Why would you want to have this extra process?" And the reason why you want to have this extra process is the fact that guess what, in the world there's things like Macs and there's PCs and there's Linux computers and there's all kinds of machines out there, which means if you sort of do things in either the good old way or the bad old way, the compiler needs to understand what are the ones and zeros that your computer speaks and the ones and zeros that a Macintosh speaks are different than the ones and zeros that a PC speaks.

---

### 中文

为什么这么麻烦？因为Mac、PC、Linux的机器语言不同。

---

### 原文

In Java's world, things are a little bit more interesting because the compiler doesn't need to know what kind of computer you're running on. It says, "Hey, I'm producing this intermediate language and the intermediate language is the same for all computers."

---

### 中文

Java编译器不需要知道你在什么电脑上。字节码是通用的。

---

### 原文

The only thing that has to be different on your computer is you need to have this little thing called the JVM that knows how to translate this intermediate language into what's going on on your computer.

---

### 中文

只需要JVM来翻译。

---

### 原文

So you write the program once; you compile it once and now that class information that you have, that class file can be run on any computer that has this Java Virtual Machine and Java Virtual Machines are sort of ubiquitous. They exist for a lot of different computing platforms, okay.

---

### 中文

**一次编写，到处运行**。JVM无处不在。

---

### 原文

Now, with that kind of said, that's the low-level stuff. That's kind of what's happening at the low level and you don't really need to know that low level intimately. I just want you to understand what's happening from the programs you write to what happens when they get executed on the computer.

---

### 中文

不需要深入了解底层，但要知道这个流程。

---

### 原文

Now what you do need to know, is how do we begin to write programs in Java. In Java, you'll see some examples of it today, is what we refer to as an object-oriented language, okay. So Java is object oriented and not all languages are object oriented.

---

### 中文

现在要知道怎么写Java程序。Java是**面向对象**语言。

---

### 原文

What is this whole object oriented thing about, so you should know what this whole notion is about before you start programming in the language that's kind of seeped in the idea.

---

### 中文

要理解面向对象。

---

### 原文

The idea basically is that a program is written as a bunch of classes, right, so if you think about, let's back up for a second, if you think about Karel, right. When you are writing Karel programs, of you saw Karel programs, you would actually create some Karel program by saying, "Public, class Karel program extends Super Karel." Let's just say we are Karel model.

---

### 中文

程序是一堆**类**。Karel程序就是创建一个类。

---

### 原文

And then you put some stuff in here and you have like your run method in here, maybe some other methods and what you did was you were creating a class that was basically the information for your program, what instructions you were actually going to execute as part of that program.

---

### 中文

类包含方法，定义程序要执行的指令。

---

### 原文

So what a Java program is is just a set of classes. You may have more than one class. Like in Karel right now you always just have one class and inside that class you may have a bunch of different methods, but you always have one class. A Java program can actually have multiple classes associated with it.

---

### 中文

Java程序是一组类。Karel总是一个类，Java可以有多个类。

---

*(后续内容继续...)*
