
NOTES = {
    "this_keyword": {
        "title": "this Keyword in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is the this Keyword?",
                "body": """
The `this` keyword is a reference variable that refers to the current object of an instance method or constructor.

It is mainly used when we need to refer to the current object's fields, methods or constructors.

Example:

```java
class Student {
    int rollNumber;

    void display() {
        System.out.println(this.rollNumber);
    }
}
```

Here, `this.rollNumber` refers to the rollNumber field of the current object.
"""
            },
            {
                "heading": "2. Using this to Refer to Instance Variables",
                "body": """
When a local variable or parameter has the same name as an instance variable, `this` distinguishes the instance variable.

Example:

```java
class Student {
    int age;

    Student(int age) {
        this.age = age;
    }
}
```

- `this.age` refers to the object's instance variable.
- `age` refers to the constructor parameter.

Without `this`, the assignment `age = age` would assign the parameter to itself.
"""
            },
            {
                "heading": "3. Calling Current Class Methods using this",
                "body": """
The `this` reference can be used to call another instance method of the current object.

Example:

```java
class Demo {
    void first() {
        System.out.println("First method");
    }

    void second() {
        this.first();
        System.out.println("Second method");
    }
}
```

Calling `second()` invokes `first()` on the same object.

In many cases, writing `first()` directly has the same effect.
"""
            },
            {
                "heading": "4. Calling Another Constructor using this()",
                "body": """
The `this()` constructor invocation calls another constructor of the same class.

Example:

```java
class Student {
    Student() {
        this(101);
        System.out.println("No-argument constructor");
    }

    Student(int rollNumber) {
        System.out.println("Roll: " + rollNumber);
    }
}
```

Output:

```text
Roll: 101
No-argument constructor
```

Important rules:

- `this()` is used only in a constructor.
- It must obey Java's constructor invocation placement rules.
- A constructor cannot directly or indirectly call itself in a cycle.
- A constructor cannot explicitly invoke both `this()` and `super()`.
"""
            },
            {
                "heading": "5. Passing this as a Method Argument",
                "body": """
The current object reference can be passed as an argument to another method.

Example:

```java
class Student {
    void show() {
        Helper.display(this);
    }
}

class Helper {
    static void display(Student s) {
        System.out.println("Student object received");
    }
}
```

Here, `this` passes the current Student object reference to the display() method.
"""
            },
            {
                "heading": "6. Returning this from a Method",
                "body": """
A method can return the current object reference using `this`.

Example:

```java
class Student {
    Student getObject() {
        return this;
    }
}
```

This technique is useful in method chaining and fluent APIs.

Example:

```java
student.setName("Aman").setAge(20);
```

For this style, each setter returns the current Student reference.
"""
            },
            {
                "heading": "7. Using this in Method Chaining",
                "body": """
Method chaining allows multiple method calls to be connected in one statement.

Example:

```java
class Calculator {
    int value = 0;

    Calculator add(int n) {
        value += n;
        return this;
    }

    Calculator multiply(int n) {
        value *= n;
        return this;
    }

    void display() {
        System.out.println(value);
    }
}
```

Usage:

```java
Calculator c = new Calculator();
c.add(10).multiply(2).display();
```

Output:

```text
20
```
"""
            },
            {
                "heading": "8. Passing this to a Constructor",
                "body": """
The current object reference can be passed as an argument to another constructor or method when the language's initialization rules permit it.

Example:

```java
class Student {
    Student() {
        Helper.show(this);
    }
}

class Helper {
    static void show(Student s) {
        System.out.println("Object reference received");
    }
}
```

Care is needed when passing `this` during construction: the object may not yet be fully initialized.
"""
            },
            {
                "heading": "9. this vs super",
                "body": """
| this | super |
|---|---|
| Refers to the current object | Refers to the superclass portion of the current object |
| Accesses current class members | Accesses accessible superclass members |
| `this()` calls another constructor in the same class | `super()` calls a superclass constructor |
| Used to resolve instance variable shadowing | Used to access a hidden superclass field or overridden superclass method |
"""
            },
            {
                "heading": "10. Restrictions of this",
                "body": """
Important restrictions:

1. `this` cannot be used in a static method because a static method has no current object.
2. `this()` can be used only as a constructor invocation.
3. A constructor cannot use `this()` and `super()` as separate explicit constructor invocations in the same constructor.
4. The current object must exist for `this` to refer to it.
5. During construction, passing `this` outside the constructor before initialization completes can expose an incompletely initialized object.
"""
            },
            {
                "heading": "11. Can this be Used in a Static Method?",
                "body": """
No. The `this` keyword cannot be used inside a static method.

Example:

```java
class Demo {
    static void show() {
        // System.out.println(this); // Compile-time error
    }
}
```

A static method belongs to the class, not to a particular object. Therefore, there is no current instance available through `this`.
"""
            },
            {
                "heading": "12. Practical Example",
                "body": """
The following example demonstrates using `this` to distinguish fields from parameters and return the current object.
"""
            }
        ],
        "code": """class Student {
    int rollNumber;
    String name;

    Student(int rollNumber, String name) {
        this.rollNumber = rollNumber;
        this.name = name;
    }

    Student updateName(String name) {
        this.name = name;
        return this;
    }

    void display() {
        System.out.println("Roll Number: " + this.rollNumber);
        System.out.println("Name: " + this.name);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student(101, "Aman");

        s1.updateName("Riya").display();
    }
}""",
        "output": """Roll Number: 101
Name: Riya""",
        "diagram": """digraph ThisKeyword {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Current Student Object"];
    B [label="this.rollNumber"];
    C [label="this.name"];
    D [label="this()"];
    E [label="Another Constructor"];

    A -> B;
    A -> C;
    D -> E [label=" Constructor chaining "];
}""",
        "related": [
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects"),
            ("Methods in Java", "methods"),
            ("Constructors", "constructors"),
            ("Static Members", "static_members")
        ],
        "exam_points": [
            "this refers to the current object.",
            "this can distinguish instance fields from parameters.",
            "this() calls another constructor in the same class.",
            "this can be passed as a method argument.",
            "this can be returned from an instance method.",
            "this supports fluent method chaining.",
            "this cannot be used in a static method.",
            "this() must follow constructor invocation rules.",
            "this and super refer to different aspects of the current object.",
            "Passing this during construction can expose an incompletely initialized object."
        ]
    }
}
