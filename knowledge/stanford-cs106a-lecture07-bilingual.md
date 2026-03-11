# CS106A Lecture 7 - 中英对照

## 循环与哨兵值 | Loops and Sentinel Values

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Alrighty. Welcome back to yet another fun-filled exciting day of CS106a. So a couple quick announcements before we start.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 欢迎回来！CS106A充满乐趣的一天！

---

### 原文

So one real quick point before we dive into the main meat of the lecture, it's just a clarification on something we did last time called The Cast.

---

### 中文

先澄清一下上节课的**类型转换**（Cast）。

---

### 原文

So remember last time where we had a cast, which was this thing that allowed us to say treat this one data point, or this one data item, this one variable as a different type for one particular operation.

---

### 中文

类型转换：把一个数据类型临时当作另一个类型。

---

### 原文

And so last time I told you you could actually do something like int X equals — let's say we had some double up here, like YY, and maybe Y got some value like 3.5, and I said you could do a cast like this, and we put Y here, right? And so that'll take Y. It'll truncate it, right? It drops everything after the decimal point and assigns it to an int.

---

### 中文

double转int会**截断**（丢弃小数部分）。

---

### 原文

And I, sort of, said, misspeaking, actually, that you could drop this part. It turns out that in Java, any time you do a cast of something, that loses information.

---

### 中文

类型转换会**丢失信息**。

---

### 原文

Like, if you go from a double to an integer because it truncates, it drops everything after the decimal point, you have to put in the cast, so you have to make this explicit.

---

### 中文

从double到int必须显式转换。

---

### 原文

If you go the other way around where you're not losing information, like, if you were to have Y equals X at some point where you know that X is an int and Y is a double, you're not gonna lose information by assigning an int to a double. So there you're okay.

---

### 中文

int转double不会丢失信息，不需要显式转换。

---

### 原文

So we're just gonna press ahead with something that we've talked about last time. Remember last time we're talking about our friend the while loop? And the while loop was something that you used when you don't know how many times you're gonna do something.

---

### 中文

现在讲**while循环**：不知道要循环多少次时用。

---

### 原文

This is what we refer to as an indefinite loop — not an infinite loop, right? It's important that you have "de" in there. Infinite loop keeps going forever, but an indefinite loop is one that when it starts out, you don't know how many times you're gonna do something.

---

### 中文

**不定循环**（indefinite loop）：不知道循环次数。vs **无限循环**（infinite loop）一直停不下来。

---

### 原文

Well, it turns out there's times in life where you're gonna do something some number of times. You don't know how many, but you figure you probably want to do it at least once, okay?

---

### 中文

有时候想做某事至少一次。

---

### 原文

This was, kind of, the case of my brother going to college. Like, he figured, "I'm gonna go to college." But when he got there, he didn't know how many degrees he was gonna get, and he just keep going and going, and five degrees later, he was, kind of, like, "Okay. I think I'm done now."

---

### 中文

我哥上大学的例子：不知道拿几个学位，但至少拿一个。

---

### 原文

Now, the interesting thing is that in programming, this actually happens fairly commonly. So I'll show you a quick example of this.

---

### 中文

编程中也常这样。

---

### 原文

If we go over to the computer, there's something we call the loop and a half because in some sense, you want the half of the loop at least once, okay?

---

### 中文

**循环和一半**（loop and a half）：至少执行一次。

---

### 原文

Think about it this way. Let's say we want to take some program that reads in a bunch of numbers from the user until the user enters zero to stop, and it, kind of, computes the sum of all those numbers, so it adds them all together.

---

### 中文

例子：读取用户输入的数字，输入0停止，求和。

---

### 原文

So we might have, basically, some sentinel value, right? We're gonna use our constant, our little friend last time that we talked about, the constant, to define what is that value that the user enters in which point they want to stop entering values.

---

### 中文

**哨兵值**（sentinel）：用户输入0表示停止。

---

### 原文

This, is in programming speak, is often referred to as a sentinel. It's, kind of, the last thing I'm gonna give you that tells you I'm done; I'm not gonna enter any more values.

---

### 中文

哨兵是表示"停止"的特殊值。

---

### 原文

So that sentinel we might define as a constant, and so we could have some loop that says well, if I'm gonna keep track of some total or some sum of all the values you enter, that's gonna start at zero.

---

### 中文

定义常量SENTINEL = 0。

---

### 原文

I'm gonna ask you for some value, so I'm gonna read in some integer and store it in the little box named Val, right?

---

### 中文

读入一个整数存到val。

---

### 原文

So I just declare it a variable, and then I'm gonna have a loop, and what my loop says is if the value you gave me is not the sentinel, that means you don't want to stop yet, right?

