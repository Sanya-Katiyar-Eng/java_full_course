
NOTES = {
    "bounded_types_wildcards": {
        "title": "Bounded Types and Wildcards in Java",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to Bounded Types",
                "body": '''
A bounded type parameter restricts the types that can be supplied to a generic class or method.

The `extends` keyword is used to specify an upper bound.

**Syntax:**

```java
<T extends Number>
```

This means T can be Number or one of its subclasses, such as Integer, Double or Float.

**Example:**

```java
class Calculator<T extends Number> {

    T value;

    Calculator(T value) {
        this.value = value;
    }
}
```

A String cannot be supplied as T because String is not a subclass of Number.
'''
            },
            {
                "heading": "2. Upper Bounded Type Parameters",
                "body": '''
An upper bounded type parameter restricts a type to a specified class or its subclasses.

**Example:**

```java
class Data<T extends Number> {

    T value;

    Data(T value) {
        this.value = value;
    }

    double getDoubleValue() {
        return value.doubleValue();
    }
}
```

Here, methods available in Number can be used through T.

**Important:** A class bound must appear first if both a class and interface bounds are specified.
'''
            },
            {
                "heading": "3. Multiple Bounds",
                "body": '''
A type parameter can have multiple bounds using `&`.

**Syntax:**

```java
<T extends ClassName & Interface1 & Interface2>
```

Example:

```java
interface Printable {
    void print();
}

class Box<T extends Number & Comparable<T>> {
    T value;
}
```

Rules:
- Only one class can appear in the bounds.
- If a class is present, it must be the first bound.
- Multiple interface bounds are allowed.
'''
            },
            {
                "heading": "4. Introduction to Wildcards",
                "body": '''
A wildcard is represented by the question mark `?`.

It represents an unknown type in a parameterized type.

**Example:**

```java
List<?> values;
```

This reference can point to a List of any reference type.

You can safely read elements as Object, but you cannot add an ordinary non-null value because the exact element type is unknown.
'''
            },
            {
                "heading": "5. Upper Bounded Wildcard",
                "body": '''
An upper bounded wildcard uses `extends`.

**Syntax:**

```java
List<? extends Number>
```

It represents a list whose element type is Number or a subclass of Number.

**Example:**

```java
static double total(List<? extends Number> list) {

    double sum = 0;

    for (Number n : list) {
        sum += n.doubleValue();
    }

    return sum;
}
```

This method can accept lists of Integer, Double and other Number subclasses.

**Important:** You generally cannot add a non-null element to an upper bounded wildcard collection.
'''
            },
            {
                "heading": "6. Lower Bounded Wildcard",
                "body": '''
A lower bounded wildcard uses `super`.

**Syntax:**

```java
List<? super Integer>
```

It represents a list whose element type is Integer or a superclass of Integer.

Possible types include:
- List<Integer>
- List<Number>
- List<Object>

**Example:**

```java
static void addNumbers(List<? super Integer> list) {

    list.add(10);
    list.add(20);
}
```

You can add Integer values safely. When reading elements, the safe general reference type is Object.
'''
            },
            {
                "heading": "7. Unbounded vs Upper vs Lower Wildcard",
                "body": '''
| Wildcard | Meaning | Safe operation |
|---|---|---|
| `<?>` | Any unknown type | Read as Object |
| `<? extends Number>` | Number or subtype | Read as Number |
| `<? super Integer>` | Integer or supertype | Add Integer values |

**Remember:**
- `extends` is used for upper bounds.
- `super` is used for lower bounds.
'''
            },
            {
                "heading": "8. PECS Principle",
                "body": '''
PECS stands for **Producer Extends, Consumer Super**.

- If a structure produces values for your code to read, prefer `extends`.
- If a structure consumes values supplied by your code, prefer `super`.

**Example:**

```java
static void copy(
    List<? extends Number> source,
    List<? super Number> destination
) {
    for (Number n : source) {
        destination.add(n);
    }
}
```

The source produces Number values, and the destination consumes them.
'''
            }
        ],
        "code": '''import java.util.*;

public class Main {

    static double sum(List<? extends Number> list) {

        double total = 0;

        for (Number n : list) {
            total += n.doubleValue();
        }

        return total;
    }

    static void addValues(List<? super Integer> list) {

        list.add(10);
        list.add(20);
    }

    public static void main(String[] args) {

        List<Integer> numbers =
            new ArrayList<>(Arrays.asList(1, 2, 3));

        System.out.println(sum(numbers));

        List<Number> result = new ArrayList<>();

        addValues(result);

        System.out.println(result);
    }
}''',
        "output": '''6.0
[10, 20]''',
        "related": [
            ("Generics in Java", "generics"),
            ("Collections Framework", "collections_framework"),
            ("Interfaces in Java", "interfaces")
        ],
        "exam_points": [
            "Bounded types restrict generic type arguments.",
            "extends specifies an upper bound.",
            "A type parameter can have multiple bounds using &.",
            "A class bound must appear before interface bounds.",
            "Wildcard is represented by ?.",
            "List<?> represents a list of an unknown type.",
            "List<? extends Number> accepts Number and its subclasses.",
            "List<? super Integer> accepts Integer and its supertypes.",
            "Upper bounded wildcards are useful for reading values.",
            "Lower bounded wildcards are useful for accepting values.",
            "PECS means Producer Extends, Consumer Super.",
            "The safe read type from List<?> is Object."
        ]
    }
}
