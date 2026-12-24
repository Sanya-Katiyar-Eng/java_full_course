
NOTES = {
    "interfaces": {
        "title": "Interfaces in Java",
        "unit": "Unit III - Advanced Java",

        "sections": [
            {
                "heading": "1. Introduction to Interfaces",
                "body": '''
An **interface** in Java is a reference type that defines a contract which implementing classes must follow.

It specifies what a class must do, rather than describing exactly how the class must do it.

An interface is declared using the `interface` keyword.

**Syntax:**

```java
interface InterfaceName {
    // constants
    // abstract methods
}
```

A class uses the `implements` keyword to implement an interface.

**Important points:**
- An interface cannot be instantiated directly.
- A class can implement multiple interfaces.
- Interface methods declared without a body are implicitly `public abstract`.
- Variables declared in an interface are implicitly `public static final`.
- An interface can contain abstract, default, static and private methods.
'''
            },
            {
                "heading": "2. Implementing an Interface",
                "body": '''
A class implements an interface using the `implements` keyword.

The implementing class must provide implementations for all inherited abstract methods unless the class itself is declared abstract.

**Syntax:**

```java
class ClassName implements InterfaceName {
    // method implementations
}
```

One interface can be implemented by multiple classes. Each class can provide its own implementation.

This supports abstraction and allows different classes to follow the same contract.
'''
            },
            {
                "heading": "3. Multiple Interfaces",
                "body": '''
Java does not support multiple inheritance through classes, but a class can implement multiple interfaces.

**Syntax:**

```java
class MyClass implements InterfaceA, InterfaceB {
    // implement methods of both interfaces
}
```

This allows one class to acquire contracts from multiple interfaces.

**Remember:**
- A class can extend only one class.
- A class can implement multiple interfaces.
- An interface can extend multiple interfaces.
'''
            },
            {
                "heading": "4. Interface Inheritance",
                "body": '''
An interface can inherit another interface using the `extends` keyword.

**Syntax:**

```java
interface A {
    void methodA();
}

interface B extends A {
    void methodB();
}
```

A class implementing interface `B` must implement both `methodA()` and `methodB()`.

An interface can extend more than one interface:

```java
interface C extends A, B {
}
```
'''
            },
            {
                "heading": "5. Default Methods",
                "body": '''
A default method is an interface method that has a method body.

It was introduced in Java 8.

Default methods allow interfaces to provide a common implementation while still allowing implementing classes to override that implementation.

**Syntax:**

```java
interface Printable {
    default void printMessage() {
        System.out.println("Default message");
    }
}
```

A class implementing `Printable` can use the default method directly or override it.
'''
            },
            {
                "heading": "6. Static Methods in Interfaces",
                "body": '''
An interface can contain static methods with a method body.

Static interface methods belong to the interface itself and are called using the interface name.

**Example:**

```java
interface Calculator {
    static int add(int a, int b) {
        return a + b;
    }
}
```

Method call:

```java
int result = Calculator.add(10, 20);
```

A static interface method is not inherited as an instance method by implementing classes.
'''
            },
            {
                "heading": "7. Private Methods in Interfaces",
                "body": '''
Java 9 introduced private methods in interfaces.

They are used to share common code between default and static methods inside the same interface.

Private interface methods:
- Must have a method body.
- Cannot be called directly by implementing classes.
- Help avoid repeated code inside an interface.
'''
            },
            {
                "heading": "8. Interface vs Abstract Class",
                "body": '''
| Feature | Interface | Abstract Class |
|---|---|---|
| Declaration | `interface` | `abstract class` |
| Inheritance | Multiple interfaces can be implemented | A class extends one class |
| Variables | Public, static and final by default | Can have instance and static variables |
| Constructors | Cannot have constructors | Can have constructors |
| Methods | Abstract, default, static and private methods | Abstract and concrete methods |
| Object creation | Cannot instantiate directly | Cannot instantiate directly |

**Exam point:** Use an interface when different classes need to follow a common contract. Use an abstract class when related classes need to share state or common implementation.
'''
            }
        ],

        "code": '''interface Printable {
    void print();

    default void showMessage() {
        System.out.println("Default interface method");
    }

    static void information() {
        System.out.println("Printable Interface");
    }
}

interface Scannable {
    void scan();
}

class Machine implements Printable, Scannable {

    public void print() {
        System.out.println("Printing document");
    }

    public void scan() {
        System.out.println("Scanning document");
    }
}

public class Main {
    public static void main(String[] args) {

        Machine m = new Machine();

        m.print();
        m.scan();
        m.showMessage();

        Printable.information();
    }
}''',

        "output": '''Printing document
Scanning document
Default interface method
Printable Interface''',

        "diagram": '''Interface Printable       Interface Scannable
        |                         |
        |                         |
        +-----------+-------------+
                    |
                    v
              Machine Class
                    |
          Implements both interfaces''',

        "related": [
            ("OOP Introduction", "oop_intro"),
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects")
        ],

        "exam_points": [
            "An interface is declared using the interface keyword.",
            "A class implements an interface using implements.",
            "An interface can extend multiple interfaces.",
            "A class can implement multiple interfaces.",
            "Interface variables are public, static and final by default.",
            "Abstract interface methods are public and abstract by default.",
            "Default methods were introduced in Java 8.",
            "Static methods in interfaces were introduced in Java 8.",
            "Private methods in interfaces were introduced in Java 9.",
            "An interface cannot be instantiated directly.",
            "A class implementing an interface must implement its abstract methods unless it is abstract.",
            "A class can extend one class and implement multiple interfaces."
        ]
    }
}
