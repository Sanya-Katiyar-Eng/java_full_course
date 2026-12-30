
NOTES = {
    "buffered_streams": {
        "title": "Buffered Streams in Java",
        "content": """
## Buffered Streams in Java

Buffered streams use a temporary memory area called a buffer
to improve input and output performance.

They reduce the number of direct file access operations.

### Important Classes

- BufferedReader
- BufferedWriter
- BufferedInputStream
- BufferedOutputStream

### BufferedReader Example

```java
import java.io.BufferedReader;
import java.io.FileReader;

public class Main {
    public static void main(String[] args) {
        try {
            BufferedReader br =
                new BufferedReader(new FileReader("input.txt"));

            String line;

            while ((line = br.readLine()) != null) {
                System.out.println(line);
            }

            br.close();
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### BufferedWriter Example

```java
import java.io.BufferedWriter;
import java.io.FileWriter;

public class Main {
    public static void main(String[] args) {
        try {
            BufferedWriter bw =
                new BufferedWriter(new FileWriter("output.txt"));

            bw.write("Hello Java");
            bw.newLine();
            bw.write("File Handling");

            bw.close();
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### Important Methods

| Method | Purpose |
|---|---|
| readLine() | Reads a complete line |
| newLine() | Inserts a new line |
| write() | Writes data |
| flush() | Writes buffered data to destination |
| close() | Closes the stream |

### Advantages

- Improves I/O performance.
- Reduces direct access to files.
- BufferedReader can read complete lines.

### Exam Points

- Buffer means temporary memory.
- BufferedReader is a character input stream.
- BufferedWriter is a character output stream.
"""
    }
}
