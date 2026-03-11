# CS106A Lecture 11 - 中英对照

## 图形类续 (GImage, GPolygon, GCompound)

---

### 原文 (English)

**Instructor (Mehran Sahami)**: Hi, all. Welcome to CS106A. Let's go ahead and get started.

---

### 中文翻译

**讲师 (Mehran Sahami)**: 大家好！欢迎来到CS106A！

---

### 原文

A couple quick announcements before we dive into things. There's two handouts today. There's a whole bunch of coding examples. They're sort of like — I gave you a bunch of code that might just be useful for you to look out for Breakout.

---

### 中文

今天有两份讲义，很多代码示例，对Breakout作业有用。

---

### 原文

So there's actually a version of Breakout that's available on the Web site, so you can actually play around with.

---

### 中文

网上有Breakout演示版。

---

### 原文

We've talked a lot about classes so far. And with the initial project that we give you for Breakout, there's one class in there, you don't actually need to write a whole bunch of separate classes for Breakout. It's perfectly reasonable to write all your code in that one class.

---

### 中文

Breakout不需要写很多类，一个类就能完成。

---

### 原文

So here are the class hierarchy you saw before. And we covered a lot of the class hierarchy last time. But there were still a few bits that we have left to cover, which is GImage, GPolygon, and GCompound.

---

### 中文

还有几个类要讲：GImage、GPolygon、GCompound。

---

### 原文

So GImage: All the GImage is, and this is a funky way that you can put pictures inside your program, like pictures that you take with a camera or whatever or your phone. You can just stick them in your program.

---

### 中文

**GImage**：在程序里放图片。

---

### 原文

And the way you do this is there's a class called GImage. And so you can create an object of type GImage by saying, "new GImage." You give it the name of the file.

---

### 中文

创建GImage：`new GImage("文件名")`

---

### 原文

That's the full file name that with a dot and whatever ending it has, and then the xy location for where you wanna display that image. The xy is the upper left-hand corner of the image.

---

### 中文

要提供文件名和坐标（图片左上角）。

---

### 原文

Now, where you have to stick this file — that's something to remember. So when it looks for the this file, what it will do is it will look in your current project folder, and if it does not find that file name in your current project folder, then it will look in a subdirectory named "Images."

---

### 中文

文件要放在项目文件夹或Images子目录。

---

### 原文

So you can have the subfolder if you have a whole bunch of pictures called "Images" inside the folder for your project. Put all your images there. It will also look there as well.

---

### 中文

放Images文件夹里。

---

### 原文

So let me show you an example of what that actually looks like. Just so you know, both .gif or "jif" formats. Some people say "jif," even though the "g" stands for "graphics" over here, which is kind of a hard "g," and then .jpg, which is another graphics standard, and you'll see the files either in .jpg or .jpeg, which just another format.

---

### 中文

支持gif、jpg、jpeg格式。

---

### 原文

So here's a simple example. So if we had some program run, we can say I wanna have some image that's a GImage. So I create one, and let's say I have to have the Stanford seal.

---

### 中文

例子：创建斯坦福校徽图片。

---

### 原文

What is important is that Stanfordseal.gif — it looks for that file inside the folder for our project. And then it's gonna that particular image and — we're gonna add that location 00.

---

### 中文

文件放在项目目录，位置(0,0)。

---

### 原文

So here, I did it the way that I just specify the file name without giving the x and y coordinates. You can give it the x and y coordinates if you wanna begin with.

---

### 中文

可以不给坐标，之后再设置。

---

### 原文

But if you don't, it's kind of funky to say, "Hey, load that image." And now I can get the size of that image so I can center it in the screen or whatever, if you wanna do that.

---

### 中文

可以获取图片尺寸来居中。

---

### 原文

You can also — what's also sort of fun is you can remember GImage implements this particular interface called resizable. So we can actually say, "Hey, image, I want you to scale one and a half times in the x-direction and .5 times in the y-direction."

---

### 中文

GImage实现了Resizable接口，可以缩放！

---

### 原文

It's kind of like Stanford comes to school and checks into the dorm and gets on the meal plan and puts on the freshman 15 and is just like, "Oh, oh, oh, I'm Fat Stanford now."

---

### 中文

就像新生入学后长15磅（美国大学传统）！

---

### 原文

But you can take pictures of your friends and just distort them in funky ways. It's just a good time.

---

### 中文

可以P图玩！

---

*(后续...)*
