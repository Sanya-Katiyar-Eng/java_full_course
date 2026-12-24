
NOTES = {
    "annotations": {
        "title": "Annotations in Java",
        "sections": [
            {
                "heading": "1. Introduction to Annotations",
                "content": """
Annotations provide metadata about Java program elements.

They do not directly change the program's logic, but they can
provide information to the compiler, development tools and
runtime frameworks.

Annotations were introduced in Java 5.

They can be applied to:
- Classes
- Methods
- Constructors
- Fields
- Parameters
- Local variables
- Packages
- Type uses
"""
            },
            {
                "heading": "2. Common Built-in Annotations",
                "content": """
1. @Override
Indicates that a method is intended to override a superclass
or interface method.

2. @Deprecated
Indicates that an element is discouraged from being used.

3. @SuppressWarnings
Requests the compiler to suppress specified warnings.

4. @SafeVarargs
Indicates that a method or constructor performs safe operations
on its varargs parameter, subject to its contract.

5. @FunctionalInterface
Indicates that an interface is intended to be functional.

Example:

```java
class Parent {
    void show() {
        System.out.println("Parent");
    }
}

class Child extends Parent {
    @Override
    void show() {
        System.out.println("Child");
    }
}
```
"""
            },
            {
                "heading": "3. @Override Annotation",
                "content": """
@Override tells the compiler that a method should override
a method inherited from a superclass or implement an
interface method.

Example:

```java
class Animal {
    void sound() {
        System.out.println("Animal sound");
    }
}

class Dog extends Animal {
    @Override
    void sound() {
        System.out.println("Bark");
    }
}
```

If the method does not correctly override an inherited method,
the compiler reports an error.
"""
            },
            {
                "heading": "4. @Deprecated Annotation",
                "content": """
@Deprecated marks an API element as discouraged for use.

It does not automatically delete or disable that element.

Example:

```java
class Demo {
    @Deprecated
    void oldMethod() {
        System.out.println("Old method");
    }

    void newMethod() {
        System.out.println("New method");
    }
}
```

A deprecated API may continue to work, but developers
should generally prefer its recommended replacement.
"""
            },
            {
                "heading": "5. @SuppressWarnings Annotation",
                "content": """
@SuppressWarnings asks the compiler to suppress particular
categories of warnings.

Example:

```java
import java.util.*;

class Main {
    @SuppressWarnings("unchecked")
    public static void main(String[] args) {
        List list = new ArrayList();
        list.add("Java");

        String value = (String) list.get(0);
        System.out.println(value);
    }
}
```

Common warning categories include:
- unchecked
- deprecation
- rawtypes

Suppress warnings carefully because warnings may reveal
potential problems.
"""
            },
            {
                "heading": "6. Creating Custom Annotations",
                "content": """
Programmers can define their own annotations using @interface.

Example:

```java
import java.lang.annotation.*;

@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
@interface Author {
    String name();
}

class Demo {
    @Author(name = "Sanya")
    void display() {
        System.out.println("Custom annotation");
    }
}
```

Here:
- @interface defines an annotation.
- @Retention defines how long it is retained.
- @Target defines where it can be applied.
"""
            },
            {
                "heading": "7. Retention Policies",
                "content": """
@Retention defines how long an annotation is retained.

Three main retention policies:

1. SOURCE
Available only in source code.
It is discarded by the compiler.

2. CLASS
Recorded in the class file.
It is not necessarily available through runtime reflection.
This is the default retention policy.

3. RUNTIME
Available in the class file and accessible at runtime
through reflection.

Example:

@Retention(RetentionPolicy.RUNTIME)
@interface MyAnnotation {
}
"""
            },
            {
                "heading": "8. Target Annotation",
                "content": """
@Target specifies the program elements on which an annotation
can be used.

Common ElementType values:

- TYPE: class, interface, enum, annotation interface
- METHOD: method
- FIELD: field
- CONSTRUCTOR: constructor
- PARAMETER: parameter
- LOCAL_VARIABLE: local variable
- PACKAGE: package
- TYPE_USE: type use
- TYPE_PARAMETER: type parameter

Example:

@Target(ElementType.METHOD)
@interface TestMethod {
}
"""
            },
            {
                "heading": "9. Important Exam Points",
                "content": """
- Annotations provide metadata.
- @interface is used to define custom annotations.
- @Override checks overriding intent.
- @Deprecated marks discouraged APIs.
- @SuppressWarnings suppresses selected compiler warnings.
- SOURCE retention is discarded by the compiler.
- CLASS retention is recorded in the class file.
- RUNTIME retention is available through reflection.
- @Target controls where an annotation can be applied.
- @FunctionalInterface is used with functional interfaces.
"""
            }
        ],
        "related": [
            ("Interfaces", "interfaces"),
            ("Functional Interfaces", "functional_interfaces"),
            ("Reflection API", "reflection_api")
        ]
    }
}
