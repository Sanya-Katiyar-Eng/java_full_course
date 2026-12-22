
NOTES = {
    "first_program": {
        "title": "Structure of First Java Program",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. First Java Program",
                "body": """
A basic Java program can be written as follows:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
    }
}
```

Output:

```text
Hello, Java!
```

This program contains a class, a main method and a statement that prints a message.
"""
            },
            {
                "heading": "2. Explanation of Each Component",
                "body": """
**public**

An access modifier that allows the class or method to be accessible from other classes, subject to the applicable access rules.

**class**

A Java keyword used to declare a class.

**Main**

The class name. It is an identifier, not a keyword.

**static**

A keyword indicating that the method belongs to the class rather than requiring an instance.

**void**

Specifies that the method does not return a value.

**main**

The conventional entry-point method name used by the standard Java launcher.

**String[] args**

An array of String references that receives command-line arguments.

**System**

A predefined class from the `java.lang` package.

**out**

A static field of System that refers to the standard output stream.

**println()**

A method that prints a value followed by a line terminator.

Important: `String`, `System`, `out` and `println` are not Java keywords.
"""
            },
            {
                "heading": "3. Why is main() Static?",
                "body": """
The standard Java launcher can invoke the conventional main method without first creating an object of the class.

Example:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Program started");
    }
}
```

Because `main()` is static, the launcher can invoke it through the class.

The detailed concept of static members will be covered later in the OOP section. This is an introductory explanation only.
"""
            },
            {
                "heading": "4. Why is the File Name Important?",
                "body": """
When a top-level class is declared `public`, the source file name must match that class name.

Example:

```java
public class Main {
}
```

Correct file name:

```text
Main.java
```

Incorrect file name:

```text
Test.java
```

The compiler reports an error if a public top-level class does not match the source file name.

A source file can contain multiple top-level classes, but at most one of them can be public under the usual file-based compilation rules.
"""
            },
            {
                "heading": "5. Compilation and Execution",
                "body": """
Step 1: Save the source code as `Main.java`.

Step 2: Open the terminal in the same directory.

Step 3: Compile:

```bash
javac Main.java
```

Step 4: Execute:

```bash
java Main
```

The compiler creates `Main.class`, containing bytecode.

The Java runtime then loads and executes the class.

Read [Java Bytecode](?note=bytecode) for the compilation and execution process.
"""
            },
            {
                "heading": "6. Command-Line Arguments",
                "body": """
Command-line arguments are values passed to a Java application when it starts.

They are received in the `String[] args` array.

Example:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("First argument: " + args[0]);
    }
}
```

Compile:

```bash
javac Main.java
```

Run:

```bash
java Main Java
```

Output:

```text
First argument: Java
```

Here, `args[0]` contains `"Java"`.

Array indexing starts from zero. If no argument is supplied, accessing `args[0]` causes an `ArrayIndexOutOfBoundsException`.
"""
            },
            {
                "heading": "7. Curly Braces and Semicolons",
                "body": """
**Curly braces `{ }`**

They define blocks such as class bodies and method bodies.

**Semicolon `;`**

It terminates most Java statements.

Example:

```java
int number = 10;
System.out.println(number);
```

A class declaration and a method declaration do not end with semicolons after their closing braces.
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {

        System.out.println("Welcome to Java!");

        int number = 100;
        System.out.println("Number = " + number);

        if (args.length > 0) {
            System.out.println("Argument = " + args[0]);
        }
    }
}""",
        "output": """Welcome to Java!
Number = 100""",
        "diagram": """digraph FirstProgram {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Main.java"];
    B [label="public class Main"];
    C [label="public static void main(String[] args)"];
    D [label="Statements inside main()"];
    E [label="Compile: javac Main.java"];
    F [label="Main.class (Bytecode)"];
    G [label="Run: java Main"];
    H [label="Program Output"];
    A -> B -> C -> D -> E -> F -> G -> H;
}""",
        "related": [
            ("Java Environment", "java_environment"),
            ("JDK", "jdk"),
            ("JVM", "jvm"),
            ("Java Bytecode", "bytecode"),
            ("Variables", "variables")
        ],
        "exam_points": [
            "The main method is the conventional Java application entry point.",
            "The standard main method is public static void main(String[] args).",
            "main is a method name, not a keyword.",
            "String is a class, not a primitive type.",
            "System is a class from java.lang.",
            "out is a static field of System.",
            "println() prints and terminates the line.",
            "A public top-level class name must match its source file name.",
            "Command-line argument indexing starts from zero.",
            "javac compiles and java launches a Java application."
        ]
    }
}
