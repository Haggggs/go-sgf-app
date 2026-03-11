# CS106A Lecture 6 - 中英对照

## 表达式与运算符 | Expressions and Operators

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Alrighty, welcome back. If you haven't turned in the assignment yet and you, at some point want to, turn it into that box up there.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 欢迎回来。还没交作业的放那个盒子里。

---

### 原文

So a couple quick announcements before we start. First of which, first of which is the quarter is already 1/5 of the way over, right? After today it's like two weeks of ten week are over, so that's hard to believe.

---

### 中文

学期已经过1/5了！两周了。

---

### 原文

But there's three handouts in the back including your next assignment because the fun never stops; when one assignment's due the next assignment goes out, and a couple other handouts.

---

### 中文

今天有讲义和下个作业。

---

### 原文

Assignment one, as you know, is due today so please drop it off in the box in front and, congratulations, you'll all — well, assuming you didn't take a late day — you're all programmers, right? Because hopefully you all did, Karel, you got him to run around the world and do stuff.

---

### 中文

作业1今天截止！恭喜你们都成为程序员了！

---

### 原文

So I want to take a quick pain pole before we start. So let's actually dive into the real sort of meaningful things. What the pain pole really is — remember I asked you to think about how much time it actually took you to do the assignment? So total it up over all the Karel problems; how many total hours; think about it, it took you to actually do the assignment.

---

### 中文

做个调查：你们做作业花了多长时间？

---

### 原文

How many people actually got through the assignment in zero to two hours?

---

### 中文

0-2小时？ few people

---

### 原文

How about two to four? A fair number. Four to six? That's good to see. Six to eight; eight to ten; ten to 12; 12 to 14; 14 to 16; 16 plus? Rock on. Thanks for admitting it. It's a good time.

---

### 中文

各种时间段都有。

---

### 原文

But that's — first of all, one thing to note is the world is surprisingly normal. Right? Like everything in the world is just normally distributed, that's just the way it is.

---

### 中文

符合正态分布。

---

### 原文

The second thing is that computer programming, right or software engineering is a pretty high variance event, right that you can go from less than two hours to 16 plus.

---

### 中文

编程是高方差事件：有人2小时，有人16+小时。

---

### 原文

But hopefully what this give you is again, what we shoot for, right, is about ten hours per week outside of class for, you know, work. We shoot for here and as I mentioned, you know, it looks like you're all doing real well because you're sort of below the average point.

---

### 中文

目标是每周课外10小时。你们低于平均，做得不错！

---

### 原文

The truth of the matter is kind of as the quarter goes on, the assignments tend to get a little bit harder which means you'll actually see this curve kind of move down a little bit more into that range.

---

### 中文

随学期推进，作业会变难。

---

### 原文

But the important thing is if you were sort of in a particular range, even if you're in this range and things just worked but you didn't understand why, that's more dangerous than being in this range and understanding why because all the concepts in this class will build on top of each other.

---

### 中文

如果做出来了但不懂为什么，更危险。概念会层层叠加。

---

### 原文

So make sure you understand the concepts not just that, oh Karel happened to do the right thing.

---

### 中文

要理解概念，不是碰巧做对。

---

### 原文

All right, so with that said we're just going to dive in because there's a question in the back.

---

### 中文

好，进入正题。

---

### 原文

Student: Is it an honorable violation if you look at someone's code once you already both handed your assignments in and gotten it back?

---

### 中文

学生：交完作业后看别人代码可以吗？

---

### 原文

Instructor: Once you've gotten it back and it's already graded, it's fine to actually be able to look at someone else's code because at that point you can just kind of, you know, share ideas.

---

### 中文

讲师：交完且批改完就可以看了，可以交流想法。

---

### 原文

All righty, so a couple things to cover real quickly. Last time we talked all about methods and some more about objects.

---

### 中文

上节课讲了方法和对象。

---

### 原文

There's two things you should know in the programs that you're going to be doing, is we talked a little bit about one of them last time in terms of how to get input from the user. There're these functions that you should know about.

---

### 中文

这节课讲从用户获取输入。

---

### 原文

One is called READ INT and there's some prompt inside double quotes that you give and what that does is ask the user basically for an integer and gives you back some value that you can say, assign to an integer.

---

### 中文

**readInt()**：读取整数。

---

### 原文

There's also a version of this to get doubles, which surprisingly enough is called READ DOUBLE and has exactly sort of the same properties.

---

### 中文

**readDouble()**：读取实数。

---

### 原文

