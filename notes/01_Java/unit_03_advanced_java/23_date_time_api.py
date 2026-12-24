
NOTES = {
    "date_time_api": {
        "title": "Date and Time API in Java",
        "sections": [
            {
                "heading": "1. Introduction to Date and Time API",
                "content": """
Java 8 introduced the modern Date and Time API in the
java.time package.

It provides classes for handling dates, times, durations,
periods and time zones.

Important classes:
- LocalDate
- LocalTime
- LocalDateTime
- ZonedDateTime
- Instant
- Period
- Duration
- DateTimeFormatter
"""
            },
            {
                "heading": "2. LocalDate",
                "content": """
LocalDate represents a date without time or time zone.

Example:

```java
import java.time.*;

class Main {
    public static void main(String[] args) {
        LocalDate today = LocalDate.now();
        LocalDate date = LocalDate.of(2026, 12, 24);

        System.out.println(today);
        System.out.println(date);
        System.out.println(date.getYear());
        System.out.println(date.getMonth());
        System.out.println(date.getDayOfMonth());
    }
}
```

Common methods:
- now()
- of()
- getYear()
- getMonth()
- getDayOfMonth()
- plusDays()
- minusDays()
- isBefore()
- isAfter()
"""
            },
            {
                "heading": "3. LocalTime",
                "content": """
LocalTime represents time without a date or time zone.

Example:

```java
import java.time.*;

class Main {
    public static void main(String[] args) {
        LocalTime now = LocalTime.now();
        LocalTime time = LocalTime.of(10, 30, 45);

        System.out.println(now);
        System.out.println(time);
        System.out.println(time.getHour());
        System.out.println(time.getMinute());
    }
}
```

Common methods:
- now()
- of()
- getHour()
- getMinute()
- getSecond()
- plusHours()
- minusMinutes()
"""
            },
            {
                "heading": "4. LocalDateTime",
                "content": """
LocalDateTime represents both date and time without a time zone.

Example:

```java
import java.time.*;

class Main {
    public static void main(String[] args) {
        LocalDateTime current = LocalDateTime.now();

        LocalDateTime meeting =
            LocalDateTime.of(2026, 12, 25, 10, 30);

        System.out.println(current);
        System.out.println(meeting);
        System.out.println(meeting.plusDays(2));
    }
}
```

It is useful when date and time are required but no
specific time-zone interpretation is needed.
"""
            },
            {
                "heading": "5. ZonedDateTime and Instant",
                "content": """
ZonedDateTime represents date and time with a time zone.

Example:

```java
import java.time.*;

class Main {
    public static void main(String[] args) {
        ZonedDateTime zoned =
            ZonedDateTime.now(ZoneId.of("Asia/Kolkata"));

        System.out.println(zoned);
    }
}
```

Instant represents a specific point on the timeline,
typically using UTC.

Example:

```java
Instant current = Instant.now();
System.out.println(current);
```

Difference:
- LocalDateTime: no time-zone information.
- ZonedDateTime: includes time-zone information.
- Instant: represents a point on the UTC timeline.
"""
            },
            {
                "heading": "6. Period and Duration",
                "content": """
Period represents a date-based amount of time in years,
months and days.

Duration represents a time-based amount in seconds and
nanoseconds.

Example:

```java
import java.time.*;

class Main {
    public static void main(String[] args) {
        LocalDate start = LocalDate.of(2025, 1, 1);
        LocalDate end = LocalDate.of(2026, 1, 1);

        Period p = Period.between(start, end);
        System.out.println(p.getYears());

        LocalTime t1 = LocalTime.of(10, 0);
        LocalTime t2 = LocalTime.of(12, 30);

        Duration d = Duration.between(t1, t2);
        System.out.println(d.toMinutes());
    }
}
```

Output:
1
150
"""
            },
            {
                "heading": "7. DateTimeFormatter",
                "content": """
DateTimeFormatter formats and parses date-time values.

Example:

```java
import java.time.*;
import java.time.format.*;

class Main {
    public static void main(String[] args) {
        LocalDate date = LocalDate.of(2026, 12, 24);

        DateTimeFormatter formatter =
            DateTimeFormatter.ofPattern("dd-MM-yyyy");

        System.out.println(date.format(formatter));
    }
}
```

Output:
24-12-2026

Common pattern symbols:
- dd: day
- MM: month
- yyyy: year
- HH: hour in 24-hour format
- mm: minute
- ss: second
"""
            },
            {
                "heading": "8. Legacy Date Classes",
                "content": """
Older Java programs commonly used:
- java.util.Date
- java.util.Calendar
- java.text.SimpleDateFormat

The modern java.time API is generally preferred because
it provides clearer and more robust date-time handling.

Important:
Most java.time date and time classes are immutable.
Operations such as plusDays() return new objects.
"""
            },
            {
                "heading": "9. Important Exam Points",
                "content": """
- Modern Date and Time API was introduced in Java 8.
- Main package: java.time.
- LocalDate stores date only.
- LocalTime stores time only.
- LocalDateTime stores date and time without a zone.
- ZonedDateTime includes a time zone.
- Instant represents a point on the UTC timeline.
- Period is date-based.
- Duration is time-based.
- DateTimeFormatter formats and parses date-time values.
- java.time classes are generally immutable.
"""
            }
        ],
        "related": [
            ("Classes and Objects", "classes"),
            ("Exception Handling", "exception_handling")
        ]
    }
}
