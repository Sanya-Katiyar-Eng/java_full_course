
NOTES = {
    "generics": {
        "title": "Generics in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to Generics",
                "body": '''
Generics allow classes, interfaces and methods to operate on different data types while providing compile-time type safety.

They allow the programmer to specify the type of data that a class or method can work with.

**Example:**

```java
ArrayList<String> names = new ArrayList<>();
```

Here, the collection can store String objects.

**Advantages:**
- Type safety at compile time.
- Reduces explicit type casting.
- Makes code reusable.
- Helps detect incompatible types before runtime.
- Makes APIs easier to understand.
'''
            },
            {
                "heading": "2. Generic Class",
                "body": '''
A generic class is a class that uses a type parameter.

The type parameter is specified inside angle brackets `<>`.

**Syntax:**

```java
class ClassName<T> {
    T value;
}
```

Here, `T` represents a type that will be supplied when an object is created.

**Example:**

```java
class Box<T> {
    private T value;

    void setValue(T value) {
        this.value = value;
    }

    T getValue() {
        return value;
    }
}

public class Main {
    public static void main(String[] args) {

        Box<Integer> b1 = new Box<>();
        b1.setValue(100);

        Box<String> b2 = new Box<>();
        b2.setValue("Java");

        System.out.println(b1.getValue());
        System.out.println(b2.getValue());
    }
}
```

**Output:**

```text
100
Java
```

The same class works with different reference types.
'''
            },
            {
                "heading": "3. Generic Type Parameters",
                "body": '''
Commonly used type parameter names:

| Symbol | Meaning |
|---|---|
| T | Type |
| E | Element |
| K | Key |
| V | Value |
| N | Number |
| S, U | Additional type parameters |

These are naming conventions, not Java keywords.

**Example:**

```java
class Pair<K, V> {
    K key;
    V value;

    Pair(K key, V value) {
        this.key = key;
        this.value = value;
    }
}
```

A generic class can use more than one type parameter.
'''
            },
            {
                "heading": "4. Generic Interface",
                "body": '''
An interface can also declare type parameters.

**Example:**

```java
interface Container<T> {
    void add(T item);
    T get();
}

class MyContainer<T> implements Container<T> {

    private T item;

    public void add(T item) {
        this.item = item;
    }

    public T get() {
        return item;
    }
}
```

The implementing class supplies or preserves the generic type parameter.
'''
            },
            {
                "heading": "5. Generic Methods",
                "body": '''
A generic method declares its own type parameter before the return type.

**Syntax:**

```java
public <T> void display(T value) {
    System.out.println(value);
}
```

**Example:**

```java
class Printer {

    public <T> void print(T value) {
        System.out.println(value);
    }
}

public class Main {
    public static void main(String[] args) {

        Printer p = new Printer();

        p.print(100);
        p.print("Java");
        p.print(25.5);
    }
}
```

**Output:**

```text
100
Java
25.5
```

A generic method can be declared inside a non-generic class.
'''
            },
            {
                "heading": "6. Type Safety and Type Casting",
                "body": '''
Before generics, collections commonly stored objects as Object references.

This required explicit type casting when retrieving elements and could cause runtime ClassCastException.

**Without generics:**

```java
ArrayList list = new ArrayList();
list.add("Java");

String name = (String) list.get(0);
```

**With generics:**

```java
ArrayList<String> list = new ArrayList<>();
list.add("Java");

String name = list.get(0);
```

Generics reduce the need for explicit casting and catch incompatible insertions at compile time.
'''
            },
            {
                "heading": "7. Generic Restrictions",
                "body": '''
Important restrictions of Java generics:

1. Primitive types cannot be used as generic type arguments. Use wrapper classes such as Integer and Double.
2. Generic type parameters cannot be instantiated directly using `new T()`.
3. Generic type parameters cannot be used directly in static fields of a generic class.
4. Java does not allow creating generic arrays directly, such as `new T[10]`.
5. Generic classes cannot extend Throwable.
6. Due to type erasure, most parameterized types do not have separate runtime class identities.

**Example:**

```java
// Invalid:
ArrayList<int> numbers;

// Valid:
ArrayList<Integer> numbers;
```
'''
            },
            {
                "heading": "8. Type Erasure",
                "body": '''
Type erasure is the process through which the Java compiler removes most generic type information during compilation.

For an unbounded type parameter, the compiler generally replaces it with Object.

For a bounded type parameter, it generally replaces it with the leftmost bound.

**Important points:**
- Generics provide compile-time type safety.
- Most generic type information is erased at runtime.
- This supports compatibility with older Java code.
- `List<String>` and `List<Integer>` have the same runtime class.
'''
            }
        ],
        "code": '''class Box<T> {

    private T value;

    public void set(T value) {
        this.value = value;
    }

    public T get() {
        return value;
    }
}

class Utility {

    public static <T> void display(T data) {
        System.out.println(data);
    }
}

public class Main {

    public static void main(String[] args) {

        Box<Integer> intBox = new Box<>();
        intBox.set(100);

        Box<String> strBox = new Box<>();
        strBox.set("Java Generics");

        System.out.println(intBox.get());
        System.out.println(strBox.get());

        Utility.display(50);
        Utility.display("Hello");
    }
}''',
        "output": '''100
Java Generics
50
Hello''',
        "related": [
            ("Classes in Java", "classes"),
            ("Objects in Java", "objects"),
            ("Wrapper Classes", "wrapper_classes"),
            ("Collections Framework", "collections_framework")
        ],
        "exam_points": [
            "Generics were introduced in Java 5.",
            "Generics provide compile-time type safety.",
            "T commonly represents a type parameter.",
            "E represents an element, K a key and V a value.",
            "Generic classes can work with different reference types.",
            "Generic methods declare their own type parameters.",
            "Primitive types cannot be used as generic type arguments.",
            "Wrapper classes are used instead of primitive types.",
            "Type erasure removes most generic type information at runtime.",
            "Generic arrays cannot be created directly using new T[].",
            "Generic type parameters cannot be instantiated directly.",
            "Parameterized types generally share the same runtime class."
        ]
    }
}
