# CS106A Lecture 8 - 中英对照

## 方法与信息隐藏 | Methods and Information Hiding

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Alrighty. Welcome back to yet another day of CS106a. Couple quick announcements before we start.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 欢迎回来！

---

### 原文

So another quick point, it's still a little early to talk about plus pluses because some of the programs that you've written are, sort of, simple enough that it's difficult to, sort of, way overshoot what we're expecting, which is what we want for the plus plus.

---

### 中文

谈谈加分（plus plus）扩展。

---

### 原文

If you think you're gonna add extensions to an assignment beyond the basic functionality, what we ask is that you do two versions.

---

### 中文

如果要加扩展功能，请做两个版本。

---

### 原文

You do one version that is your nice, clean, well-decomposed, commented version that is everything that you would need to do to do the assignment well done just as the specification suggests.

---

### 中文

版本1：干净、良好分解、有注释的基础版本。

---

### 原文

And then do another — create another file, or you can just copy this file that you started with and start working on that. You might need to give it a slightly different name for the class.

---

### 中文

版本2：添加扩展功能。

---

### 原文

And the reason we do that is because sometimes in the past when people have added extensions to their assignments, they've inadvertently made things, in terms of software engineering, really ugly that they didn't mean to, or they ended up actually breaking some piece of the basic functionality.

---

### 中文

因为有时扩展会破坏基础功能。

---

### 原文

And so that's why we ask for two versions if you're gonna go for the plus plus, so we know you were able to do all the basic stuff and do it cleanly.

---

### 中文

这样我们可以分别评估。

---

### 原文

Alrighty. So with that said, time to get into the real meat of things, and we're gonna do a little bit of review of what we talked about last time.

---

### 中文

现在进入正题，复习上节课内容。

---

### 原文

Remember last time we talked about our friend, the method, and one of the things we said about method was, like, a CD player was like a method.

---

### 中文

上节课讲方法（method），CD播放器就像一个方法。

---

### 原文

Now part of the reason, besides just getting generality, is this notion of information hiding.

---

### 中文

还有**信息隐藏**的概念。

---

### 原文

So when we think about having — this is, kind of, the software engineering principle for the day — when we think about having methods, part of the reason to have a method, and to give it a good name, and to generalize it with parameters is because you don't want the person who's using that method to have to worry about all of the internals of that method.

---

### 中文

方法把内部复杂实现隐藏起来，用户只需要知道怎么用。

---

### 原文

Here is a simple example. Most of you have seen the readInt function or the readInt method, and it reads information from the user, and we did a little example in class where the user typed in something that wasn't an integer, and it said, "Illegal format," and it asked for it again.

---

### 中文

readInt方法：读取用户输入，不是整数会报错并重试。

---

### 原文

Does it do all of that for you? Do you need to know any of the internals of readInt? No. You can just use it because it's hiding information from you.

---

### 中文

用户不需要知道内部怎么实现。

---

### 原文

It's hiding all the complexity of being able to get some data from the user, do error checking on that data, give the data back to you.

---

### 中文

隐藏了获取数据、错误检查等复杂性。

---

### 原文

So, as a result, you can write your programs where you just have this one line in there. You get data from the user, and you don't care what all is going on in order to get that data from the user.

---

### 中文

你只写一行代码，不用关心内部。

---

### 原文

That's the same kind of mindset you should be thinking about when you write your methods. Your methods should basically think about solving one problem each.

---

### 中文

写方法时也要这样想：一个方法解决一个问题。

---

### 原文

And you want to think about that problem, sort of, being something general that makes sense to hide that information from the user.

---

### 中文

方法应该隐藏实现细节。

---

### 原文

Let me give you a simple, real life example, okay? There is this thing that most of you are probably familiar with that looks, oh, like this, and has two slots in it up here, and a little thing that looks like a plunger over here.

---

### 中文

举一个生活的例子。

---

### 原文

Student: A toaster.

---

### 中文

学生：烤面包机！

---

### 中文

讲师：烤面包机就是信息隐藏！

---

### 原文

A toaster is essentially doing information hiding, right? And you're like, "No, really? Like, my — " Yeah, your toaster's alive. It's sitting on the counter, and it is hiding information from you, and it's information you don't care about, right?

---

### 中文

烤面包机隐藏了内部工作原理。

---

### 原文

It got a parameter. The parameter you stick in is bread. You can stick in lots of different bread, but the type that you stick in is bread, right?

---

### 中文

参数是面包。

---

### 原文

You call the method by sticking the plunger, and some amount of processing later, what you get out of this thing is toast.

---

### 中文

调用方法是按下压柄，输出是烤面包。

---

### 原文

You don't care how the toast is produced. One way the toast is produced is there's coils in here that heat up, that, sort of, bake the bread, and bread comes out, that's great.

---

### 中文

你不在乎怎么烤的。

---

### 原文

Another way the toast is produced is there's Keebler Elves inside here, and they're like, "Hey, we got bread." And they eat the bread, and they excrete toast, right? And that's just what comes out.

---

### 中文

或者里面有小精灵把面包变成烤面包（虽然恶心但你不在乎）。

---

### 原文

And you don't care because it's toast, right? You're like, "That's great. Something's being hidden from me."

---

### 中文

反正出来的是烤面包就行！

---

### 原文

And the beauty of this is that this can be implemented in any way possible. Like, someday down the line we'll figure out fusion, right? And your toaster will toast bread in a fraction of a second because there'll be a little fusion reaction in there.

---

### 中文

将来可能用核聚变烤面包，你还是不在乎。

---

### 原文

So information hiding, the other thing it gives you is the ability to change the implementation here, and the person who is using that thing as a black box never has to care about if you found some more efficient way to do it or however you implemented it, okay?

---

### 中文

**信息隐藏**的好处：可以随时改实现，用户不用管。

---

### 原文

Now, along with that, one of the things we also talked about last time is functions returning values, and I told you sometimes a function doesn't actually — or method returning values, and sometimes a method doesn't actually have to return a value, and that's when we have a private void as the return type, right, or void is the return type; private's just the qualifier.

---

### 中文

方法可以不返回值，用void。

---

### 原文

And we might call this, for example, something like intro. If we want to just have it write out some, you know, hello to the user, or it explains how the program works, or whatever, and then we have the end of the method.

---

### 中文

void方法只执行操作，不返回值。

---

### 原文

There is not necessarily a return anywhere inside this method, just like you did with Karel. When you were writing methods in Karel, you were writing methods that didn't return anything, and you never had to worry about return, and that's perfectly fine.

---

### 中文

Karel里的方法也是void。

---

### 原文

In methods that don't return anything you never have to say return, and that's great.

---

### 中文

void方法不需要return。

---

### 原文

If you want to say return somewhere, you can say return and then put a semicolon because there's nothing you're actually returning, so there's no expression over here for what you're returning, but, generally, we don't like to return in the middle of a method.

---

### 中文

一般不在中间return。

---

### 原文

Usually, we just don't have a return in there, and we expect it to execute all the way through to get to the bottom, that's how it's done, all right?

---

### 中文

通常执行到方法末尾就行。

---

*(后续内容继续...)*
