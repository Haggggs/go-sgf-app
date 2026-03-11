# CS106A Lectures 19-28 详细总结

---

## Lecture 19: 接口 (Interface)

### 核心内容

**接口概念:**
- 接口是一组方法签名
- `implements` 关键字
- 可以实现多个接口

**语法:**
```java
public class MyClass implements Interface1, Interface2 {
    // 必须实现所有接口方法
}
```

**接口 vs 继承:**
- 继承(is-a)：层级关系
- 接口(has-a)：行为能力

---

## Lecture 20: ArrayList集合

### 核心内容

**ArrayList vs 数组:**
- 数组大小固定
- ArrayList大小可动态变化

**常用方法:**
```java
ArrayList<String> list = new ArrayList<>();
list.add("hello");     // 添加
list.get(0);           // 获取
list.remove(0);        // 删除
list.size();            // 大小
```

**泛型:**
- `ArrayList<Type>` 指定类型
- 避免强制类型转换

---

## Lecture 21: HashMap集合

### 核心内容

**键值对存储:**
```java
HashMap<String, Integer> map = new HashMap<>();
map.put("apple", 5);      // 存
int num = map.get("apple"); // 取
map.containsKey("apple");   // 检查
```

**特点:**
- Key无序
- 查找O(1)
- Key唯一

---

## Lecture 22: 排序算法

### 核心内容

**选择排序:**
```java
for (int i = 0; i < n; i++) {
    int min = i;
    for (int j = i+1; j < n; j++) {
        if (arr[j] < arr[min]) min = j;
    }
    swap(arr, i, min);
}
```

**插入排序:**
- 类似整理扑克牌
- O(n²)但对部分有序数据效率高

**归并排序:**
- 分治法
- O(n log n)

---

## Lecture 23: 搜索算法

### 核心内容

**线性搜索:**
- O(n)
- 无序数据

**二分搜索:**
- O(log n)
- 前提：有序数据
```java
int binarySearch(int[] arr, int target) {
    int left = 0, right = arr.length - 1;
    while (left <= right) {
        int mid = (left + right) / 2;
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
```

---

## Lecture 24: 异常处理

### 核心内容

**try-catch:**
```java
try {
    // 可能抛出异常的代码
} catch (ExceptionType e) {
    // 处理异常
} finally {
    // 总是执行
}
```

**抛出异常:**
```java
public void method() throws IOException {
    // ...
    throw new IOException("错误信息");
}
```

**常见异常:**
- NullPointerException
- ArrayIndexOutOfBoundsException
- NumberFormatException

---

## Lecture 25: GUI事件编程

### 核心内容

**事件监听器:**
```java
button.addActionListener(new ActionListener() {
    public void actionPerformed(ActionEvent e) {
        // 点击按钮执行
    }
});
```

**常用事件:**
- ActionListener (点击)
- MouseListener (鼠标点击)
- KeyListener (键盘)

---

## Lecture 26: 字体与图形

### 核心内容

**GLabel字体:**
```java
GLabel label = new GLabel("Hello");
label.setFont("SansSerif-24");
label.setColor(Color.RED);
```

**GCanvas:**
- 自定义绘制
- paintComponent方法

---

## Lecture 27: 程序设计原则

### 核心内容

**代码质量:**
- DRY (Don't Repeat Yourself)
- KISS (Keep It Simple, Stupid)
- YAGNI (You Aren't Gonna Need It)

**设计模式:**
- MVC模式
- 单例模式

---

## Lecture 28: 课程总结

### 核心内容

**回顾:**
- Java基础语法
- 面向对象编程
- 数据结构
- GUI编程

**后续课程:**
- CS107: 计算机系统原理
- CS108: 面向对象系统设计

---

## 总结表

| Lecture | 主题 | 关键概念 |
|---------|------|----------|
| 19 | 接口 | implements, 多接口 |
| 20 | ArrayList | 动态数组, 泛型 |
| 21 | HashMap | 键值对, O(1)查找 |
| 22 | 排序 | 选择, 插入, 归并 |
| 23 | 搜索 | 二分搜索 |
| 24 | 异常 | try-catch, throws |
| 25 | GUI事件 | ActionListener |
| 26 | 图形 | GLabel, 字体 |
| 27 | 设计原则 | DRY, KISS |
| 28 | 总结 | 课程回顾 |

---

*Stanford CS106A Lectures 19-28 详细总结完成！*
