
NOTES = {
    "character_streams": {
        "title": "Character Streams in Java",
        "content": """
## Character Streams in Java

Character streams are used to read and write text data in the form
of characters.

They are suitable for text files.

### Main Classes

1. FileReader – reads characters from a file.
2. FileWriter – writes characters into a file.

### FileReader Example

```java
import java.io.FileReader;

public class Main {
    public static void main(String[] args) {
        try {
            FileReader reader = new FileReader("input.txt");

            int ch;
            while ((ch = reader.read()) != -1) {
                System.out.print((char) ch);
            }

            reader.close();
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### FileWriter Example

```java
import java.io.FileWriter;

public class Main {
    public static void main(String[] args) {
        try {
            FileWriter writer = new FileWriter("output.txt");

            writer.write("Hello Java");
            writer.close();

            System.out.println("Data written successfully");
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### Important Methods

| Method | Purpose |
|---|---|
| read() | Reads a character |
| write() | Writes characters |
| close() | Closes the stream |
| flush() | Forces buffered output to be written |

### Important Points

- FileReader reads character data.
- FileWriter writes character data.
- Both belong to java.io.
- Character streams are suitable for text files.
"""
    }
}
