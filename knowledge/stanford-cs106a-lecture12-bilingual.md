# CS106A Lecture 12 - 中英对照

## 枚举与字符 | Enumeration and Char

---

### 原文 (English)

**Instructor (Mehran Sahami)**: So welcome back to yet another fun filled, exciting day of CS106A.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 欢迎回来！

---

### 原文

As per sort of the general consensus last time, everyone wanted to have class slides on the web, so now all the class slides are posted on the web.

---

### 中文

课程幻灯片已发布到网上。

---

### 原文

Just wondering — how many people have started break out? Good. How many people are done with break out? You folks get to see good times.

---

### 中文

多少人开始做Breakout了？多少人做完了？

---

### 原文

It is a fairly beefy assignment. It would be in your best interest to start soon. It's due on Wednesday.

---

### 中文

作业量较大，最好快点开始，周三截止。

---

### 原文

With that said, it's time to launch into an entirely new topic, and the entirely new topic is something that we refer to as enumeration.

---

### 中文

今天讲新主题：**枚举**（Enumeration）！

---

### 原文

Enumerate: 数数，列举。

---

### 原文

When you enumerate something, you basically just have some way of referring to something through numbers.

---

### 中文

枚举就是用数字代表一组相关的东西。

---

### 原文

So if we wanted to enumerate, for example, the year that someone is in college, we might have freshman and sophomores and juniors and seniors — that's the enumeration of the year you might be.

---

### 中文

比如大学的年级：freshman、sophomore、junior、senior。

---

### 原文

The basic idea is we just want to have some set of things that we enumerate or give a set of numbers to, essentially.

---

### 中文

给每类东西分配一个数字。

---

### 原文

One way we might do this in java, for example, is just have a series of constants that are integers.

---

### 中文

Java里用整数常量表示。

---

### 原文

We might have some constant public static final... and so if we're going to do enumeration, oftentimes we just use integers to refer to each of the individual items and we just count them up.

---

### 中文

`public static final int FROSH = 1;`

---

### 原文

So frosh would be one, sophomores two, juniors three, seniors four, and grad is five.

---

### 中文

frosh=1, sophomore=2, junior=3, senior=4, grad=5。

---

### 原文

Oftentimes, computer scientists actually start counting from zero, but sometimes it actually makes sense to have these things be numbers that start at one.

---

### 中文

计算机通常从0开始，但有时从1开始更合理。

---

### 原文

There's something that was introduced in one of the later versions of java, java 5.0, which is something called enumerated types, and the book talks about them briefly.

---

### 中文

Java 5.0引入了enum类型。

---

### 原文

We're just going to teach you this way. In the old school, anything before java 5.0 had to do it this way.

---

### 中文

我们用传统方法（整数常量）。

---

### 原文

The only problem that comes up with doing something like this, though, is that you want to figure out, well, how do I read in these things and display them?

---

### 中文

问题：怎么读取和显示？

---

### 原文

Well, these are all just integers, so if I actually want to ask someone their year in school, I would have to keep track of that with some ints that I might call year.

---

### 中文

用int存。

---

### 原文

The only problem is this thing is just an integer. The user gives me some number, hopefully between one and five.

---

### 中文

用户输入1-5的数字。

---

### 原文

I might want to actually have some logic in here that checks to make sure they gave me a number between one and five.

---

### 中文

需要检查输入是否在1-5范围内。

---

### 原文

The other problem is if I actually want to print out someone's year, there's no way for the computer to know that year one should print out the word frosh.

---

### 中文

显示时，计算机不知道1代表frosh。

---

### 原文

So if I do something like print line here and I just write out year, that's gonna write out an integer.

---

### 中文

直接打印year会输出数字。

---

### 原文

If I actually want to have some nicety in there and say, oh, if the year is one, I actually want to write out frosh as opposed to writing out a one, I need to do that manually.

---

### 中文

需要手动转换：if year==1, print "frosh"。

---

### 原文

So somewhere in my program, I need to have some function that I do a switch statement or I can do cascaded ifs and I switch, for example, on year.

---

### 中文

用switch语句或if判断。

---

### 原文

This is just the way life is in the city. These things are just integers. We have some enumeration.

---

### 中文

枚举就是整数。

---

### 原文

So in the program, the program can read a little bit more text because we can refer to frosh, sophomore, junior, senior and grads as constants in the program, but when it comes to displaying them on the screen, we need to actually write it out manually.

---

### 中文

程序里用常量更清晰，但显示需要手动转换。

---

### 原文

Now I wanted to talk about something completely different: char.

---

### 中文

现在讲另一个主题：**char**（字符）！

---

### 原文

We want to think about something that we want to refer to in a program that isn't always just a number.

---

### 中文

有些东西不是数字。

---

### 原文

So far, we've been dealing with a whole bunch of numbers. We had doubles. We had integers. Life was good.

---

### 中文

之前都是数字。

---

### 原文

But sometimes you want to store a single character.

---

### 中文

有时要存单个字符。

---

### 原文

And that's what char is for. Char is a type in Java that stores a single character.

---

### 中文

**char**存单个字符。

---

### 原文

It can be a letter, a digit, a punctuation mark, or any other single character.

---

### 中文

字母、数字、标点都可以。

---

### 原文

The char type is actually represented internally as an integer, which is called its Unicode value.

---

### 中文

char内部用Unicode整数表示。

---

### 原文

So you can actually do arithmetic on chars if you want to.

---

### 中文

可以对char做算术运算。

---

### 原文

For example, if you have a lowercase letter, you can subtract 'a' from it and add 'A' to convert it to uppercase.

---

### 中文

比如小写转大写：ch - 'a' + 'A'

---

*(后续...)*
