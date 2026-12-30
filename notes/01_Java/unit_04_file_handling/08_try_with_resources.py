
NOTES = {
    "try_with_resources": {
        "title": "Try-with-Resources",
        "content": """
## Try-with-Resources in Java

Try-with-resources is a feature introduced in Java 7.

It automatically closes resources after their use.

Resources must implement the AutoCloseable interface.

### Syntax

```java
try (Resource resource = new Resource()) {
    // Use resource
} catch (Exception e) {
    // Handle exception
}
```

### Example

```java
import java.io.*;

public class Main {
    public static void main(String[] args) {
        try (FileReader reader =
                 new FileReader("data.txt")) {

            int ch;

            while ((ch = reader.read()) != -1) {
                System.out.print((char) ch);
            }

        } catch (IOException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

### Advantages

- Automatically closes resources.
- Reduces resource leaks.
- Makes code shorter.
- No need to call close() manually.

### Important Points

- Introduced in Java 7.
- Uses AutoCloseable.
- Resources are closed automatically.
- Works with files, streams and database resources.
"""
    }
}
