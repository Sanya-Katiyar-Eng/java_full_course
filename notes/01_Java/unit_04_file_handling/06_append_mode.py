
NOTES = {
    "append_mode": {
        "title": "Append Mode in Java",
        "content": """
## Append Mode in Java

Append mode is used to add new data at the end of an existing file
without deleting its previous content.

### Syntax

```java
FileWriter writer = new FileWriter("data.txt", true);
```

The second argument `true` enables append mode.

### Example

```java
import java.io.FileWriter;

public class Main {
    public static void main(String[] args) {
        try {
            FileWriter writer =
                new FileWriter("data.txt", true);

            writer.write("New data added\\n");

            writer.close();

            System.out.println("Data appended successfully");
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
```

### Difference Between Write and Append Mode

| Write Mode | Append Mode |
|---|---|
| Replaces existing content | Preserves existing content |
| Default mode | Enabled using true |
| Old data may be overwritten | New data added at the end |

### Important Points

- Append mode is enabled using `true`.
- It is commonly used with FileWriter and FileOutputStream.
- Existing file content remains unchanged.
- If the file does not exist, it is generally created.
"""
    }
}
