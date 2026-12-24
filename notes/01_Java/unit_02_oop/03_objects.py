
NOTES = {
    "objects": {
        "title": "Objects in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is an Object?",
                "body": """
An **object** is an instance of a class. It represents a real-world or logical entity containing data and behaviour.

Every object has three important characteristics:

1. **State:** Values stored in its instance variables.
2. **Behaviour:** Operations performed through its methods.
3. **Identity:** Its distinct identity as an object.

Example: A Student object may have name, roll number and marks as its state, while displayDetails() represents its behaviour.
"""
            },
            {
                "heading": "2. Creating an Object",
                "body": """
Objects are commonly created using the `new` keyword.

Syntax:

```java
ClassName referenceName = new ClassName();
```

Example:

```java
Student s1 = new Student();
```

This statement involves three concepts:

- `Student`: Class type.
- `s1`: Reference variable.
- `new Student()`: Creates an object and invokes its constructor.

The reference variable stores a reference to the object, not the complete object itself.
"""
            },
            {
                "heading": "3. Object Declaration, Creation and Initialization",
                "body": """
These are three different operations.

**Declaration:**

```java
Student s1;
```

Declares a reference variable. No Student object is created by this statement.

**Creation:**

```java
s1 = new Student();
```

Creates an object and assigns its reference to s1.

**Initialization:**

```java
s1.name = "Aman";
s1.rollNumber = 101;
```

Assigns values to the object's fields.

They can also be written together:

```java
Student s1 = new Student();
```
"""
            },
            {
                "heading": "4. Accessing Object Members",
                "body": """
The dot (`.`) operator is used to access accessible fields and methods through an object reference.

```java
Student s1 = new Student();

s1.name = "Riya";
s1.display();
```

The member must be accessible according to its access modifier. A private field cannot normally be accessed directly from an unrelated class.
"""
            },
            {
                "heading": "5. Multiple Objects of a Class",
                "body": """
One class can create many objects.

```java
Student s1 = new Student();
Student s2 = new Student();
```

Each object normally has its own copy of instance variables.

Changing the instance field of s1 does not automatically change the corresponding field of s2.

Static fields, however, belong to the class and are shared.
"""
            },
            {
                "heading": "6. Reference Variables",
                "body": """
A reference variable refers to an object.

```java
Student s1 = new Student();
Student s2 = s1;
```

Here, s1 and s2 refer to the same object. They are two references, but there is only one Student object.

If an instance field is changed using s2, the change can also be observed through s1.

Important: Java is always pass-by-value. When an object reference is passed to a method, the value of that reference is copied.
"""
            },
            {
                "heading": "7. Anonymous Objects",
                "body": """
An anonymous object is an object created without storing its reference in a named variable.

Example:

```java
new Student().display();
```

It is useful when an object is required only once.

A reference to an anonymous object is not retained by the expression after the method call, unless it is stored or passed somewhere else.
"""
            },
            {
                "heading": "8. The null Reference",
                "body": """
`null` means that a reference variable does not currently refer to any object.

```java
Student s1 = null;
```

Calling an instance method through a null reference causes a `NullPointerException`.

```java
s1.display(); // NullPointerException
```

A null check can prevent this:

```java
if (s1 != null) {
    s1.display();
}
```
"""
            },
            {
                "heading": "9. Object Memory: Stack and Heap",
                "body": """
In a typical JVM implementation:

- Objects are allocated in heap memory.
- Local reference variables and method execution data are commonly associated with JVM stack frames.
- An instance variable is part of its object.
- Static fields belong to the class.

The exact physical memory layout is JVM implementation-dependent. The important exam concept is that a reference variable and the object it refers to are different things.
"""
            },
            {
                "heading": "10. Object Initialization and Default Values",
                "body": """
When an object is created, its instance fields receive default values before constructor execution.

| Field type | Default value |
|---|---|
| int, byte, short, long | 0 |
| float, double | 0.0 |
| char | '\\u0000' |
| boolean | false |
| Reference type | null |

Constructors can then initialize these fields with meaningful values.

Local variables are different: they must be initialized before use.
"""
            },
            {
                "heading": "11. Object Equality and Identity",
                "body": """
Two references can refer to the same object or to different objects.

The `==` operator compares reference identity when used with object references.

The `equals()` method checks logical equality according to its implementation. The default implementation inherited from Object compares identity.

Example:

```java
Student a = new Student();
Student b = a;

System.out.println(a == b); // true
```

If b is created separately, a == b will normally be false even if their field values are identical.
"""
            },
            {
                "heading": "12. Object Lifecycle",
                "body": """
A simplified object lifecycle:

1. A class is loaded when required.
2. An object is created.
3. Its fields are initialized and its constructor executes.
4. The object is used through references.
5. It may become unreachable when no live references can reach it.
6. The garbage collector may reclaim its memory.

Java does not provide a guaranteed time for garbage collection.
"""
            },
            {
                "heading": "13. Common Errors",
                "body": """
**Using a reference before initialization:**

```java
Student s1;
s1.display(); // Compile-time error
```

**Using a null reference:**

```java
Student s1 = null;
s1.display(); // NullPointerException
```

**Confusing two references with two objects:**

```java
Student a = new Student();
Student b = a;
```

Only one object is created here.
"""
            },
            {
                "heading": "14. Object vs Reference Variable",
                "body": """
| Object | Reference variable |
|---|---|
| Instance of a class | Variable that refers to an object |
| Created using object creation expression | Declared using a reference type |
| Has instance state | Stores a reference value |
| Can be referred to by multiple references | Can refer to an object or null |
"""
            }
        ],
        "code": """class Student {
    int rollNumber;
    String name;

    void display() {
        System.out.println("Roll Number: " + rollNumber);
        System.out.println("Name: " + name);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student();

        s1.rollNumber = 101;
        s1.name = "Aman";

        Student s2 = s1;

        s2.name = "Riya";

        s1.display();

        System.out.println("Same object: " + (s1 == s2));

        Student s3 = new Student();
        s3.rollNumber = 102;
        s3.name = "Rahul";

        s3.display();
    }
}""",
        "output": """Roll Number: 101
Name: Riya
Same object: true
Roll Number: 102
Name: Rahul""",
        "diagram": """digraph Objects {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    A [label="Class: Student"];
    B [label="Reference: s1"];
    C [label="Reference: s2"];
    D [label="Student Object\\nrollNumber = 101\\nname = Riya"];
    E [label="Reference: s3"];
    F [label="Another Student Object"];

    A -> D [label=" creates "];
    B -> D [label=" refers to "];
    C -> D [label=" refers to "];
    A -> F [label=" creates "];
    E -> F [label=" refers to "];
}""",
        "related": [
            ("Introduction to Object-Oriented Programming", "oop_intro"),
            ("Classes in Java", "classes"),
            ("Methods in Java", "methods"),
            ("Constructors", "constructors"),
            ("Garbage Collection", "garbage_collection")
        ],
        "exam_points": [
            "An object is an instance of a class.",
            "Objects have state, behaviour and identity.",
            "The new keyword is commonly used to create objects.",
            "A reference variable is not the object itself.",
            "Multiple references can point to the same object.",
            "The == operator compares reference identity.",
            "The equals() method checks logical equality according to its implementation.",
            "A null reference does not refer to an object.",
            "Calling an instance method through null causes NullPointerException.",
            "Objects are allocated in heap memory in typical JVM implementations.",
            "Java uses pass-by-value.",
            "Object memory reclamation is handled by garbage collection."
        ]
    }
}
