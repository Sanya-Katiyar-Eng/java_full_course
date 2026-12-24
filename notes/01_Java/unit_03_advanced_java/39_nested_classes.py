
NOTES = {
    "nested_classes": {
        "title": "Nested Classes in Java",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
A class declared inside another class is called a nested class.

Nested classes help logically group related classes and improve encapsulation.

Java has two main categories:

1. Static nested class.
2. Inner class (non-static nested class).
"""
            },
            {
                "heading": "2. Static Nested Class",
                "text": """
A static nested class is declared using the static keyword inside another class.

It does not require an object of the outer class.

Example:

class Outer {
    static int value = 100;

    static class Nested {
        void display() {
            System.out.println(value);
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Outer.Nested obj = new Outer.Nested();
        obj.display();
    }
}

Output:
100
"""
            },
            {
                "heading": "3. Non-Static Inner Class",
                "text": """
A non-static class declared inside another class is called an inner class.

It requires an object of the outer class.

Example:

class Outer {
    int value = 50;

    class Inner {
        void display() {
            System.out.println(value);
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Outer outer = new Outer();
        Outer.Inner inner = outer.new Inner();

        inner.display();
    }
}

Output:
50
"""
            },
            {
                "heading": "4. Local Inner Class",
                "text": """
A class declared inside a method or block is called a local inner class.

It can access local variables that are final or effectively final.

Example:

class Outer {
    void show() {
        int number = 10;

        class Local {
            void display() {
                System.out.println(number);
            }
        }

        Local obj = new Local();
        obj.display();
    }
}

public class Main {
    public static void main(String[] args) {
        new Outer().show();
    }
}

Output:
10
"""
            },
            {
                "heading": "5. Anonymous Inner Class",
                "text": """
An anonymous inner class is a class without a name.

It is generally used for one-time implementation of an interface or extension of a class.

Example:

interface Greeting {
    void sayHello();
}

public class Main {
    public static void main(String[] args) {
        Greeting obj = new Greeting() {
            public void sayHello() {
                System.out.println("Hello Java");
            }
        };

        obj.sayHello();
    }
}

Output:
Hello Java
"""
            },
            {
                "heading": "6. Comparison",
                "text": """
Static nested class:
- Declared using static.
- Does not require an outer object.
- Directly accesses outer class static members.

Member inner class:
- Non-static.
- Requires an outer object.
- Can access outer class members.

Local inner class:
- Declared inside a method or block.

Anonymous inner class:
- Has no declared name.
- Useful for one-time implementation.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- A nested class is declared inside another class.
- Only nested classes can be declared static; a top-level class cannot be static.
- A static nested class does not need an outer object.
- An inner class can access private members of its outer class.
- Local inner classes are declared inside methods or blocks.
- Anonymous classes have no explicit class name.
"""
            }
        ],
        "related": (
            ("Classes", "classes"),
            ("Objects", "objects"),
            ("Interfaces", "interfaces"),
            ("Lambda Expressions", "lambda_expressions")
        )
    }
}
