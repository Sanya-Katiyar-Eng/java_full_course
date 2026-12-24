
NOTES = {
    "constructors": {
        "title": "Constructors in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a Constructor?",
                "body": """
A **constructor** is a special member of a class used to initialize objects.

It executes when an object is created using an object creation expression.

Important characteristics:

- Its name must be the same as the class name.
- It has no return type, not even void.
- It executes during object creation.
- It can accept parameters.
- Constructors can be overloaded.
- Constructors are not inherited.
- A constructor cannot be declared static, final or abstract.

Example:

```java
class Student {
    Student() {
        System.out.println("Object initialized");
    }
}
```
"""
            },
            {
                "heading": "2. Constructor Syntax",
                "body": """
General syntax:

```java
class ClassName {
    ClassName() {
        // Initialization statements
    }
}
```

Example:

```java
class Student {
    int rollNumber;

    Student() {
        rollNumber = 101;
    }
}
```

When an object is created, the constructor initializes its fields.
"""
            },
            {
                "heading": "3. Types of Constructors",
                "body": """
Constructors are commonly classified as:

1. **Default constructor:** A no-argument constructor provided automatically by the compiler only when the class declares no constructor.
2. **No-argument constructor:** A constructor explicitly written by the programmer without parameters.
3. **Parameterized constructor:** A constructor that accepts parameters.

Example:

```java
class Student {
    Student() {
        System.out.println("No-argument constructor");
    }

    Student(int rollNumber) {
        System.out.println(rollNumber);
    }
}
```

The first constructor is programmer-defined. It is not the compiler-provided default constructor.
"""
            },
            {
                "heading": "4. Compiler-Provided Default Constructor",
                "body": """
If a class declares no constructor at all, the compiler provides a default no-argument constructor.

Example:

```java
class Student {
    int rollNumber;
}
```

The compiler supplies a no-argument constructor equivalent in effect to:

```java
Student() {
    super();
}
```

Important exam point:

If you declare any constructor yourself, the compiler does not automatically provide another default constructor.

Example:

```java
class Student {
    Student(int number) {
        System.out.println(number);
    }
}

// new Student(); // Compile-time error
```
"""
            },
            {
                "heading": "5. No-Argument Constructor",
                "body": """
A no-argument constructor does not accept parameters.

Example:

```java
class Student {
    String name;

    Student() {
        name = "Unknown";
    }
}
```

It can be used to initialize an object with predefined or default application-specific values.
"""
            },
            {
                "heading": "6. Parameterized Constructor",
                "body": """
A parameterized constructor accepts values during object creation.

Example:

```java
class Student {
    String name;
    int rollNumber;

    Student(String n, int r) {
        name = n;
        rollNumber = r;
    }
}
```

Object creation:

```java
Student s1 = new Student("Aman", 101);
```

The supplied values are used to initialize the object's fields.
"""
            },
            {
                "heading": "7. Constructor Overloading",
                "body": """
Constructor overloading means defining multiple constructors in the same class with different parameter lists.

Example:

```java
class Student {
    Student() {
        System.out.println("No arguments");
    }

    Student(String name) {
        System.out.println(name);
    }

    Student(String name, int rollNumber) {
        System.out.println(name + " " + rollNumber);
    }
}
```

The compiler selects an applicable constructor according to the arguments supplied.
"""
            },
            {
                "heading": "8. The this Keyword in Constructors",
                "body": """
The `this` keyword refers to the current object.

It is often used to distinguish instance variables from constructor parameters.

```java
class Student {
    int rollNumber;

    Student(int rollNumber) {
        this.rollNumber = rollNumber;
    }
}
```

Here:

- `this.rollNumber` refers to the instance field.
- `rollNumber` refers to the constructor parameter.

The detailed uses of this are covered in the dedicated this Keyword chapter.
"""
            },
            {
                "heading": "9. Constructor Chaining using this()",
                "body": """
Constructor chaining means calling one constructor from another constructor.

The `this()` statement calls another constructor in the same class.

Example:

```java
class Student {
    Student() {
        this(101);
        System.out.println("No-argument constructor");
    }

    Student(int number) {
        System.out.println("Roll: " + number);
    }
}
```

Output:

```text
Roll: 101
No-argument constructor
```

Important rules:

- `this()` must be the first statement in a constructor.
- A constructor cannot directly or indirectly call itself in a cycle.
- A constructor can contain either an explicit `this()` or an explicit `super()` invocation, not both.
"""
            },
            {
                "heading": "10. Calling a Parent Constructor using super()",
                "body": """
The `super()` constructor invocation calls a constructor of the direct superclass.

Example:

```java
class Animal {
    Animal() {
        System.out.println("Animal constructor");
    }
}

class Dog extends Animal {
    Dog() {
        super();
        System.out.println("Dog constructor");
    }
}
```

Output:

```text
Animal constructor
Dog constructor
```

When a constructor does not explicitly invoke another constructor, Java inserts an appropriate no-argument superclass constructor invocation where the language rules permit it.

If the superclass has no accessible no-argument constructor, the subclass must explicitly invoke an appropriate superclass constructor.

In modern Java, flexible constructor bodies have additional rules, but the traditional exam rule is that explicit this() or super() constructor invocation comes first.
"""
            },
            {
                "heading": "11. Constructor Execution Order",
                "body": """
When an object of a subclass is created, initialization follows a defined order.

A simplified traditional sequence is:

1. Memory for the object is allocated and fields receive default values.
2. Superclass initialization and constructor execution take place.
3. Subclass instance field initializers and instance initializer blocks execute in textual order.
4. The remaining subclass constructor body executes.

Superclass initialization is performed before subclass initialization.

Example:

```java
class A {
    A() {
        System.out.println("A constructor");
    }
}

class B extends A {
    B() {
        System.out.println("B constructor");
    }
}
```

Creating `new B()` prints A constructor before B constructor.
"""
            },
            {
                "heading": "12. Constructor vs Method",
                "body": """
| Constructor | Method |
|---|---|
| Initializes an object | Performs an operation |
| Same name as class | Can have any valid method name |
| Has no return type | Has a return type or void |
| Runs during object creation | Runs when called |
| Not inherited | May be inherited subject to rules |
| Can be overloaded | Can be overloaded and overridden where applicable |
| Cannot be static | Can be static or instance |
"""
            },
            {
                "heading": "13. Can a Constructor be Private?",
                "body": """
Yes. A constructor can be private.

A private constructor prevents unrelated external classes from directly creating objects using that constructor.

Example:

```java
class Utility {
    private Utility() {
        System.out.println("Private constructor");
    }
}
```

Private constructors are used in patterns such as singleton implementations and utility classes.

A private constructor can still be accessed from within its declaring class and by permitted nested code.
"""
            },
            {
                "heading": "14. Can Constructors be Inherited or Overridden?",
                "body": """
Constructors are not inherited by subclasses and cannot be overridden.

A subclass constructor must invoke an appropriate superclass constructor, explicitly or implicitly according to Java's constructor rules.

Constructors can be overloaded within their own class.
"""
            },
            {
                "heading": "15. Constructor and Object Initialization",
                "body": """
Before a constructor body executes, instance fields are given default values.

Then superclass construction and the class's initialization process take place.

Example:

```java
class Demo {
    int number;

    Demo() {
        System.out.println(number);
    }
}
```

Output:

```text
0
```

The instance field receives its default value before the constructor body executes.
"""
            },
            {
                "heading": "16. Common Constructor Errors",
                "body": """
**Error 1: Giving a constructor a return type**

```java
void Student() {
}
```

This is a method, not a constructor.

**Error 2: Calling this() after another statement**

```java
Student() {
    System.out.println("Hello");
    this(10); // Invalid traditional constructor invocation position
}
```

**Error 3: Assuming a default constructor always exists**

If a programmer declares a parameterized constructor, the compiler does not automatically supply a no-argument constructor.

**Error 4: Returning a value from a constructor**

Constructors cannot have return statements that return a value.
"""
            },
            {
                "heading": "17. Important Exam Differences",
                "body": """
| Feature | Default constructor | Parameterized constructor |
|---|---|---|
| Provided by | Compiler if no constructor is declared | Programmer |
| Parameters | None | One or more |
| Purpose | Basic initialization | Custom initialization |
| Automatic availability | Conditional | No |

Remember: A programmer-written no-argument constructor and a compiler-provided default constructor are not exactly the same concept.
"""
            }
        ],
        "code": """class Student {
    int rollNumber;
    String name;

    Student() {
        this(101, "Unknown");
        System.out.println("No-argument constructor called");
    }

    Student(int rollNumber, String name) {
        this.rollNumber = rollNumber;
        this.name = name;
        System.out.println("Parameterized constructor called");
    }

    void display() {
        System.out.println("Roll Number: " + rollNumber);
        System.out.println("Name: " + name);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student();
        s1.display();

        System.out.println();

        Student s2 = new Student(102, "Riya");
        s2.display();
    }
}""",
        "output": """Parameterized constructor called
No-argument constructor called
Roll Number: 101
Name: Unknown

Parameterized constructor called
Roll Number: 102
Name: Riya""",
        "diagram": """digraph Constructors {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Object Creation"];
    B [label="Student()"];
    C [label="Student(int, String)"];
    D [label="Initialize Fields"];
    E [label="Object Ready"];

    A -> B;
    A -> C;
    B -> C [label=" this() "];
    C -> D;
    D -> E;
}""",
        "related": [
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects"),
            ("Methods in Java", "methods"),
            ("Method Overloading", "method_overloading"),
            ("this Keyword", "this_keyword"),
            ("Static Members", "static_members")
        ],
        "exam_points": [
            "A constructor has the same name as its class.",
            "A constructor has no return type.",
            "The compiler provides a default constructor only when no constructor is declared.",
            "A programmer-defined no-argument constructor is not necessarily a compiler-provided default constructor.",
            "Constructors can be overloaded.",
            "Constructors are not inherited.",
            "Constructors cannot be overridden.",
            "Constructors can be private.",
            "this() calls another constructor in the same class.",
            "super() calls a constructor of the direct superclass.",
            "An explicit this() or super() constructor invocation must follow applicable constructor-body rules.",
            "A constructor cannot directly or indirectly form a recursive constructor chain.",
            "Instance fields receive default values before constructor execution."
        ]
    }
}
