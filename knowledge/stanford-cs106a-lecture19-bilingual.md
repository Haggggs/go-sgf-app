# CS106A Lecture 19 - 中英对照

## 接口 | Interface

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Howdy. So welcome back to yet another fun filled, exciting day in CS106A.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 大家好！欢迎回来！

---

### 原文

So it's not like false advertising. There's no handouts today. A little breather after the four handouts you got last time.

---

### 中文

今天没有讲义，让你们喘口气。

---

### 原文

So time for our next topic. And our next topic is really a little bit of a revisiting of an old topic, kind of an old friend of ours, and then we're gonna push a little bit further. So remember our old interface.

---

### 中文

今天复习旧知识——**接口**（Interface）！

---

### 原文

What was an interface? Right? Last time when we talked about interface, we talked about something really generic, which was basically — it was a set of methods. And this was a set of methods that we sort of designate that some sort of classes actually shares.

---

### 中文

接口是什么？接口是一组方法签名。

---

### 原文

So it's a common set of functionality — common functionality among a certain set of classes.

---

### 中文

一组类共用的功能。

---

### 原文

And we talked about G objects. Remember? Those little fun graphical objects like the GLabel and the GRect, and all that happy stuff.

---

### 中文

记得G objects吗？GLabel、GRect那些。

---

### 原文

Like for example, there was an interface called GFillable, and the GFillable interface had certain methods associated with it, like you could set something to be filled, or you could check to see if it was filled.

---

### 中文

比如GFillable接口，有setFilled、isFilled方法。

---

### 原文

And we said some of the objects actually implemented this interface, so for example, GRect, and GOval, and a couple others actually implement this GFillable interface.

---

### 中文

GRect、GOval实现了GFillable。

---

### 原文

And there were other things like GLabel where it didn't make sense to have a filled or unfilled label, so GLabel didn't implement this interface.

---

### 中文

GLabel不需要实现GFillable。

---

### 原文

So now we're gonna return to this idea of interface to talk about some new concepts you're gonna learn.

---

### 中文

现在回到接口概念。

---

### 原文

The syntax for implementing an interface: you write `public class ClassName implements InterfaceName`.

---

### 中文

实现接口：`public class 类名 implements 接口名`

---

### 原文

So you can imagine somewhere in the definition of the GRect class, there is a GRect class that implements GFillable.

---

### 中文

GRect implements GFillable。

---

### 原文

Any class that implements that interface needs to provide its own version of the methods.

---

### 中文

实现接口的类必须提供所有方法。

---

### 原文

And it's perfectly fine for a class to not only implement an interface, but also to extend some other class.

---

### 中文

一个类可以同时extends和implements。

---

### 原文

Student: How is this different from extending a class?

---

### 中文

学生：和继承有什么区别？

---

### 原文

Instructor: Right. So that's a good question. The difference between this and extending a class is for example the notion of a hierarchy.

---

### 中文

讲师：好问题！继承是层级关系。

---

### 原文

So if we have some class that extends some other class, we basically say any human is a primate.

---

### 中文

比如：人类是灵长类（extends）。

---

### 原文

But dolphins also implement the Intelligence interface. A dolphin's not a primate, so there's no extends relationship here.

---

### 中文

但海豚不是灵长类，但可以实现Intelligence接口。这就是区别！

---

### 原文

So an interface in some sense provides more generality. When you extend the class, you're saying there's a direct hierarchical relationship among those objects.

---

### 中文

接口提供更广的抽象。

---

### 原文

Interfaces — you're just saying there's this thing like the intelligence interface, and both humans and dolphins provide all the methods of the intelligence interface, but only a human is a primate. That's the difference.

---

### 中文

人和海豚都实现Intelligence，但只有人是灵长类。

---

### 原文

Student: Can you implement more than one interface?

---

### 中文

学生：可以实现多个接口吗？

---

### 原文

Instructor: Yes. You can implement multiple interfaces. For example, GRect implements both the GFillable interface and the GResizable interface.

---

### 中文

可以！GRect实现了GFillable和GResizable。

---

*(后续...)*
