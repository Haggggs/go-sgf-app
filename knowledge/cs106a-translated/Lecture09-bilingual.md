# CS106A Lecture 9 - 中英对照

---

## 英文原文

Programming Methodology-Lecture09

Instructor (Mehran Sahami): 
	Alrighty, welcome back.  Wow, that's pretty loud.  Welcome back to CS106a.  I hope I didn't just shatter your eardrums.  And thanks for making it out in the rain.  I think the rain might have stopped a few people from making it today.  But, actually, today is one of the most important lectures of the whole quarter, so it's too bad that it would happen to happen that way.

	So a couple of quick announcements:  One is that there's two handouts, one on coding style, and one on the use of variables.  I'd encourage you to read both of them because they are both extremely critical concepts in this class.  There are some things that  it's like, "Yeah, it's not so important."  These two are really important so please make sure to read the handout.

	There is a couple of new concepts I want to show you briefly in the beginning, and then we're gonna begin to put a whole bunch of things together.  So so far in class, what we've done is, when you saw Caroline we did a bunch of stuff with Java so far, we've shown you a bunch of bits and pieces of things and put some larger pieces together.  And today's the day where it really all comes together, and a whole bunch of stuff that we've talked about before, where I said, "Oh, later on this'll make more sense," today's the day when hopefully that will all make sense.

	So first thing to cover, just very briefly, is something called, "Strings."  And if you've been reading along in the book you've seen some references to Strings.  We haven't talked about them in class, and now it's time that we spent a little bit of time talking about Strings.  In about another week and a half we'll spend a whole bunch of time talking about Strings, but you should at least get a little introduction to them.

	So what is a String?  A String is just a type, like we had ints and we had doubles, and those boolean, stuff like that.  String, except String starts with a capital "S," it's not lower case, is actually a type, and so we can declare variables of this type; like, we can have some variable called "str," which is a String.

And what does a String hold?  What a String really sort of means is a string of characters, it's a piece of text is all a String is.  And the way we usually denote a String is its inside double-quotes, or the " " that we're used to.  So we might have some String, and initialize it by setting it equal to, "Hello, space, there."  So it's perfectly fine to have spaces and other kinds of characters inside of a String.  And, basically, it's just a piece of text that says, "Hello there."  It's just one variable that happens to have this value, "Hello there."  And so the important thing is it's text enclosed in double quotes.

	And you can think of the text that you actually assign to the String.  You can use things on it like concatenation, just like you did in a print lin, when you actually want to print some stuff on the screen, we use the plus operation to concatenate pieces of text together.  Well, we can do that with Strings.

	So we could have some String, we'll call this String, "name."  And we might set name = "Bob."  And we might have some integer age, which is just set to "20."  And then we might have some other String, so some other String s, which we want to set to be something like "name:+," and then whatever the name actually is in this other String, so name.  What that'll do is concatenate the word Bob onto name:.  And then maybe we want to concatenate onto that something like age, and then concatenate onto that the value of the variable age.

And so what we'll get here is we'll get something that in the end s is just some variable, so it's just some box that contains something.  And what it will contain is "name:" then concatenated on with whatever name evaluated to.  Well, name:, when we look it up in the box is just Bob, so we'll say, "name: Bob."  And then concatenate onto space "age:," and then the value of whatever age was, which is "20."  Just like this would work in a print lin, if you were to say print line, and have parens around this whole thing, you would expect it to print this out.  You could actually just assign that to a String.  So same sort of concatenation works.

And then you might wonder, how do you assign these Strings or get these Strings?  You can assign what we refer to as "literal," which is an actual value to the String.  You can build up a String by concatenating a bunch of other stuff together.

Sometimes you want to read in some text from the user, and there's a little method called "readLine," just like read int and read double, where you give it some piece of text but it's gonna display a question mark because it's gonna ask for something.  And what it gives you back is basically the whole line that the user typed in.  So it's not just looking for an int or a double, but if they type in a whole line of text, including characters, it gives you that back as a String, th

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
