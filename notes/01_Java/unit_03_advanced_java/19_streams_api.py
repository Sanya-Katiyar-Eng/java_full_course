
NOTES = {
    "streams_api": {
        "title": "Streams API in Java",
        "sections": [
            {
                "heading": "1. Introduction to Streams API",
                "content": """
The Streams API was introduced in Java 8.

It is used to process sequences of data from sources such as
collections and arrays in a declarative style.

Important features:
- Supports filtering and transformation.
- Supports aggregate operations.
- Supports functional-style programming.
- Can process data sequentially or in parallel.
- Does not store data itself.
- Does not normally modify the original source.

A stream is not a data structure. It is a pipeline for processing data.
"""
            },
            {
                "heading": "2. Stream Pipeline",
                "content": """
A stream pipeline generally contains three parts:

1. Source
2. Intermediate operations
3. Terminal operation

Example:

```java
import java.util.*;
import java.util.stream.*;

class Main {
    public static void main(String[] args) {
        List<Integer> numbers =
            Arrays.asList(10, 15, 20, 25, 30);

        numbers.stream()
            .filter(n -> n > 15)
            .map(n -> n * 2)
            .forEach(System.out::println);
    }
}
```

Explanation:
- Source: numbers
- Intermediate: filter(), map()
- Terminal: forEach()
"""
            },
            {
                "heading": "3. Creating Streams",
                "content": """
Streams can be created from collections, arrays, and Stream methods.

From a collection:

```java
List<Integer> list = Arrays.asList(1, 2, 3);
Stream<Integer> stream = list.stream();
```

From an array:

```java
int[] arr = {1, 2, 3};

IntStream stream = Arrays.stream(arr);
```

Using Stream.of():

```java
Stream<String> stream =
    Stream.of("Java", "Python", "C");
```

Using Stream.generate() and iterate() is also possible.
"""
            },
            {
                "heading": "4. Intermediate Operations",
                "content": """
Intermediate operations transform or filter a stream.

They are generally lazy and return another stream.

Important operations:

filter():
Selects elements that satisfy a condition.

map():
Transforms each element.

flatMap():
Maps each element to a stream and flattens the results.

distinct():
Removes duplicate elements.

sorted():
Sorts elements.

limit():
Restricts the maximum number of elements.

skip():
Skips the first specified number of elements.

peek():
Performs an action as elements pass through the pipeline;
mainly useful for debugging.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        List<Integer> numbers =
            Arrays.asList(10, 20, 20, 30, 40);

        numbers.stream()
            .distinct()
            .filter(n -> n > 15)
            .sorted()
            .limit(2)
            .forEach(System.out::println);
    }
}
```

Output:
20
30
"""
            },
            {
                "heading": "5. Terminal Operations",
                "content": """
Terminal operations produce a result or side effect and
complete the stream pipeline.

Important operations:

forEach():
Performs an action for each element.

count():
Returns the number of elements.

collect():
Collects elements into a result container.

toList():
Returns an unmodifiable list in modern Java.

reduce():
Combines elements into a single result.

anyMatch():
Checks whether at least one element matches.

allMatch():
Checks whether all elements match.

noneMatch():
Checks whether no element matches.

findFirst():
Returns the first element if present.

findAny():
Returns any element if present.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        List<Integer> numbers =
            Arrays.asList(10, 20, 30, 40);

        long count = numbers.stream().count();

        int sum = numbers.stream()
            .reduce(0, Integer::sum);

        System.out.println(count);
        System.out.println(sum);
    }
}
```

Output:
4
100
"""
            },
            {
                "heading": "6. map() vs flatMap()",
                "content": """
map():
Transforms each input element into one output element.

flatMap():
Transforms each input element into a stream and flattens
the resulting streams into one stream.

Example:

```java
import java.util.*;
import java.util.stream.*;

class Main {
    public static void main(String[] args) {
        List<List<Integer>> data = Arrays.asList(
            Arrays.asList(1, 2),
            Arrays.asList(3, 4)
        );

        List<Integer> result = data.stream()
            .flatMap(List::stream)
            .toList();

        System.out.println(result);
    }
}
```

Output:
[1, 2, 3, 4]
"""
            },
            {
                "heading": "7. Collectors",
                "content": """
Collectors provides utility methods used with collect().

Common collectors:
- Collectors.toList()
- Collectors.toSet()
- Collectors.toMap()
- Collectors.joining()
- Collectors.counting()
- Collectors.groupingBy()
- Collectors.partitioningBy()

Example:

```java
import java.util.*;
import java.util.stream.*;

class Main {
    public static void main(String[] args) {
        List<String> names =
            Arrays.asList("Aman", "Riya", "Sanya");

        List<String> result = names.stream()
            .filter(name -> name.length() > 4)
            .collect(Collectors.toList());

        System.out.println(result);
    }
}
```
"""
            },
            {
                "heading": "8. Optional",
                "content": """
Optional is a container that may or may not contain a non-null value.

It helps represent the possible absence of a result.

Common methods:
- of()
- ofNullable()
- empty()
- isPresent()
- ifPresent()
- orElse()
- orElseGet()
- orElseThrow()

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Optional<String> name =
            Optional.ofNullable(null);

        System.out.println(name.orElse("Unknown"));
    }
}
```

Output:
Unknown

Optional is commonly returned by findFirst(), findAny(),
and some other Stream operations.
"""
            },
            {
                "heading": "9. Sequential and Parallel Streams",
                "content": """
Sequential stream:
Processes elements in a sequential pipeline.

Parallel stream:
Can process elements concurrently using multiple threads.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        List<Integer> numbers =
            Arrays.asList(1, 2, 3, 4, 5);

        numbers.stream().forEach(System.out::println);

        numbers.parallelStream()
            .forEach(System.out::println);
    }
}
```

Important points:
- Parallel execution does not guarantee encounter order
  with forEach().
- forEachOrdered() preserves encounter order where applicable.
- Parallel streams are not always faster.
- Use care with shared mutable state.
"""
            },
            {
                "heading": "10. Stream vs Collection",
                "content": """
Collection:
- Stores data.
- Can generally be traversed multiple times.
- Supports adding or removing elements where permitted.

Stream:
- Processes data from a source.
- Does not store data.
- A stream is consumed after a terminal operation.
- A new stream is needed for another processing pipeline.
- Intermediate operations are generally lazy.
"""
            },
            {
                "heading": "11. Important Exam Points",
                "content": """
- Streams API was introduced in Java 8.
- A stream does not store data.
- Intermediate operations are generally lazy.
- Terminal operations trigger pipeline execution.
- filter() selects elements.
- map() transforms elements.
- flatMap() flattens nested streams.
- reduce() combines elements into one result.
- collect() gathers elements into a result.
- count() returns a long value.
- Streams cannot normally be reused after a terminal operation.
- Parallel streams can use multiple threads.
"""
            }
        ],
        "related": [
            ("Lambda Expressions", "lambda_expressions"),
            ("Functional Interfaces", "functional_interfaces"),
            ("Collections Framework", "collections_framework"),
            ("Generics", "generics")
        ]
    }
}
