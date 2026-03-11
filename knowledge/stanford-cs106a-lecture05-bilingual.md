# CS106A Lecture 5 - 中英对照

## 变量与数据类型 | Variables and Data Types

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Alrighty. Let's go ahead and get started. A couple of quick announcements before we start today — so hopefully you're all busy working away on Karel and life is good.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 好了开始。今天先说几点通知。希望你们都在忙Karel。

---

### 原文

Just quick poll — how many people have actually finished Karel already? Oh, yeah.

---

### 中文

多少人已经做完Karel了？

---

### 原文

Sections start this week, so hopefully you all should have gotten an email about your section assignment and who your section leader is.

---

### 中文

这周section开始了，应该收到邮件知道自己被分到哪个section。

---

### 原文

And the other thing is the Tresidder Layer, which every once in awhile you've heard me refer to. This is a computer cluster up in Tresidder.

---

### 中文

Tresidder机房有辅导员帮忙。

---

### 原文

Sunday through Thursday, every day except Friday and Saturday because contrary to popular opinion, computer science people actually do have lives... every day from Sunday through Thursday 6:00 p.m. to midnight there will be a staff of helpers on there.

---

### 中文

周日到周四晚上6点到午夜都有辅导员。

---

### 原文

And they're there just dedicated for the 106 classes. They're not like general consultants. They're just there to help you work out problems in this class.

---

### 中文

专门帮106课程的同学。

---

### 原文

I've actually gotten a bunch of Assignment No. 1 emails that have already come in.

---

### 中文

收到很多作业1的邮件了。

---

### 原文

So there's someone actually spent their time in Taiwan living in a Buddhist monastery, which I thought was interesting...

---

### 中文

有个学生在台湾寺庙里住过。

---

### 原文

Someone else used a — I wasn't quite sure on this concept, but maybe I can provide a clarification. There was a vegetarian who only eats low-quality meat...

---

### 中文

有个"素食者"只吃低质量的肉（汉堡而非牛排）——这就是研究生！

---

### 原文

So with that said, any questions about anything before we start? Today we're actually gonna go over some of the graphic stuff you saw, talk a little bit more about objects and classes and get into variables and values and all kinds of goodies.

---

### 中文

今天讲图形、对象、类、变量和值。

---

### 原文

All righty, then let's just dive right in. So one of the main topics for today is this thing called a variable. And a variable, you know, like variables come up in mathematics and it's like, oh X and Y are variables, right and there are these things and we do all these manipulations on variables.

---

### 中文

今天主要话题是**变量**。数学里有变量X、Y。

---

### 原文

In the computer science world, they're really friendly, right, and you don't have to worry about integration or differentiation or you know, those kind of variables. Variables are kind of your friend, and basically all the variable is in the computer science worlds is it's a box. It's a box where we stick stuff and the stuff we stick into that box can change.

---

### 中文

在计算机里，变量就是一个**盒子**。盒子里放的东西可以变。

---

### 原文

That's why we call it a variable because it's a box that has a variable contents, and you think back you know, in the days of yore in math, and you know, oh yeah, it's kind of like X can have different values, yeah, it's basically just like that.

---

### 中文

这就是为什么叫"变量"——内容可变的盒子。

---

### 原文

So in computer science, what we think of as a variable, is each variable has three things associated with it. It's got some name, and that's just how we refer to that particular box. It has a type, which is something a little bit different in mathematics, but the type basically says what kind of thing does this box store?

---

### 中文

每个变量有**三个**东西：名字、类型、值。

---

### 原文

Some boxes store numbers; some boxes store letters; some boxes will store other things, like little objects in the world. But a type is just what's stored in that box.

---

### 中文

盒子可以存数字、字母、对象。类型就是盒子里存什么。

---

### 原文

And then there's a value, and the value, as you can imagine is just what's in the box. What is the actual thing that's in there, right?

---

### 中文

