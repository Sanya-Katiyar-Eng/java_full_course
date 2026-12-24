
NOTES = {
    "oop_intro": {
        "title": "Introduction to Object-Oriented Programming",
        "unit": "Unit II — Object-Oriented Programming",

        "sections": [
            {
                "heading": "1. What is Object-Oriented Programming?",
                "body": """
**Object-Oriented Programming (OOP)** is a programming
paradigm in which programs are designed using objects
that contain data and methods.

An object represents an entity. It combines:

- **Data:** Information or properties of an object.
- **Methods:** Actions or behaviours performed by an object.

For example, consider a Student.

Its data may include:

- Name
- Roll number
- Age
- Marks

Its methods may include:

- displayDetails()
- calculateResult()
- updateMarks()

In OOP, data and the operations related to that data
are organized together.

**Simple definition:** OOP is a programming approach
based on classes and objects.

Java strongly supports object-oriented programming,
although it is not a purely object-oriented language
because it also supports primitive data types and
static members.
"""
            },
            {
                "heading": "2. Why Do We Need OOP?",
                "body": """
Before understanding OOP, consider a program that
manages information about hundreds of students.

In a simple procedural approach, data and functions
may be maintained separately. As the program grows,
managing and updating the code can become difficult.

OOP helps organize such programs into smaller,
independent and reusable components.

**Problems OOP helps address:**

1. Code duplication: Common functionality can be reused.
2. Complex programs: Large systems can be divided into
   classes and objects.
3. Data protection: Access to data can be controlled.
4. Maintenance: Changes can be localized to relevant
   classes.
5. Extensibility: New classes can be created from
   existing classes through inheritance.
6. Real-world modelling: Entities can be represented
   using objects.

**Example:**

A college management system can contain:

- Student class
- Teacher class
- Course class
- Department class
- Result class

Each class manages the data and operations related
to its responsibility.
"""
            },
            {
                "heading": "3. Procedural Programming vs OOP",
                "body": """
Procedural Programming focuses on procedures or
functions that perform operations on data.

Object-Oriented Programming focuses on objects that
combine data and related methods.

| Basis | Procedural Programming | OOP |
|---|---|---|
| Main focus | Functions and procedures | Objects and classes |
| Approach | Generally top-down | Often bottom-up |
| Data and functions | Usually organized separately | Combined in objects |
| Data security | Depends on language and design | Supports encapsulation |
| Reusability | Functions can be reused | Classes and inheritance support reuse |
| Maintenance | Can become difficult in large systems | Can be easier with good class design |
| Examples | C (commonly taught as procedural) | Java, C++ |

**Important clarification:**

Procedural programming does not mean that data can
never be protected. It means the programming style
primarily organizes the solution around procedures.

Similarly, OOP does not automatically guarantee
security or good design. Proper implementation is
necessary.
"""
            },
            {
                "heading": "4. Basic Terminology of OOP",
                "body": """
To understand OOP, learn these fundamental terms.

**A. Class**

A class is a blueprint or template used to create
objects.

It defines the properties and behaviours that its
objects can have.

Example: Student is a class.

The complete explanation of class declaration,
members and syntax will be covered in the next lesson.

**B. Object**

An object is an instance of a class.

For example, a particular student with a name,
roll number and marks can be represented by an object.

An object generally has:

- State: Its current data or values.
- Behaviour: Its actions or methods.
- Identity: Its distinct identity as an object.

**C. Attributes / Fields**

Attributes describe the properties or data of an object.

In Java, these are commonly represented using fields
or instance variables.

Example: name, age and rollNumber.

**D. Methods**

Methods define the behaviour or operations of an object.

Example: displayDetails() and calculateResult().

**E. Message Passing**

Objects can communicate by invoking methods on other
objects and passing arguments.

Example:

```java
student.displayDetails();
```

Here, a method is invoked on the student object.

**F. State**

The state of an object is represented by the current
values of its fields.

**G. Behaviour**

Behaviour describes what an object can do through
its methods.

**H. Identity**

Identity distinguishes one object from another,
even if both objects contain identical field values.
"""
            },
            {
                "heading": "5. Four Main Pillars of OOP",
                "body": """
The four widely recognized pillars of OOP are
Encapsulation, Abstraction, Inheritance and Polymorphism.

**1. Encapsulation**

Encapsulation means combining data and the methods
that operate on that data within a class, while
controlling access to the internal state.

Java supports this through classes and access modifiers.

Example idea:

A BankAccount class keeps its balance private and
provides methods such as deposit() and withdraw().

Benefits:

- Controls access to data.
- Helps maintain valid object states.
- Reduces unwanted direct modification.

**2. Abstraction**

Abstraction means exposing essential functionality
while hiding unnecessary implementation details.

Example:

A user drives a car using the steering wheel,
accelerator and brakes without needing to understand
every internal engine mechanism.

Java supports abstraction through abstract classes
and interfaces.

**3. Inheritance**

Inheritance allows one class to acquire and extend
the accessible properties and behaviours of another
class.

Example:

A Dog class can extend an Animal class.

Benefits:

- Code reuse.
- Class hierarchy.
- Easier extension of existing designs.

**4. Polymorphism**

Polymorphism means one interface or common reference
can represent different forms of behaviour.

Two important forms in Java are:

- Compile-time polymorphism: Method overloading.
- Runtime polymorphism: Method overriding with
  dynamic method dispatch.

These four pillars will each receive a dedicated
detailed lesson later.
"""
            },
            {
                "heading": "6. Other Important OOP Concepts",
                "body": """
Apart from the four pillars, several concepts help
explain how object-oriented systems work.

**A. Dynamic Binding**

Dynamic binding means that the method implementation
to execute is determined at runtime.

It is important in runtime polymorphism when an
overridden instance method is called.

**B. Modularity**

A large program can be divided into separate classes
with specific responsibilities.

**C. Reusability**

Existing classes and methods can be reused instead
of writing the same functionality repeatedly.

**D. Association**

Association represents a relationship between
independent objects.

Example: A teacher teaches students.

**E. Aggregation**

Aggregation is a whole-part relationship in which
the part can exist independently of the whole.

Example: A department has teachers, but a teacher
can exist independently of a particular department.

**F. Composition**

Composition is a stronger whole-part relationship
in which the part's lifecycle is generally managed
by the whole.

Example: A house contains rooms as its constituent
parts in a typical composition model.

Association, aggregation and composition will be
studied with Java examples in a dedicated lesson.
"""
            },
            {
                "heading": "7. Advantages of OOP",
                "body": """
1. **Modularity:** Programs can be divided into classes.
2. **Reusability:** Existing code can be reused.
3. **Maintainability:** Well-designed classes are easier
   to update and maintain.
4. **Extensibility:** New functionality can be added.
5. **Data protection:** Encapsulation controls access.
6. **Abstraction:** Internal implementation details
   can be hidden behind clear interfaces.
7. **Real-world modelling:** Objects can represent
   real-world entities and relationships.
8. **Polymorphism:** Common interfaces can support
   different implementations.
"""
            },
            {
                "heading": "8. Limitations of OOP",
                "body": """
OOP is useful, but it is not the best solution for
every programming problem.

Some limitations include:

1. Additional design effort is required.
2. Small programs may become unnecessarily complex
   if too many classes are created.
3. Object creation and management can introduce
   memory and performance overhead.
4. Poor class design can make a system difficult
   to understand.
5. Deep inheritance hierarchies can create tight
   dependencies between classes.

**Important:** Good programming requires choosing
an appropriate design, not using OOP everywhere.
"""
            },
            {
                "heading": "9. OOP in Java",
                "body": """
Java provides several language features that support
object-oriented programming.

| OOP concept | Java support |
|---|---|
| Class and object | class declarations and object creation |
| Encapsulation | Classes and access modifiers |
| Abstraction | Abstract classes and interfaces |
| Inheritance | extends keyword |
| Interface implementation | implements keyword |
| Polymorphism | Overloading and overriding |
| Dynamic binding | Runtime method dispatch |

Java also supports:

- Packages for organizing related classes.
- Access modifiers for controlling visibility.
- Constructors for object initialization.
- The `Object` class as the root superclass of
  ordinary Java class hierarchies.

**Important distinction:**

Java does not support multiple inheritance of classes.
However, a class can implement multiple interfaces.

The complete rules of inheritance and interfaces
will be explained in their respective lessons.
"""
            },
            {
                "heading": "10. OOP Practical Example",
                "body": """
The following example introduces a class and two
objects. We will study the complete class and object
syntax in the next lesson.

Observe that two objects can use the same class
definition while storing different data.
"""
            },
            {
                "heading": "11. Important Exam Points",
                "body": """
- OOP stands for Object-Oriented Programming.
- OOP organizes programs around classes and objects.
- A class is a blueprint for creating objects.
- An object is an instance of a class.
- State represents the current data of an object.
- Behaviour represents the operations of an object.
- Identity distinguishes one object from another.
- Encapsulation combines data and related methods
  and controls access to internal state.
- Abstraction hides unnecessary implementation details.
- Inheritance supports extending existing classes.
- Polymorphism allows different forms of behaviour.
- Method overloading is compile-time polymorphism.
- Runtime method overriding uses dynamic dispatch.
- Java supports multiple interfaces but not multiple
  inheritance of classes.
- Java is not purely object-oriented because it
  includes primitive types and static members.
"""
            }
        ],

        "code": """class Student {
    String name;
    int rollNumber;

    void displayDetails() {
        System.out.println("Name: " + name);
        System.out.println("Roll Number: " + rollNumber);
    }
}

public class Main {
    public static void main(String[] args) {

        // Creating first object
        Student student1 = new Student();

        student1.name = "Sanya";
        student1.rollNumber = 101;

        // Creating second object
        Student student2 = new Student();

        student2.name = "Aman";
        student2.rollNumber = 102;

        // Calling methods on objects
        student1.displayDetails();

        System.out.println();

        student2.displayDetails();
    }
}""",

        "output": """Name: Sanya
Roll Number: 101

Name: Aman
Roll Number: 102""",

        "diagram": """digraph OOP {
    rankdir=TB;
    graph [bgcolor="transparent"];
    node [shape=box, style="rounded,filled", fillcolor="#EDE9FE", color="#7C3AED", fontname="Arial"];

    A [label="Object-Oriented Programming"];
    B [label="Classes"];
    C [label="Objects"];
    D [label="Encapsulation"];
    E [label="Abstraction"];
    F [label="Inheritance"];
    G [label="Polymorphism"];

    A -> B;
    A -> C;
    A -> D;
    A -> E;
    A -> F;
    A -> G;

    B -> H [label="Blueprint"];
    H [label="Defines fields and methods"];

    C -> I [label="Instances"];
    I [label="State + Behaviour + Identity"];
}""",

        "related": [
            ("Data Types", "data_types"),
            ("Variables, Constants and Literals", "variables"),
            ("Structure of First Java Program", "first_program")
        ],

        "exam_points": [
            "OOP stands for Object-Oriented Programming.",
            "A class is a blueprint for objects.",
            "An object is an instance of a class.",
            "The four pillars are Encapsulation, Abstraction, Inheritance and Polymorphism.",
            "State represents the data of an object.",
            "Behaviour represents the methods of an object.",
            "Identity distinguishes objects.",
            "Java supports single inheritance of classes.",
            "Java supports multiple interface implementation.",
            "Method overloading is compile-time polymorphism.",
            "Method overriding supports runtime polymorphism.",
            "Java is not a purely object-oriented language."
        ]
    }
}
