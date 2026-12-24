
NOTES = {
    "static_members": {
        "title": "Static Members in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is the static Keyword?",
                "body": """
The `static` keyword declares a member that belongs to the class rather than to individual objects.

Static members are associated with the class itself.

Java supports static:

- Variables.
- Methods.
- Initialization blocks.
- Nested classes.

Static members are commonly used for shared data, utility operations and class-level initialization.
"""
            },
            {
                "heading": "2. Static Variables",
                "body": """
A static variable is declared inside a class using the `static` keyword.

It has one class-level copy shared by the instances of that class.

Example:

```java
class Student {
    int rollNumber;
    static String college = "BBAU";
}
```

Every Student object has its own rollNumber, but the static college variable is shared.

Static fields can be accessed using the class name:

```java
System.out.println(Student.college);
```
"""
            },
            {
                "heading": "3. Static Variable Example",
                "body": """
A static variable can maintain a count shared by all objects.

```java
class Student {
    static int count = 0;

    Student() {
        count++;
    }
}
```

Whenever a Student object is constructed, count increases.

If three Student objects are created, the shared count becomes 3, assuming no other modifications.
"""
            },
            {
                "heading": "4. Static Methods",
                "body": """
A static method belongs to the class and can be called without creating an object.

Example:

```java
class Calculator {
    static int add(int a, int b) {
        return a + b;
    }
}
```

Calling:

```java
int result = Calculator.add(10, 20);
```

Static methods can directly access static members. They cannot directly access instance fields or instance methods without an object reference.
"""
            },
            {
                "heading": "5. Restrictions of Static Methods",
                "body": """
A static method:

- Cannot directly use `this`.
- Cannot directly use `super`.
- Cannot directly access an instance field.
- Cannot directly call an instance method without an object reference.
- Can access static members directly.
- Can create objects and access their accessible instance members through those objects.

Example:

```java
class Demo {
    int number = 10;
    static int count = 5;

    static void show() {
        System.out.println(count);

        Demo d = new Demo();
        System.out.println(d.number);
    }
}
```
"""
            },
            {
                "heading": "6. Static Initialization Block",
                "body": """
A static block is used to initialize static data.

It executes when the class is initialized, before the class is actively used for the relevant operation.

Syntax:

```java
class Demo {
    static int number;

    static {
        number = 100;
        System.out.println("Static block executed");
    }
}
```

Important points:

- A static block runs as part of class initialization.
- It runs once per class initialization by a particular class loader.
- Static blocks execute in textual order.
- They are useful for complex static initialization.
"""
            },
            {
                "heading": "7. Multiple Static Blocks",
                "body": """
A class can contain multiple static blocks.

They execute in the order in which they appear in the class.

Example:

```java
class Demo {
    static {
        System.out.println("Block 1");
    }

    static {
        System.out.println("Block 2");
    }
}
```

Output:

```text
Block 1
Block 2
```
"""
            },
            {
                "heading": "8. Static Nested Classes",
                "body": """
Java allows a class to be declared static when it is a member of another class.

Example:

```java
class Outer {
    static class Inner {
        void show() {
            System.out.println("Static nested class");
        }
    }
}
```

Creation:

```java
Outer.Inner obj = new Outer.Inner();
obj.show();
```

A static nested class does not require an instance of the enclosing class to be created.

A top-level class cannot be declared static.
"""
            },
            {
                "heading": "9. Static vs Instance Variables",
                "body": """
| Static variable | Instance variable |
|---|---|
| Belongs to class | Belongs to object |
| Shared class-level copy | Separate copy per object |
| Declared with static | Declared without static |
| Can use class name for access | Usually accessed through object |
| Exists as part of class initialization and lifecycle | Exists as part of object state |
"""
            },
            {
                "heading": "10. Static vs Instance Methods",
                "body": """
| Static method | Instance method |
|---|---|
| Belongs to class | Belongs to object |
| Called through class name | Called through object |
| No current this reference | Has current this reference |
| Direct access to static members | Can access instance and static members |
| Cannot directly access instance members | Can access instance members |
"""
            },
            {
                "heading": "11. Static and Final Together",
                "body": """
The combination `static final` is commonly used for class-level constants.

Example:

```java
class MathConstants {
    static final double PI = 3.141592653589793;
}
```

Access:

```java
System.out.println(MathConstants.PI);
```

The field is shared at class level and cannot be reassigned after initialization.

The value of a reference-type static final field cannot be changed to another reference, but the referenced object may still be mutable.
"""
            },
            {
                "heading": "12. Static Members and Inheritance",
                "body": """
Static methods are inherited when accessible, but they are not overridden in the polymorphic instance-method sense. A subclass can hide an inherited static method by declaring a matching static method.

Example:

```java
class Parent {
    static void show() {
        System.out.println("Parent");
    }
}

class Child extends Parent {
    static void show() {
        System.out.println("Child");
    }
}
```

The selected static method depends on the compile-time type used for the method invocation, not on runtime object dispatch.
"""
            },
            {
                "heading": "13. The main Method",
                "body": """
The conventional Java application entry point is:

```java
public static void main(String[] args)
```

- `public`: The launcher can access the method.
- `static`: It can be invoked without creating an instance of the class.
- `void`: It does not return a value.
- `main`: The method name.
- `String[] args`: Command-line arguments.

Modern Java also supports additional launcher features, but this is the standard form taught in introductory Java courses.
"""
            },
            {
                "heading": "14. Static Import",
                "body": """
Static import allows accessible static members to be used without qualifying them with the class name.

Example:

```java
import static java.lang.Math.PI;
import static java.lang.Math.sqrt;

class Main {
    public static void main(String[] args) {
        System.out.println(PI);
        System.out.println(sqrt(25));
    }
}
```

Static import can make code shorter, but excessive use may reduce readability.
"""
            },
            {
                "heading": "15. Common Exam Points",
                "body": """
- Static variables are shared at class level.
- Static methods cannot directly access instance members.
- The this keyword is not available in static methods.
- Static blocks execute during class initialization.
- Multiple static blocks execute in textual order.
- Static nested classes do not need an enclosing class object.
- Top-level classes cannot be declared static.
- Static methods are hidden, not overridden.
- static final is commonly used for constants.
- The conventional main method is static.
"""
            }
        ],
        "code": """class Student {
    int rollNumber;
    static String college = "BBAU";
    static int count = 0;

    Student(int rollNumber) {
        this.rollNumber = rollNumber;
        count++;
    }

    void display() {
        System.out.println("Roll Number: " + rollNumber);
        System.out.println("College: " + college);
    }

    static void showCount() {
        System.out.println("Total Students: " + count);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student(101);
        Student s2 = new Student(102);

        s1.display();
        s2.display();

        Student.showCount();
    }
}""",
        "output": """Roll Number: 101
College: BBAU
Roll Number: 102
College: BBAU
Total Students: 2""",
        "diagram": """digraph Static {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Student Class"];
    B [label="Static college"];
    C [label="Static count"];
    D [label="Object s1\\nrollNumber = 101"];
    E [label="Object s2\\nrollNumber = 102"];

    A -> B;
    A -> C;
    A -> D;
    A -> E;
}""",
        "related": [
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects"),
            ("Methods in Java", "methods"),
            ("this Keyword", "this_keyword"),
            ("Garbage Collection", "garbage_collection")
        ],
        "exam_points": [
            "Static members belong to the class.",
            "A static variable has one shared class-level copy.",
            "Static methods can be called using the class name.",
            "Static methods cannot directly access instance members.",
            "Static methods cannot use this or super as current-instance references.",
            "Static blocks execute during class initialization.",
            "Multiple static blocks execute in textual order.",
            "Static nested classes do not require an enclosing class object.",
            "A top-level class cannot be static.",
            "Static methods are hidden rather than overridden.",
            "static final fields are commonly used as constants.",
            "The conventional main method is static."
        ]
    }
}