**值**就是盒子里实际装的东西。

---

### 原文

And how do we actually name these? There's actually a rule and it's not a very complicated rule, but a very simple rule you need to remember for what are valid names for variables in Java.

---

### 中文

变量名规则。

---

### 原文

So a valid name, so this is how you actually name these puppies, has to start with a letter or an underscore. So it starts with a letter like one of the alphabetic letters and can be upper or lower case or the underscore character.

---

### 中文

必须以字母或下划线开头。

---

### 原文

Okay, and that's kind of you know, underscore. It's down at the bottom of the line, okay? And then after you have that initial letter or underscore, then after that, you can have any number of letters, numbers, that's like the number digits, like 1, 2, 3, 4, you know, 0, etc. or underscores, okay?

---

### 中文

后面可以跟字母、数字、下划线。

---

### 原文

So you can't start with a number. You have to start with a letter or underscore, but for most purposes in this class, just thing about them as letters. When not actually using underscores, you might occasionally use numbers. You can actually have numbers after the first letter.

---

### 中文

不能以数字开头。

---

### 原文

There is one slight caveat to this rule which you can't have any variables that's name is the same as some which known as a reserved word in Java, which means its name can't be same as some special word in Java, like the word class is a special name in Java, and there's actually a page in your book, I think in Chapter 2, that lists all the special names.

---

### 中文

不能和Java保留字同名（如class）。

---

### 原文

Okay, you have lots of other choices. As a matter of fact, there's lots of things that don't have to be valid words in English. They can just be any name that follows this rule.

---

### 中文

可以用任何符合规则的名字。

---

### 原文

The important thing to think about in terms of a name and this is one of the good software engineering principles, is make your name descriptive.

---

### 中文

好的软件工程原则：**变量名要有描述性**。

---

### 原文

If you have a program that's maintaining for example, the balance in the bank account, a real good name for the place where you store the value of the balance would be something like "Balance."

---

### 中文

银行账户余额应该叫"Balance"而不是"A"。

---

### 原文

A real bad name would be something like "A," because no one knows what A is.

---

### 中文

"A"这种名字很差。

---

### 原文

So give them descriptive names.

---

### 中文

用描述性名字。

---

### 原文

The next thing is what is this type all about. What are the different types that you can actually have. And there are some things that we refer to as primitive types. These are the types that are built into Java.

---

### 中文

现在说类型。Java有**原始类型**（primitive types）。

---

### 原文

And some of the basic types we have is something we call an INT, which is short for an integer, but we actually write INT, so INT, I-N-T, is the name of the type, okay.

---

### 中文

**int**：整数。

---

### 原文

And this is just an integer of value. It's just gonna store some whole number basically. It stores a number between minus 2 billion and plus 2 billion, but for all intents and purposes, you can just imagine you can store any integer in there, okay?

---

### 中文

存-20亿到+20亿之间的整数。

---

### 原文

There's also besides integers what other kinds of numeric data do we have? People already know, it's like I would think it would be like real values, but a bunch of people are already saying double because you've read ahead and you've done the assignment the way you should.

---

### 中文

还有**double**：实数。

---

### 原文

There's this thing called a double and a double is actually some real valued numeric value, right. It's something like 2.3 is a double or even 2.0 can be a double, okay?

---

### 中文

2.3、2.0是double。

---

### 原文

Why is this thing called a double — anyone know, as opposed to like a real? There's this wonderful verb people call the I triple E, which is like the Institute for Electrical and Electronic Engineers and they come up with all these standards for things.

---

### 中文

double是双精度浮点数（IEEE标准）。

---

### 原文

And part of that standard has to do with a precision of the number, how many digits in some sense and a rough approximation you store and double stands for a double precision real number.

---

### 中文

双精度。

---

### 原文

And so for the purpose of this class, all real valued numbers that we're gonna use are just of type double.

---

### 中文

这门课用double表示实数。

---

### 原文

