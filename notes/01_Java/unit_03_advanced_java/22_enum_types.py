
NOTES = {
    "enum_types": {
        "title": "Enum Types in Java",
        "sections": [
            {
                "heading": "1. Introduction to Enum",
                "content": """
An enum is a special Java type used to define a fixed set
of named constants.

Enum stands for enumeration.

Examples:
- Days of the week
- Months
- Directions
- Traffic light states

Enums provide type safety compared with using arbitrary
integer or string values.
"""
            },
            {
                "heading": "2. Declaring an Enum",
                "content": """
An enum is declared using the enum keyword.

Example:

```java
enum Day {
    MONDAY,
    TUESDAY,
    WEDNESDAY,
    THURSDAY,
    FRIDAY,
    SATURDAY,
    SUNDAY
}

class Main {
    public static void main(String[] args) {
        Day today = Day.MONDAY;

        System.out.println(today);
    }
}
```

Output:
MONDAY

Enum constants are implicitly public, static and final.
"""
            },
            {
                "heading": "3. Enum with Switch",
                "content": """
Enums can be used with switch statements.

Example:

```java
enum Day {
    MONDAY, TUESDAY, WEDNESDAY
}

class Main {
    public static void main(String[] args) {
        Day day = Day.TUESDAY;

        switch (day) {
            case MONDAY:
                System.out.println("Start of week");
                break;

            case TUESDAY:
                System.out.println("Second day");
                break;

            case WEDNESDAY:
                System.out.println("Third day");
                break;
        }
    }
}
```

Enum values provide readable and type-safe choices.
"""
            },
            {
                "heading": "4. values() and valueOf()",
                "content": """
values():
Returns an array containing the enum constants in declaration order.

valueOf():
Returns the enum constant with the specified exact name.
It throws IllegalArgumentException if no matching constant exists.

Example:

```java
enum Color {
    RED, GREEN, BLUE
}

class Main {
    public static void main(String[] args) {
        for (Color c : Color.values()) {
            System.out.println(c);
        }

        Color selected = Color.valueOf("GREEN");

        System.out.println(selected);
    }
}
```
"""
            },
            {
                "heading": "5. ordinal() Method",
                "content": """
ordinal() returns the zero-based position of an enum constant
in its declaration order.

Example:

```java
enum Level {
    LOW, MEDIUM, HIGH
}

class Main {
    public static void main(String[] args) {
        System.out.println(Level.LOW.ordinal());
        System.out.println(Level.MEDIUM.ordinal());
        System.out.println(Level.HIGH.ordinal());
    }
}
```

Output:
0
1
2

Important:
Do not use ordinal() as a permanent database identifier.
Changing the declaration order changes ordinal values.
"""
            },
            {
                "heading": "6. Enum with Fields and Constructors",
                "content": """
Enums can have fields, constructors and methods.

Enum constructors cannot be called directly from outside
the enum.

Example:

```java
enum Size {
    SMALL(10),
    MEDIUM(20),
    LARGE(30);

    private final int value;

    Size(int value) {
        this.value = value;
    }

    public int getValue() {
        return value;
    }
}

class Main {
    public static void main(String[] args) {
        System.out.println(Size.MEDIUM.getValue());
    }
}
```

Output:
20
"""
            },
            {
                "heading": "7. Enum vs Constant Variables",
                "content": """
Constant variable:

static final int RED = 1;

Enum:

enum Color {
    RED, GREEN, BLUE
}

Differences:

Constant variables:
- May use primitive or reference types.
- Do not automatically create a separate enum type.
- Can lead to unclear values when many constants are used.

Enum:
- Defines a dedicated type.
- Provides type safety.
- Makes code more readable.
- Can contain fields, methods and constructors.
"""
            },
            {
                "heading": "8. EnumSet and EnumMap",
                "content": """
EnumSet:
A specialized Set implementation designed for enum elements.

EnumMap:
A specialized Map implementation whose keys are enum constants.

Example:

```java
import java.util.*;

enum Day {
    MONDAY, TUESDAY, WEDNESDAY
}

class Main {
    public static void main(String[] args) {
        EnumSet<Day> days =
            EnumSet.of(Day.MONDAY, Day.WEDNESDAY);

        EnumMap<Day, String> schedule =
            new EnumMap<>(Day.class);

        schedule.put(Day.MONDAY, "Java");
        schedule.put(Day.TUESDAY, "Python");

        System.out.println(days);
        System.out.println(schedule);
    }
}
```
"""
            },
            {
                "heading": "9. Important Exam Points",
                "content": """
- enum defines a fixed set of constants.
- Enum constants are public, static and final.
- values() returns all constants in declaration order.
- valueOf() finds a constant by exact name.
- ordinal() returns a zero-based declaration position.
- Enum constructors cannot be called directly.
- Enums can contain fields and methods.
- EnumSet and EnumMap are specialized collection classes.
- Enums provide type safety.
"""
            }
        ],
        "related": [
            ("Classes", "classes"),
            ("Collections Framework", "collections_framework"),
            ("Map Implementations", "map_implementations")
        ]
    }
}
