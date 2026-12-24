
NOTES = {
    "reflection_api": {
        "title": "Reflection API in Java",
        "sections": [
            {
                "heading": "1. Introduction to Reflection",
                "content": """
Reflection is a Java feature that allows a program to inspect
and interact with classes, methods, fields and constructors
at runtime.

It is provided mainly through the java.lang.reflect package.

Reflection can be used to:
- Inspect class information.
- Find methods and fields.
- Access constructors.
- Create objects dynamically.
- Invoke methods at runtime.
- Read runtime-retained annotations.

Reflection is widely used in frameworks, testing tools,
dependency injection and serialization libraries.
"""
            },
            {
                "heading": "2. Class Class",
                "content": """
Every loaded Java class or interface has an associated
Class object.

The Class class provides information about a type.

Three common ways to obtain a Class object:

1. Using .class:

Class<?> c = String.class;

2. Using getClass():

String s = "Java";
Class<?> c = s.getClass();

3. Using Class.forName():

Class<?> c = Class.forName("java.lang.String");

Class.forName() can load a class by its fully qualified name.
"""
            },
            {
                "heading": "3. Inspecting Class Information",
                "content": """
The Class class provides methods to inspect a class.

Common methods:
- getName()
- getSimpleName()
- getSuperclass()
- getInterfaces()
- getModifiers()
- getDeclaredMethods()
- getDeclaredFields()
- getDeclaredConstructors()

Example:

```java
class Student {
    int rollNo;
    String name;

    void display() {
        System.out.println(name);
    }
}

class Main {
    public static void main(String[] args) {
        Class<?> c = Student.class;

        System.out.println(c.getName());
        System.out.println(c.getSimpleName());
        System.out.println(c.getSuperclass());
    }
}
```
"""
            },
            {
                "heading": "4. Inspecting Fields",
                "content": """
Field represents a field declared in a class or inherited
from a superclass, depending on the method used.

Common methods:
- getFields(): public fields, including inherited public fields.
- getDeclaredFields(): fields declared directly in the class.
- getName(): returns the field name.
- getType(): returns the field type.
- getModifiers(): returns field modifiers.

Example:

```java
import java.lang.reflect.*;

class Student {
    private int rollNo;
    public String name;
}

class Main {
    public static void main(String[] args) {
        Class<?> c = Student.class;

        for (Field f : c.getDeclaredFields()) {
            System.out.println(f.getName());
        }
    }
}
```
"""
            },
            {
                "heading": "5. Inspecting Methods",
                "content": """
Method represents a method of a class.

Common methods:
- getMethods(): public methods, including inherited public methods.
- getDeclaredMethods(): methods declared directly in the class.
- getName(): method name.
- getReturnType(): return type.
- getParameterTypes(): parameter types.
- getModifiers(): method modifiers.

Example:

```java
import java.lang.reflect.*;

class Student {
    void display() {
        System.out.println("Hello");
    }
}

class Main {
    public static void main(String[] args) {
        Class<?> c = Student.class;

        for (Method m : c.getDeclaredMethods()) {
            System.out.println(m.getName());
        }
    }
}
```
"""
            },
            {
                "heading": "6. Inspecting Constructors",
                "content": """
Constructor represents a constructor of a class.

Common methods:
- getConstructors(): public constructors.
- getDeclaredConstructors(): constructors declared directly
  in the class.
- getParameterTypes(): constructor parameter types.
- getModifiers(): constructor modifiers.

Example:

```java
import java.lang.reflect.*;

class Student {
    Student() {
    }

    Student(int rollNo) {
    }
}

class Main {
    public static void main(String[] args) {
        Class<?> c = Student.class;

        for (Constructor<?> constructor
                : c.getDeclaredConstructors()) {
            System.out.println(constructor);
        }
    }
}
```
"""
            },
            {
                "heading": "7. Creating Objects Using Reflection",
                "content": """
Reflection can create objects dynamically.

Example:

```java
class Student {
    public Student() {
        System.out.println("Object created");
    }
}

class Main {
    public static void main(String[] args)
            throws Exception {

        Class<?> c = Class.forName("Student");

        Object obj = c.getDeclaredConstructor().newInstance();
    }
}
```

getDeclaredConstructor() obtains the no-argument constructor.
newInstance() creates the object.

Modern Java code should prefer this approach over the
deprecated Class.newInstance() method.
"""
            },
            {
                "heading": "8. Invoking Methods Using Reflection",
                "content": """
Reflection can invoke a method dynamically using Method.invoke().

Example:

```java
import java.lang.reflect.*;

class Student {
    public void display() {
        System.out.println("Welcome");
    }
}

class Main {
    public static void main(String[] args)
            throws Exception {

        Student s = new Student();

        Method m = Student.class.getMethod("display");

        m.invoke(s);
    }
}
```

For methods with parameters, specify their parameter types
when obtaining the Method object and pass arguments to invoke().
"""
            },
            {
                "heading": "9. Advantages and Limitations",
                "content": """
Advantages:
- Supports runtime inspection.
- Useful for frameworks and testing tools.
- Allows dynamic object creation.
- Supports annotation processing at runtime.

Limitations:
- Can reduce performance compared with direct calls.
- Can make code harder to understand.
- May encounter access restrictions.
- Can weaken encapsulation if used carelessly.
- Reflective operations can throw exceptions.

Modern Java module and access rules can restrict access
to non-public members.
"""
            },
            {
                "heading": "10. Important Exam Points",
                "content": """
- Reflection works at runtime.
- Class represents loaded class information.
- Field represents a field.
- Method represents a method.
- Constructor represents a constructor.
- java.lang.reflect contains reflection classes.
- Class.forName() loads a class by name.
- Method.invoke() invokes a method.
- getDeclaredMethods() returns methods declared in a class.
- getMethods() returns public methods, including inherited ones.
- Reflection is commonly used by frameworks and testing tools.
"""
            }
        ],
        "related": [
            ("Annotations", "annotations"),
            ("Classes", "classes"),
            ("Objects", "objects")
        ]
    }
}
