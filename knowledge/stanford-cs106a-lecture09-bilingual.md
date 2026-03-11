# CS106A Lecture 9 - 中英对照

## 字符串与自定义类 | Strings and Writing Classes

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Alrighty, welcome back. Wow, that's pretty loud. Welcome back to CS106a. I hope I didn't just shatter your eardrums. And thanks for making it out in the rain.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 欢迎回来！希望没震破你们的耳膜。感谢冒雨来上课。

---

### 原文

So a couple of quick announcements: One is that there's two handouts, one on coding style, and one on the use of variables. I'd encourage you to read both of them because they are both extremely critical concepts in this class.

---

### 中文

两份讲义：编程风格和变量使用。一定要读！

---

### 原文

There is a couple of new concepts I want to show you briefly in the beginning, and then we're gonna begin to put a whole bunch of things together. So so far in class, what we've done is, when you saw Caroline we did a bunch of stuff with Java so far, we've shown you a bunch of bits and pieces of things and put some larger pieces together.

---

### 中文

今天把所有东西整合起来！

---

### 原文

So first thing to cover, just very briefly, is something called, "Strings." And if you've been reading along in the book you've seen some references to Strings. We haven't talked about them in class, and now it's time that we spent a little bit of time talking about Strings.

---

### 中文

先讲**字符串**（String）。

---

### 原文

So what is a String? A String is just a type, like we had ints and we had doubles, and those boolean, stuff like that. String, except String starts with a capital "S," it's not lower case, is actually a type, and so we can declare variables of this type; like, we can have some variable called "str," which is a String.

---

### 中文

String是一种类型，像int、double一样。首字母大写S。

---

### 原文

And what does a String hold? What a String really sort of means is a string of characters, it's a piece of text is all a String is.

---

### 中文

String存一串字符，一段文本。

---

### 原文

And the way we usually denote a String is its inside double-quotes, or the " " that we're used to.

---

### 中文

用双引号表示："Hello there"

---

### 原文

So we might have some String, and initialize it by setting it equal to, "Hello, space, there." So it's perfectly fine to have spaces and other kinds of characters inside of a String.

---

### 中文

可以有空格。

---

### 原文

And, basically, it's just a piece of text that says, "Hello there." It's just one variable that happens to have this value, "Hello there." And so the important thing is it's text enclosed in double quotes.

---

### 中文

重要：双引号包着的文本。

---

### 原文

And you can think of the text that you actually assign to the String. You can use things on it like concatenation, just like you did in a print lin, when you actually want to print some stuff on the screen, we use the plus operation to concatenate pieces of text together. Well, we can do that with Strings.

---

### 中文

字符串可以用**加号**拼接。

---

### 原文

So we could have some String, we'll call this String, "name." And we might set name = "Bob." And we might have some integer age, which is just set to "20." And then we might have some other String, so some other String s, which we want to set to be something like "name:," and then whatever the name actually is in this other String, so name.

---

### 中文

例子：name = "Bob", age = 20, s = "name: " + name + " age: " + age

---

### 原文

And so what we'll get here is we'll get something that in the end s is just some variable, so it's just some box that contains something. And what it will contain is "name:" then concatenated on with whatever name evaluated to. Well, name:, when we look it up in the box is just Bob, so we'll say, "name: Bob." And then concatenate onto space "age:," and then the value of whatever age was, which is "20."

---

### 中文

结果s = "name: Bob age: 20"

---

### 原文

And so you should just, at this level, see what a String is, understand it, be able to get them from users, in about a week and a half we'll do a whole bunch of funky things with Strings and get into the nitty-gritty.

---

### 中文

一周半后会深入讲String。

---

### 原文

So the next big thing, here is the real big topic that we're gonna cover today, is writing our own "classes."

---

### 中文

接下来是今天的主题：**编写自己的类**！

---

### 原文

So what's the general form for actually writing a class. The idea is we say "public." For right now all of our classes are gonna be public. The word class, and then we give the name of the class.

---

### 中文

写类的格式：`public class 类名`

---

### 原文

And so what you're saying is that you're creating a new class with this name that potentially extends some other class.

---

### 中文

可以extends其他类。

---

### 原文

And then inside you have some open brace, you have the body inside here, so this could be all your methods. It could also be variables that are defined, as we talked about before, various instance variables or ivar's in the class, and then the close of the class.

---

### 中文

大括号里放方法和变量。

---

### 原文

Now, this part over here, I'll put sort of in dashed parens because it's optional. You actually don't have to extend something as part of a class.

---

### 中文

extends是可选的。

---

### 原文

If you don't extend something as part of a class, what Java sort of says is the default is everything in my universe, at least for the time being, are classes. So if you don't tell me that you're extending some existing class, there are some default class called "object," which by default you will extend if you don't say extend some other existing class.

---

### 中文

不写extends默认继承Object。

---

### 原文

So everything at the end of the day in Java's world sort of moves up the chain, or the hierarchy that we talked about a couple weeks ago, and ends up an object. So everything at the end of the day really is an object.

---

### 中文

所有类最终都继承Object。

---

### 原文

So if you want to write this class, what you end up doing is you want to create a new file. And I'll show you how to do that in Eclipse in just a second. But, basically, that's why I put it in the box here, the name of the file should be — we kind of define it to be whatever the class name was and then a .java at the end.

---

### 中文

创建新文件：类名.java

---

### 原文

And the stuff that's gonna be inside here is all the stuff like the methods, and variables, and constants, which are just a particular form of variable, they're just a final variable so they get no other value.

---

### 中文

里面放方法、变量、常量。

---

### 原文

And the stuff that you have inside here, the methods and the variables, have certain visibility associated with them, as we talked about before. These things can either be public or they can be private.

---

### 中文

方法和变量有**可见性**：public或private。

---

### 原文

And the difference between those two, hopefully it'll make a little bit more sense, is methods or variables that are public are what we refer to as being "exported out of the class." So if you write a whole bunch of classes, let's say we write three classes. And so I have my class Bob, and Bob might have in it some public method. Well, if I have some other class Mary, Mary can actually call the public methods of Bob.

---

### 中文

**public**：导出到类外，其他类可以访问。

---

### 原文

If it's public anyone can access them.

---

### 中文

public谁都能访问。

---

### 原文

If they're private, they can only be accessed by other methods inside of the class. So if I have some method inside Bob, or some variable inside Bob that's private, the only things that can refer to it are other methods inside Bob.

---

### 中文

**private**：只能被同类方法访问。

---

### 原文

If I have some other class Mary, the methods in Mary cannot refer to the private members, or the private elements of Bob.

---

### 中文

其他类不能访问private成员。

---

### 原文

There's a couple other notions. There's a notion known as "protected." And we'll talk about that potentially toward the end of class. For right now, you don't need to worry about it.

---

### 中文

还有protected，以后再讲。

---

### 原文

The thing you do want to keep in mind is that most things in classes will actually be private unless there's a good reason to make them public.

---

### 中文

**最好用private**，除非有充分理由用public。

---

### 原文

In some sense think about yourself, you want to have some notion of privacy. You don't want to just broadcast to the world or let the world be able to come in, and say, "Hey, you have some variable here which is, like, your age," and someone else is gonna go and modify your age. That would kind of bother you, right?

---

### 中文

就像你的年龄不想别人随便改。

---

### 原文

And so most things you keep private unless there is a good reason to actually make them public.

---

### 中文

大部分东西应该是private。

---

### 原文

And so the run method that we talked about so far, I actually sort of told you, it needs to be public. Most things will be private.

---

### 中文

run方法必须是public，其他大多数是private。

---

*(后续内容继续...)*
