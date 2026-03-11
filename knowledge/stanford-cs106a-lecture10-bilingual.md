# CS106A Lecture 10 - 中英对照

## 类与图形 | Classes and Graphics

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Let's go ahead and get started. Couple quick announcements before we start. So one of them is that there are three handouts in the back, including your next assignment. And your next assignment's a little game called Breakout.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 开始！今天的通知：下个作业是Breakout游戏。

---

### 原文

How many people have ever heard of a game called Breakout? Yeah, when I was a wee tyke, this was my favorite game ever. And you're actually gonna be implementing it. How cool is that?

---

### 中文

Breakout是经典游戏，你们要自己实现！

---

### 原文

Assignment No. 2, as you all know, is due today. So quick, painful — hopefully it wasn't too painful for you.

---

### 中文

作业2今天截止。

---

### 原文

Anyone in the zero- to two-hour category? A couple folks. Two to four? Good to see. Four to six? Ooh. Six to eight?

---

### 中文

做作业花了多长时间？

---

### 原文

So last time, we talked about perhaps the most critical concept in the class, which is classes, oddly enough for the name.

---

### 中文

上节课讲了这门课最核心的概念：**类**（Class）。

---

### 原文

So far, with where we're at and what we've done in the class, how many people are just generally feeling okay? If you're feeling okay, raise your hand.

---

### 中文

大家感觉跟得上吗？

---

### 原文

How many people think we're going too slow? Couple folks.

---

### 中文

觉得太慢的举手。

---

### 原文

How many people are just — are feeling like we're going too fast, or you're feeling overwhelmed?

---

### 中文

觉得太快/跟不上的举手。

---

### 原文

So first of all, if you are feeling overwhelmed, if you're out of the category of just fast and into the category of overwhelmed, that's kinda why I asked those together. If you're feeling overwhelmed, please come talk to me, or talk to your section leader, or talk to Ben.

---

### 中文

跟不上的同学请来找我或TA！

---

### 原文

We're happy to spend as much time as you need to make sure you don't feel overwhelmed, and you feel like you understand everything that's going on in the class. Have no qualms about coming to talk to us.

---

### 中文

我们很乐意帮忙。

---

### 原文

So in that sense, I think we're kinda going at a reasonable pace, perhaps a little bit quickly. But that's kinda how we have to be at to actually cover all the material in the class.

---

### 中文

进度可能稍快，但必须覆盖所有内容。

---

### 原文

So with that said, are there any questions about classes right now?

---

### 中文

现在类有什么问题吗？

---

### 原文

Student: [Inaudible]

---

### 中文

学生：（关于类）

---

### 原文

Instructor: Alrighty, so let's go ahead and talk about classes.

---

### 中文

好，开始讲类！

---

### 原文

So let's think about the relationship between an object and a class. So what's a class? A class is kind of the blueprint or the template for an object.

---

### 中文

**类**是对象的蓝图或模板。

---

### 原文

It's a general specification. It says, here's what all of these things that I'm creating are going to look like. But it's not an actual thing in the world. It's just like the blueprint.

---

### 中文

类不是具体的东西，是蓝图。

---

### 原文

An object is an actual instance of that class. It's the thing that actually gets created.

---

### 中文

**对象**是类的具体实例。

---

### 原文

So in terms of a metaphor, a class is like the cookie cutter, and the objects are like the cookies.

---

### 中文

类像饼干模具，对象像饼干。

---

### 原文

Or another way to think about it is a class is like the form that you pour Jell-O into, and the object is the actual Jell-O that you get after it solidifies.

---

### 中文

类像倒果冻的模具，对象是凝固后的果冻。

---

### 原文

So think about it in the context of our Karel program. When we wrote our Karel programs, we actually defined a class.

---

### 中文

Karel程序里定义了类。

---

### 原文

We said public class OurKarelProgram extends SuperKarel. That is a class. But when we actually ran the program, there was actually a Karel that was running in the world. That Karel is an object, an instance of that class.

---

### 中文

我们的程序定义了类，运行时的Karel是对象。

---

### 原文

And it's an instance, it's a specific instantiation. It actually exists in the world.

---

### 中文

对象是具体的实例。

---

### 原文

So in Java, we actually have both things. We have the class, which is the general blueprint, and we can create objects, which are the specific instances.

---

### 中文

Java里有类和对象。

---

### 原文

Now, one thing that you're going to find as we go into graphics is that graphics is all about objects. Everything in the graphics world is an object.

---

### 中文

图形都是对象！

---

### 原文

When you create a window, that's an object. When you create a button, that's an object. When you create a rectangle, that's an object. When you create a line, that's an object.

---

### 中文

窗口、按钮、矩形、线条都是对象。

---

### 原文

So everything that we work with in graphics, all of these things are objects, and they're all instances of some class.

---

### 中文

所有图形都是某个类的实例。

---

### 原文

So let's talk about some of the classes that we have in graphics.

---

### 中文

看看图形有哪些类。

---

### 原文

One of the most fundamental classes is called GRect. And GRect is just a graphics rectangle.

---

### 中文

**GRect**：矩形。

---

### 原文

And what are the things that define a GRect? Well, the things that define any object are the things that we refer to as the instance variables or fields of that object.

---

### 中文

对象的属性叫**实例变量**或**字段**。

---

### 原文

And the instance variables for a GRect include x, y, which is the location of the upper left-hand corner, width, height, and also the color.

---

### 中文

GRect的属性：x, y, width, height, color。

---

### 原文

Now, one thing I want you to think about is that when we talk about objects, objects have state and behavior.

---

### 中文

对象有**状态**和**行为**。

---

### 原文

The state is defined by the instance variables.

---

### 中文

状态由实例变量定义。

---

### 原文

And behavior is defined by the methods that you can call on that object.

---

### 中文

行为由方法定义。

---

### 原文

So for GRect, we can do things like set location, set size, set color. Those are behaviors.

---

### 中文

GRect可以setLocation、setSize、setColor。

---

### 原文

So here's how we actually create an object. We say something like GRect rect = new GRect.

---

### 中文

创建对象：`GRect rect = new GRect(...)`

---

### 原文

Now, one thing that's important is we have this new keyword. And what new does is it creates a new instance of that class.

---

### 中文

**new**关键字创建新实例。

---

### 原文

So think about that in terms of the cookie cutter analogy. The new keyword is the actual thing that goes and creates the cookie from the cookie cutter.

---

### 中文

new就像用模具做饼干。

---

### 原文

So we have the class, GRect is the cookie cutter, and when we say new GRect, that's when we actually make the cookie.

---

### 中文

类=模具，new=做饼干。

---

### 原文

Now, the thing that's a little confusing at first is what's this GRect? GRect is a class. But we're also using it in two different places.

---

### 中文

GRect既是类也是类型。

---

### 原文

One is when we're creating the object with new, and the other is when we're declaring the type of the variable that points to that object.

---

### 中文

new GRect创建对象，GRect声明变量类型。

---

### 原文

And the variable that points to that object is called a reference.

---

### 中文

变量是**引用**。

---

### 原文

So this is kind of like we have our object over here, and it's sitting in memory somewhere, and we have this variable rect, and it's pointing to that object.

---

### 中文

引用指向对象。

---

### 原文

So we can actually have multiple references pointing to the same object.

---

### 中文

多个引用可以指向同一个对象。

---

### 原文

Now let's think about what happens when we do assignment. If I say GRect rect2 = rect, what happens is now both rect and rect2 point to the same object.

---

### 中文

赋值让两个引用指向同一对象。

---

*(后续...)*