Now, one thing you want to do once you actually get some input from the user is, you want to do some manipulation on it like some expressions that we talked about last time.

---

### 中文

获取输入后做运算。

---

### 原文

We talked about some of the different operators like addition, subtraction or unary minus, it's the same symbol, multiplication, division and my favorite, the remainder.

---

### 中文

运算符：加、减、乘、除、取模。

---

### 原文

And so we talked about all those except for this little guy last time. All of the operators kind of work the way you would expect them to, okay. And we'll talk a little bit more about division in just a second.

---

### 中文

运算符和预想一样。除法稍微不同。

---

### 原文

The interesting thing about division — so all of these things work with both — or I should say — all of these work with both integers and doubles. The remainder, as we talked about, only works with integers, right because it doesn't make sense to have a remainder when you have real values.

---

### 中文

取模只能用于整数。

---

### 原文

Division kind of rears its ugly head because it actually works slightly differently if you're doing division for integers versus doubles. Okay?

---

### 中文

整数除法和实数除法不同。

---

### 原文

The whole point of that is, if you're doing a division and the two arguments that you're dividing, right if both of these things are integers; in this case I have integer constant which is what I mean, the values, right. If both these integers, what it does is integer division which means it does the division and throws away any remainder. So what you get back is an integer.

---

### 中文

**整数除法**：只保留整数部分，丢弃余数。

---

### 原文

So 5 divided by 2 when these are integers gives you back the value 2. That little remainder thing is just gone.

---

### 中文

5 / 2 = 2（不是2.5）

---

### 原文

If you want to get the remainder you use this guy. Okay?

---

### 中文

想要余数用取模：5 % 2 = 1

---

### 原文

If either one of these particular values happens to be a real value, like a double, then it will do real-value division and give you back a real value.

---

### 中文

如果有一个是double，就做实数除法。

---

### 原文

So if you happen to divide 5, even if 5 is an integer, by the value 2.0 and so it's a real value because it's got a decimal point in it, this will give you back 2.5 as a double and so you can assign that to a double.

---

### 中文

5 / 2.0 = 2.5

---

### 原文

So if either one of the arguments is a double, you get real-value division; if they're both integers, you get back the integer portion.

---

### 中文

有double就实数除法，都是int就整数除法。

---

### 原文

The other thing to keep in mind is just like arithmetic, sometimes you want operators to evaluate in different order. There's an order precedent for how these things actually evaluate in case you have to have some big honking expression.

---

### 中文

运算符优先级。

---

### 原文

The order of precedent is you can have parentheses. Parentheses are the highest precedent. That means you evaluate everything in parentheses first, then multiplication, division and the remainder operator have the same level of precedents. And so if you have multiple of them; they're evaluated from left to right and then addition and subtraction. Again, if you have multiple, evaluate left to right.

---

### 中文

优先级：**括号** > 乘除取模 > 加减

---

### 原文

So it's just like regular rules of precedent in algebra, which hopefully you're familiar with, but to make that concrete let's say you have some integer X and we say X equals 1 plus 3 times 5 divided by 2. How does that actually evaluate?

---

### 中文

例子：x = 1 + 3 * 5 / 2

---

### 原文

Well first of all, we say do we have any parens? No we don't have any parens. That would be the highest level of precedence. You can always force something to evaluate more highly by putting it in parens.

---

### 中文

没有括号。先算乘除。

---

### 原文

So these guys are all at the same level, so we evaluate left to right. So we come across and we say here's multiplication, we evaluate this thing as 15, right? We don't do this addition first; this 3 times 5 becomes 15. Then we divide it by 2. And, you remember what I just said? Hey, this is an integer, this is an integer so this is integer division, so 15 divided by 2 in integer division is?

---

### 中文

3 * 5 = 15, 15 / 2 = 7（整数除法）

---

### 原文

So this whole thing is 7 and then we add the 1 to it because addition has the lowest level of precedence of all the operators here and what we get at the end of the day is that X is equal to 8.

---

### 中文

7 + 1 = 8

---

### 原文

Okay, hopefully you can see that and if you can't, I just tell you X is equal to 8. So those are the rules of precedent. They're exactly the same as in algebra.

---

### 中文

所以 x = 8。和代数规则一样。

---

### 原文

Student: Where do exponents fall in there?

---

### 中文

学生：指数（幂）在哪里？

---

### 原文

Instructor: There is no exponent operator in Java.

---

### 中文

讲师：Java没有指数运算符。

---

*(后续内容继续...)*
