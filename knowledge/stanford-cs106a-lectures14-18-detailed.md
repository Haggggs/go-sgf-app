# CS106A Lectures 14-18 详细翻译总结

---

## Lecture 14: 字符与字符串操作 (Characters and String Operations)

### 核心内容

**字符转换 (Char Conversion):**
- `Character.toUpperCase(ch)` - 转大写
- `Character.toLowerCase(ch)` - 转小写
- `Character.isDigit(ch)` - 是否数字
- `Character.isLetter(ch)` - 是否字母

**字符串方法 (String Methods):**
- `s.length()` - 字符串长度
- `s.charAt(i)` - 获取第i个字符
- `s.substring(i, j)` - 截取i到j
- `s.indexOf(ch)` - 查找字符位置
- `s.equals(t)` - 字符串比较
- `s.compareTo(t)` - 字典序比较

---

## Lecture 15: 文件输入输出 (File I/O)

### 核心内容

**读取文件:**
```java
Scanner fileIn = new Scanner(new File("input.txt"));
while (fileIn.hasNextLine()) {
    String line = fileIn.nextLine();
    // 处理每一行
}
fileIn.close();
```

**写入文件:**
```java
PrintWriter out = new PrintWriter(new FileWriter("output.txt"));
out.println("内容");
out.close();
```

**注意:**
- 需要处理异常 (try-catch)
- 记得关闭文件

---

## Lecture 16: 继承 (Inheritance)

### 核心内容

**extends关键字:**
```java
public class Student {
    private String name;
    public void study() { }
}

public class CollegeStudent extends Student {
    private int grade;
    public void party() { }
}
```

**子类继承:**
- 自动拥有父类的所有public方法
- 可以Override（覆盖）父类方法
- 可以添加自己的新方法

**super关键字:**
- `super()` - 调用父类构造方法
- `super.methodName()` - 调用父类方法

---

## Lecture 17: 多态 (Polymorphism)

### 核心内容

**多态概念:**
- 父类引用可以指向子类对象
- 运行时决定调用哪个方法

**例子:**
```java
Student s = new CollegeStudent(); // 多态
s.study(); // 调用CollegeStudent的study
```

**好处:**
- 代码复用
- 接口统一
- 易于扩展

---

## Lecture 18: 抽象类 (Abstract Classes)

### 核心内容

**抽象类:**
```java
public abstract class Shape {
    public abstract double area(); // 抽象方法
    public void print() {
        System.out.println("这是一个形状");
    }
}
```

**抽象方法:**
- 没有方法体
- 必须由子类实现

**特点:**
- 不能直接创建抽象类对象
- 可以有具体方法
- 可以有抽象方法

---

## 总结：Lectures 14-18 关键概念

| Lecture | 主题 | 关键概念 |
|---------|------|----------|
| 14 | 字符字符串 | Character类、String方法 |
| 15 | 文件I/O | Scanner、PrintWriter |
| 16 | 继承 | extends、super |
| 17 | 多态 | 父类引用指向子类 |
| 18 | 抽象类 | abstract关键字 |

---

*Stanford CS106A Lectures 14-18 详细总结完成！*
