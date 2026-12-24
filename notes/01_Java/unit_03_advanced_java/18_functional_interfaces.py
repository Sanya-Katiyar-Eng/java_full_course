
NOTES = {
    "functional_interfaces": {
        "title": "Functional Interfaces in Java",
        "sections": [
            {
                "heading": "1. Introduction",
                "content": """
A functional interface is an interface that contains exactly
one abstract method.

It is also known as a Single Abstract Method (SAM) interface.

Important points:
- Can contain one abstract method.
- Can contain multiple default methods.
- Can contain static methods.
- Can contain methods inherited from Object without violating
  the functional interface rule.
- Can be implemented using lambda expressions.
"""
            },
            {
                "heading": "2. @FunctionalInterface Annotation",
                "content": """
@FunctionalInterface is an annotation used to indicate that
an interface is intended to be functional.

The compiler reports an error if the interface violates
the functional-interface rule.

Example:

```java
@FunctionalInterface
interface Greeting {
    void sayHello();
}

class Main {
    public static void main(String[] args) {
        Greeting g = () ->
            System.out.println("Hello");

        g.sayHello();
    }
}
```

The annotation is optional, but recommended for clarity.
"""
            },
            {
                "heading": "3. User-Defined Functional Interface",
                "content": """
We can create our own functional interfaces.

Example:

```java
@FunctionalInterface
interface Calculator {
    int calculate(int a, int b);
}

class Main {
    public static void main(String[] args) {
        Calculator addition = (a, b) -> a + b;
        Calculator multiplication = (a, b) -> a * b;

        System.out.println(addition.calculate(10, 5));
        System.out.println(multiplication.calculate(10, 5));
    }
}
```

Output:
15
50
"""
            },
            {
                "heading": "4. Predicate",
                "content": """
Predicate<T> represents a condition that accepts one argument
and returns a boolean value.

Main method:
test(T t)

Example:

```java
import java.util.function.*;

class Main {
    public static void main(String[] args) {
        Predicate<Integer> isEven =
            n -> n % 2 == 0;

        System.out.println(isEven.test(10));
        System.out.println(isEven.test(7));
    }
}
```

Output:
true
false

Common methods:
- test()
- and()
- or()
- negate()
"""
            },
            {
                "heading": "5. Function",
                "content": """
Function<T, R> accepts one input and produces one output.

Main method:
apply(T t)

Example:

```java
import java.util.function.*;

class Main {
    public static void main(String[] args) {
        Function<Integer, Integer> square =
            n -> n * n;

        System.out.println(square.apply(5));
    }
}
```

Output:
25

Useful method:
- andThen()
- compose()
- apply()
"""
            },
            {
                "heading": "6. Consumer",
                "content": """
Consumer<T> accepts one argument and returns no result.

Main method:
accept(T t)

Example:

```java
import java.util.function.*;

class Main {
    public static void main(String[] args) {
        Consumer<String> display =
            name -> System.out.println(name);

        display.accept("Java");
    }
}
```

Useful method:
- accept()
- andThen()
"""
            },
            {
                "heading": "7. Supplier",
                "content": """
Supplier<T> does not accept any argument but supplies a result.

Main method:
get()

Example:

```java
import java.util.function.*;

class Main {
    public static void main(String[] args) {
        Supplier<String> message =
            () -> "Welcome to Java";

        System.out.println(message.get());
    }
}
```

Useful method:
- get()
"""
            },
            {
                "heading": "8. BiFunction",
                "content": """
BiFunction<T, U, R> accepts two arguments and produces a result.

Main method:
apply(T t, U u)

Example:

```java
import java.util.function.*;

class Main {
    public static void main(String[] args) {
        BiFunction<Integer, Integer, Integer> add =
            (a, b) -> a + b;

        System.out.println(add.apply(10, 20));
    }
}
```

Output:
30
"""
            },
            {
                "heading": "9. Other Important Functional Interfaces",
                "content": """
UnaryOperator<T>:
- Accepts one argument of type T.
- Returns a result of type T.

BinaryOperator<T>:
- Accepts two arguments of type T.
- Returns a result of type T.

BiPredicate<T, U>:
- Accepts two arguments.
- Returns boolean.

BiConsumer<T, U>:
- Accepts two arguments.
- Returns no result.

BiSupplier is not a standard interface in java.util.function.
"""
            },
            {
                "heading": "10. Method References",
                "content": """
A method reference is a shorter way to refer to an existing
method when a lambda expression simply calls that method.

Syntax:
ClassName::methodName

Types:
1. Reference to a static method.
2. Reference to an instance method of a particular object.
3. Reference to an instance method of an arbitrary object
   of a particular type.
4. Reference to a constructor.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        List<String> names =
            Arrays.asList("Aman", "Riya", "Sanya");

        names.forEach(System.out::println);
    }
}
```

Constructor reference example:

```java
Supplier<ArrayList<String>> supplier =
    ArrayList::new;
```
"""
            },
            {
                "heading": "11. Comparison of Main Functional Interfaces",
                "content": """
Predicate<T>:
Input: One
Output: boolean
Method: test()

Function<T, R>:
Input: One
Output: Result
Method: apply()

Consumer<T>:
Input: One
Output: void
Method: accept()

Supplier<T>:
Input: Zero
Output: Result
Method: get()

BiFunction<T, U, R>:
Input: Two
Output: Result
Method: apply()
"""
            },
            {
                "heading": "12. Important Exam Points",
                "content": """
- Functional interface has exactly one abstract method.
- SAM means Single Abstract Method.
- @FunctionalInterface is optional.
- Predicate returns boolean.
- Function transforms input into output.
- Consumer accepts input and returns void.
- Supplier supplies a value without input.
- BiFunction accepts two inputs and returns a result.
- Method reference uses ::.
- Lambda expressions can implement functional interfaces.
"""
            }
        ],
        "related": [
            ("Lambda Expressions", "lambda_expressions"),
            ("Streams API", "streams_api"),
            ("Collections Framework", "collections_framework")
        ]
    }
}
