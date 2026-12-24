
NOTES = {
    "classes": {
        "title": "Classes in Java",
        "unit": "Unit II — Object-Oriented Programming",
        "sections": [
            {
                "heading": "1. What is a Class?",
                "body": """
A **class** is a blueprint or template used to create objects in Java.

It defines the data and behaviour that objects of that class can have.

- Data is represented by variables (fields).
- Behaviour is represented by methods.
- A class can also contain constructors, blocks and nested classes.

For example, `Student` can be a class that defines student details and operations.
"""
            },
            {
                "heading": "2. Syntax of a Class",
                "body": """
General syntax:

```java
class ClassName {
    // Fields
    // Constructors
    // Methods
}
```

Example:

```java
class Student {
    int rollNumber;
    String name;

    void display() {
        System.out.println(name);
    }
}
```

Here, `Student` is the class name, `rollNumber` and `name` are fields, and `display()` is a method.
"""
            },
            {
                "heading": "3. Members of a Class",
                "body": """
A Java class can contain several members:

1. **Fields:** Store the state or data of objects.
2. **Methods:** Define the behaviour or operations.
3. **Constructors:** Initialize objects when they are created.
4. **Initializer blocks:** Execute initialization code.
5. **Nested classes:** Classes declared inside another class.

Example:

```java
class Employee {
    int id;                     // Field

    Employee() {                // Constructor
        id = 101;
    }

    void showDetails() {        // Method
        System.out.println(id);
    }
}
```
"""
            },
            {
                "heading": "4. Declaring Fields",
                "body": """
Fields are variables declared inside a class but outside methods, constructors and blocks.

Example:

```java
class Car {
    String brand;
    int speed;
}
```

`brand` and `speed` are instance fields.

Fields can also be declared with `static`, in which case they belong to the class rather than each individual object.

The difference between local, instance and static variables is explained in the Variable Scope and Static Members lessons.
"""
            },
            {
                "heading": "5. Defining Methods",
                "body": """
Methods define the operations that objects can perform.

General syntax:

```java
returnType methodName(parameters) {
    // Statements
}
```

Example:

```java
class Calculator {
    int add(int a, int b) {
        return a + b;
    }
}
```

Here:

- `int` is the return type.
- `add` is the method name.
- `a` and `b` are parameters.
- `return` sends the result back to the caller.
"""
            },
            {
                "heading": "6. Creating Objects from a Class",
                "body": """
A class is a blueprint. An object is an actual instance created from that blueprint.

An object can be created using the `new` keyword.

```java
Student s1 = new Student();
```

This statement:

1. Declares a reference variable `s1`.
2. Creates a new `Student` object using `new`.
3. Assigns the object reference to `s1`.

A class can be used to create multiple objects. Each object normally has its own copy of instance fields.
"""
            },
            {
                "heading": "7. Accessing Class Members",
                "body": """
The dot (`.`) operator is used to access accessible members through an object reference.

Example:

```java
Student s1 = new Student();
s1.name = "Aman";
s1.display();
```

Here, the object reference `s1` accesses the field `name` and method `display()`.

Access depends on the member's access modifier. Private members cannot be accessed directly from unrelated external classes.
"""
            },
            {
                "heading": "8. Access Modifiers in Classes",
                "body": """
Java provides access modifiers to control visibility.

**For top-level classes:**

- `public`: Accessible from other packages when the class is accessible.
- No modifier (package-private): Accessible within the same package.

A top-level class cannot be declared `private` or `protected`.

**For class members:**

- `public`: Accessible wherever the class and member are accessible.
- `protected`: Accessible within the same package and through subclass access rules.
- No modifier: Accessible within the same package.
- `private`: Accessible only within the declaring top-level class, including its nested types under Java's access rules.

Encapsulation and access modifiers will be studied in more detail in the OOP lessons.
"""
            },
            {
                "heading": "9. Class and Object Relationship",
                "body": """
A class defines the common structure and behaviour. Objects are individual instances created from it.

For example, a `Student` class may define `name` and `rollNumber`. Different student objects can hold different values.

```java
Student s1 = new Student();
Student s2 = new Student();
```

Both objects belong to the same class, but their instance data can be different.
"""
            },
            {
                "heading": "10. Important Rules of Classes",
                "body": """
- A class name should follow Java identifier rules.
- Java class names conventionally use PascalCase.
- A class can contain fields and methods.
- A class can have multiple constructors.
- A class can create many objects.
- A Java source file can contain multiple top-level classes, but at most one can be public.
- If a public top-level class exists, its name must match the source filename.
- A class that is not declared public has package-private access.
- Java does not support multiple inheritance of classes.
"""
            },
            {
                "heading": "11. Real-Life Example",
                "body": """
Consider a mobile phone.

A `Mobile` class can define:

- Fields: brand, model and price.
- Methods: call(), sendMessage() and displayDetails().

Individual phones created from the `Mobile` class can have different brands, models and prices.

This is how classes help organize related data and behaviour in object-oriented programming.
"""
            },
            {
                "heading": "12. Class vs Object",
                "body": """
| Class | Object |
|---|---|
| Blueprint or template | Instance of a class |
| Defines fields and methods | Holds actual instance state |
| Declared using `class` | Commonly created using `new` |
| Logical definition | Runtime entity |
| One class can create many objects | Each object is an instance of a class |
"""
            }
        ],
        "code": """class Student {
    int rollNumber;
    String name;

    void displayDetails() {
        System.out.println("Roll Number: " + rollNumber);
        System.out.println("Name: " + name);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student();
        Student s2 = new Student();

        s1.rollNumber = 101;
        s1.name = "Aman";

        s2.rollNumber = 102;
        s2.name = "Riya";

        s1.displayDetails();
        System.out.println();

        s2.displayDetails();
    }
}""",
        "output": """Roll Number: 101
Name: Aman

Roll Number: 102
Name: Riya""",
        "diagram": """digraph ClassObject {
    graph [rankdir=TB, bgcolor="transparent"];
    node [shape=record, style="filled", fillcolor="#263449", fontcolor="white", color="#7C9CCB"];
    edge [color="#9CA3AF"];

    C [label="{Student Class|Fields: rollNumber, name|Method: displayDetails()}"];
    O1 [label="{Object s1|rollNumber = 101|name = Aman}"];
    O2 [label="{Object s2|rollNumber = 102|name = Riya}"];

    C -> O1 [label=" creates "];
    C -> O2 [label=" creates "];
}""",
        "related": [
            ("Introduction to Object-Oriented Programming", "oop_intro"),
            ("Objects in Java", "objects"),
            ("Methods in Java", "methods"),
            ("Constructors", "constructors"),
            ("Variable Scope", "scope")
        ],
        "exam_points": [
            "A class is a blueprint for creating objects.",
            "An object is an instance of a class.",
            "Fields store data and methods define behaviour.",
            "The new keyword is commonly used to create objects.",
            "The dot operator accesses accessible object members.",
            "A top-level class can be public or package-private.",
            "A public top-level class name must match the filename.",
            "Java does not support multiple inheritance of classes.",
            "One class can create multiple objects.",
            "Instance fields can have different values in different objects."
        ]
    }
}