There's a couple of other types that I'll just mention now and we'll actually go into them in much more detail in a couple of future classes.

---

### 中文

还有其他类型。

---

### 原文

One is called Boolean. And if you've ever heard of Boolean logic, this is a logical value, so this is just essentially true or false, and we'll talk about that in excruciating detail next time, but I'll just let you know that there's a type called Boolean.

---

### 中文

**boolean**：布尔值，true或false。

---

### 原文

There's also a type called char and as you can imagine it's because we like sort of the first syllable of most things and this is the first syllable of character, okay, and so we'll also talk about this in a couple of weeks time when we actually get into some things with characters, but that's just a character.

---

### 中文

**char**：字符。

---

### 原文

It's a variable; it's a box, but still is a character. It's a box that stores an integer, box that stores a real value, box that stores true or false and a box that stores a character. Those would be the different types of them.

---

### 中文

四种基本类型：int、double、boolean、char。

---

### 原文

So one thing people — so that's kind of types, at least some of the basic types. And then when you think about value that we actually store in this box, people always get uncomfortable when they see INTs and they see double, right, and they sort of say, "But Meron, like 2 is an integer, right?"

---

### 中文

人们常困惑：2是整数，2.0是double，为什么不能统一？

---

### 原文

And so the natural question is why? Why do we have both these things? How come like all integers aren't subsumed by the real values, right, you're kind of the mathematician type and you're like, "Yeah, there's like strictly more of these than there are of these. So why are all these like subsumed in here. Why do we have this integer type," okay?

---

### 中文

为什么要两种？

---

### 原文

And the reason we do boils down to a simple question and the simple question you want to ask yourself is how much versus how many, okay?

---

### 中文

答案在于问自己：**多少（how many）**还是**多重（how much）**？

---

### 原文

So if you ask someone, let's say you, ask me, just so I won't embarrass you, "How much do you weigh, Meron?" I weigh about, you know, 155.632 pounds, okay? That makes perfect sense, right.

---

### 中文

你问我多重，我答155.632磅。有小数。

---

### 原文

Now you could ask me, "Hey Meron, how many children do you have?" I have 2.3 children. Does that make any sense to you?

---

### 中文

你问我有几个孩子，我答2.3个。有意义吗？

---

### 原文

No! 孩子是整数，不能是分数。

---

### 中文

没有！

---

### 原文

So there are times when you care about counting, and when you care about counting, it doesn't make sense to have fractional values. Those things are integers. They're a how many kind of value.

---

### 中文

**计数用整数**（how many）。

---

### 原文

When you're thinking about how much, that's a double value, and you actually want to keep these distinct because if I ask you what's the next number after 1, you say 2.

---

### 中文

**计量用double**（how much）。

---

### 原文

And that's perfectly right and if I say what's the next number after 1.0, you start mumbling... In real values, there is no next value, okay, so when you care about counting, it doesn't make sense to use a double.

---

### 中文

实数没有"下一个"。所以计数用int，计量用double。

---

### 原文

So the value is basically just what you're actually gonna put into this box over here and it's gonna be some of the values that we actually talked about, so let me show you some examples of how we might use variables, what the syntax for variables actually is in Java.

---

### 中文

现在说变量的语法。

---

### 原文

So what we need to do with variables before we use them in Java is we need to declare a variable. It's kind of like declaring your love. If you're gonna have some box somewhere that's got something stored in it, you need to come tell the world, "Hey world, I've got this thing called X. It's cool. Check it out." Here's how you do that in Java.

---

### 中文

使用变量前需要**声明**。

---

### 原文

You say int x, okay? What that does is you specify a type for your variable, what's the box gonna hold. You specify a name for that variable. In this case, the name is x and because all statements end with a semicolon, just like you saw in Karel's world, we put a semicolon.

---

### 中文

`int x;` —— 声明一个整数变量x。

---

*(后续内容继续...)*
