
NOTES = {
    "map_implementations": {
        "title": "Map Implementations in Java",
        "sections": [
            {
                "heading": "1. Introduction to Map",
                "content": """
Map stores data in key-value pairs.

Important characteristics:
- Each key must be unique.
- Multiple keys can have the same value.
- Values can be duplicated.
- A key is used to retrieve its associated value.
- Map is part of the Java Collections Framework, but it does
  not extend the Collection interface.

Common implementations:
1. HashMap
2. LinkedHashMap
3. TreeMap
4. Hashtable
"""
            },
            {
                "heading": "2. HashMap",
                "content": """
HashMap stores key-value pairs using hashing.

Features:
- Does not guarantee iteration order.
- Allows one null key.
- Allows multiple null values.
- Keys must be unique.
- Average basic get and put operations are O(1), assuming
  good hash distribution.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        HashMap<Integer, String> map = new HashMap<>();

        map.put(1, "Java");
        map.put(2, "Python");
        map.put(3, "C");

        System.out.println(map);
        System.out.println(map.get(2));

        map.put(2, "C++");

        System.out.println(map);
        System.out.println(map.containsKey(1));
        System.out.println(map.containsValue("Java"));
    }
}
```

Adding an existing key replaces its previous value.
"""
            },
            {
                "heading": "3. LinkedHashMap",
                "content": """
LinkedHashMap extends HashMap and maintains a predictable
iteration order.

By default, it maintains insertion order.

Features:
- Unique keys.
- Allows one null key and multiple null values.
- Maintains insertion order by default.
- Can also be configured for access-order iteration.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        LinkedHashMap<Integer, String> map =
            new LinkedHashMap<>();

        map.put(1, "Apple");
        map.put(2, "Mango");
        map.put(3, "Banana");

        System.out.println(map);
    }
}
```

Output:
{1=Apple, 2=Mango, 3=Banana}
"""
            },
            {
                "heading": "4. TreeMap",
                "content": """
TreeMap stores key-value pairs in sorted key order.

Features:
- Implements NavigableMap.
- Keys are sorted according to natural ordering or Comparator.
- Does not permit null keys with natural ordering.
- Allows null values.
- Basic get, put and remove operations are O(log n).

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        TreeMap<Integer, String> map = new TreeMap<>();

        map.put(30, "C");
        map.put(10, "Java");
        map.put(20, "Python");

        System.out.println(map);
        System.out.println(map.firstKey());
        System.out.println(map.lastKey());
        System.out.println(map.higherKey(10));
    }
}
```

Output:
{10=Java, 20=Python, 30=C}
10
30
20
"""
            },
            {
                "heading": "5. Hashtable",
                "content": """
Hashtable is a legacy synchronized implementation of Map.

Features:
- Stores key-value pairs.
- Does not allow null keys.
- Does not allow null values.
- Methods are synchronized.
- Does not guarantee iteration order.
- Often has synchronization overhead compared with HashMap.

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Hashtable<Integer, String> table = new Hashtable<>();

        table.put(1, "Java");
        table.put(2, "Python");

        System.out.println(table);
        System.out.println(table.get(1));
    }
}
```

Hashtable is a legacy class. For modern concurrent
applications, ConcurrentHashMap is commonly preferred.
"""
            },
            {
                "heading": "6. HashMap vs LinkedHashMap vs TreeMap vs Hashtable",
                "content": """
HashMap:
- No guaranteed iteration order.
- Allows one null key and multiple null values.
- Not synchronized by default.

LinkedHashMap:
- Maintains insertion order by default.
- Allows one null key and multiple null values.
- Not synchronized by default.

TreeMap:
- Sorts keys.
- Natural ordering normally does not permit null keys.
- Allows null values.
- Not synchronized by default.

Hashtable:
- No guaranteed iteration order.
- Does not allow null keys or values.
- Synchronized legacy class.

Exam tip:
HashMap = No guaranteed order
LinkedHashMap = Insertion order
TreeMap = Sorted keys
Hashtable = Synchronized legacy Map
"""
            },
            {
                "heading": "7. Important Map Methods",
                "content": """
Common methods:

- put(key, value): inserts or replaces a mapping.
- get(key): returns the mapped value.
- remove(key): removes a mapping.
- containsKey(key): checks whether a key exists.
- containsValue(value): checks whether a value exists.
- keySet(): returns a Set of keys.
- values(): returns a Collection of values.
- entrySet(): returns a Set of key-value entries.
- putIfAbsent(key, value): inserts only if no mapping exists.
- getOrDefault(key, defaultValue): returns a default if absent.
- replace(key, value): replaces an existing mapping.
- size(): returns the number of mappings.
- clear(): removes all mappings.
"""
            },
            {
                "heading": "8. Iterating Through a Map",
                "content": """
A Map can be traversed using keySet(), values(), or entrySet().

Example:

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Map<Integer, String> map = new HashMap<>();

        map.put(1, "Java");
        map.put(2, "Python");
        map.put(3, "C");

        for (Integer key : map.keySet()) {
            System.out.println(key);
        }

        for (String value : map.values()) {
            System.out.println(value);
        }

        for (Map.Entry<Integer, String> entry
                : map.entrySet()) {
            System.out.println(
                entry.getKey() + " = " + entry.getValue()
            );
        }
    }
}
```

entrySet() is useful when both keys and values are required.
"""
            },
            {
                "heading": "9. Important Exam Points",
                "content": """
- Map stores key-value pairs.
- Keys are unique, but values can be duplicated.
- Map does not extend Collection.
- HashMap allows one null key.
- LinkedHashMap maintains insertion order by default.
- TreeMap sorts keys.
- Hashtable is synchronized and does not allow null keys
  or values.
- entrySet() returns key-value entries.
- keySet() returns keys.
- values() returns values.
- HashMap average lookup is O(1).
- TreeMap basic lookup is O(log n).
"""
            }
        ],
        "related": [
            ("Collections Framework", "collections_framework"),
            ("Generics", "generics"),
            ("Bounded Types and Wildcards", "bounded_types_wildcards")
        ]
    }
}