---

### 中文

如果val不是哨兵，继续循环。

---

### 原文

So I have a logical condition in here that's checking against the constant, and that's a perfectly fine thing to do.

---

### 中文

检查是否等于哨兵。

---

### 原文

If I haven't seen that sentinel yet, then take the value you just gave me, and add it to my total, and store it back in the total using the little plus equals shorthand you saw last time, okay?

---

### 中文

total += val

---

### 原文

Then what I need to do is after I've done this, I need to ask you for a value again. So I say value equals read it. Notice I already declared the value up here, right?

---

### 中文

再读下一个值。

---

### 原文

So val, I read in some other value from the user, and, again, I go back through this loop. Did they give me zero? No, add it in. Did they give me, zero? No, add it in. And when they give me zero, then I say, oh, the value is equal to the sentinel, so this test becomes false, and I come down here, and I write out the total as total.

---

### 中文

输入0时跳出循环，输出总和。

---

### 原文

Well, in computer science or actually in computer programming, we really hate duplicated code. If we can avoid duplicating code, even if it's one line, we generally try to do it, and you can see there's a duplication here, right?

---

### 中文

程序员讨厌重复代码。

---

### 原文

What's happening is there's something we want it to do at least once, which was to ask the user for some value, but we need to keep doing that over and over in the loop, even after that first time. So we, kind of, run into this conundrum where we say are we gonna have to repeat code?

---

### 中文

重复了"读值"这行代码。

---

### 原文

And there's a way around this. So the way around this is we pop out that piece of code, and we're gonna pop in our friend the loop and a half, okay?

---

### 中文

用**循环和一半**解决。

---

### 原文

And so what the loop and a half says, the first thing that looks funky about it is we say while true, and you see that and you go, "Oh, my God." Right? Any time you see "while true" you're thinking bad times, right? "I'm never gonna break out of the loop. Every time I come here and evaluate the condition, it's always true. Isn't this an infinite loop, Mehran?"

---

### 中文

while(true)看起来像无限循环，但有break。

---

### 原文

And it would be except for one caveat, and here's the caveat. We're gonna ask the user for a value, right?

---

### 中文

关键是break。

---

### 原文

We read an integer from the user. We ask if the value is the sentinel. If it is, we break. What a break statement does is it will break you out of your closest encompassing loop.

---

### 中文

**break**跳出循环。

---

### 原文

What does that mean? It means it finds whatever loop is the loop you're currently in and jumps you out of just that loop.

---

### 中文

跳出当前循环。

---

### 原文

So if you hit a break statement, it will jump down to right after the closing brace for that loop and keep executing.

---

### 中文

跳到循环后面执行。

---

### 原文

So what it allows you to do, essentially, is to check the condition to break out of the loop in the middle of a loop, which is, kind of, a funky thing, rather than at the very beginning or every time you iterate through.

---

### 中文

在循环中间检查退出条件。

---

### 原文

So we get the value from the user. If the value is the sentinel, we break, which means we never execute this line or the rest of the loop. We jump down here. If it is not the sentinel, then we add it to the total. While is true, so we execute the loop again and go and read another value from the user, right?

---

### 中文

是哨兵就break，不是就加到total。

---

### 原文

So notice that this read int line is no longer repeated. We only do it once, but because of the structure of this, we're always guaranteed that this portion of the loop up here is always executed at least once because we had a while true, and we're checking the condition to break out of the loop in the middle, okay?

---

### 中文

只读一次，但保证至少执行一次。

---

### 原文

Now, one caveat with that is in terms of programming style, it's generally a bad time to have multiple of these kind of breaks inside a loop because it makes it very difficult for a programmer to figure out what condition has to be true to break out of the loop.

---

### 中文

注意：不要在循环里放多个break。

---

### 原文

If there's only place you see a break, then there's only one condition you need to check to break out of the loop. If you have multiple statements, the multiple if, you know, blah-blah-blah break in your loop, that means the programmer has to keep track of multiple possible places you could've broken out of the loop in their head, and that gets pretty dicey.

---

### 中文

多个break会让代码难懂。

---

### 原文

So you generally want to avoid that when you're doing it, okay? So any questions about the loop and a half?

---

### 中文

尽量避免。

---

### 原文

Student: Is it okay to redeclare a variable in a loop like that over and over again?

---

### 中文

学生：在循环里重复声明变量可以吗？

---

### 原文

Instructor: Yeah, it's fine to actually declare that variable inside the loop. You don't need to worry about, like, efficiency issues or anything like that.

---

### 中文

讲师：可以，Java会处理。

---

*(后续内容继续...)*
