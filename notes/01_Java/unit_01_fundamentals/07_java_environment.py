
NOTES = {
    "java_environment": {
        "title": "Java Environment and Installation",
        "unit": "Unit I — Java Fundamentals",
        "sections": [
            {
                "heading": "1. What is the Java Environment?",
                "body": """
The Java Environment is the collection of software tools required to develop, compile and execute Java programs.

Its main components are:

1. **JDK:** Provides development tools such as the Java compiler.
2. **JRE:** Provides the runtime environment and libraries needed to execute Java applications.
3. **JVM:** Executes Java bytecode.

Read the detailed explanations: [JDK](?note=jdk), [JRE](?note=jre), [JVM](?note=jvm).
"""
            },
            {
                "heading": "2. Installing Java on Windows",
                "body": """
Follow these steps:

1. Download a JDK distribution from an official provider such as [Oracle Java](https://www.oracle.com/java/technologies/downloads/) or [Eclipse Temurin](https://adoptium.net/).
2. Select the Windows installer matching your system architecture.
3. Run the installer.
4. Complete the installation.
5. Open Command Prompt or PowerShell.
6. Verify the installation using the commands below.

**Important:** Install a JDK, not only a runtime, because Java development requires the compiler `javac`.
"""
            },
            {
                "heading": "3. Verify Java Installation",
                "body": """
Check the installed Java runtime:

```bash
java -version
```

Check the compiler:

```bash
javac -version
```

Find the executable locations on Windows:

```bash
where java
where javac
```

If both `java` and `javac` commands work, the command-line tools are accessible.

The Java runtime version and compiler version should be checked separately.
"""
            },
            {
                "heading": "4. PATH Environment Variable",
                "body": """
**PATH** is an operating-system environment variable containing directories where executable programs can be found.

When you type `java` or `javac` in a terminal, the operating system searches the PATH directories to locate the executable.

For example, a JDK installation may contain:

```text
C:\\Program Files\\Java\\jdk-25\\bin
```

Adding this `bin` directory to PATH allows commands such as `java` and `javac` to run from different directories.

If PATH is not configured correctly, Windows may display:

```text
'javac' is not recognized as an internal or external command
```
"""
            },
            {
                "heading": "5. JAVA_HOME Environment Variable",
                "body": """
**JAVA_HOME** is an environment variable conventionally used by development tools to identify the JDK installation directory.

Example:

```text
JAVA_HOME=C:\\Program Files\\Java\\jdk-25
```

PATH can include:

```text
%JAVA_HOME%\\bin
```

Difference:

| PATH | JAVA_HOME |
|---|---|
| Helps locate executable commands | Identifies the JDK installation directory |
| Contains one or more directories | Usually points to the JDK root |
| Used by the operating system | Used by development tools and scripts |

JAVA_HOME is not mandatory for every Java program, but many tools rely on it.
"""
            },
            {
                "heading": "6. Java Development Workflow",
                "body": """
A Java source file normally has the `.java` extension.

Example: `Main.java`

**Compilation:**

```bash
javac Main.java
```

The compiler produces bytecode in a `.class` file.

**Execution:**

```bash
java Main
```

The Java launcher starts the runtime and executes the class.

Do not normally include `.class` in the execution command.

See [Java Bytecode](?note=bytecode) for the next stage of execution.
"""
            },
            {
                "heading": "7. Troubleshooting Common Problems",
                "body": """
**Problem 1: `java` is not recognized**

Possible cause: JDK bin directory is not available in PATH.

**Problem 2: `javac` is not recognized**

Possible cause: Only a runtime is installed, or the JDK bin directory is missing from PATH.

**Problem 3: Wrong Java version**

Possible cause: Multiple Java installations exist, and PATH points to a different installation.

Useful commands:

```bash
java -version
javac -version
where java
where javac
echo %JAVA_HOME%
```

In PowerShell, use:

```powershell
$env:JAVA_HOME
```
"""
            }
        ],
        "code": """public class Main {
    public static void main(String[] args) {
        System.out.println("Java environment is ready!");
    }
}""",
        "output": "Java environment is ready!",
        "diagram": """digraph JavaSetup {
    rankdir=TB;
    node [shape=box, style="rounded,filled", fillcolor="#E8F0FE"];
    A [label="Download JDK"];
    B [label="Install JDK"];
    C [label="Configure PATH / JAVA_HOME"];
    D [label="Verify java -version"];
    E [label="Verify javac -version"];
    F [label="Write Main.java"];
    G [label="Compile using javac"];
    H [label="Run using java"];
    A -> B -> C -> D -> E -> F -> G -> H;
}""",
        "related": [
            ("JDK", "jdk"),
            ("JRE", "jre"),
            ("JVM", "jvm"),
            ("Java Bytecode", "bytecode"),
            ("Structure of First Java Program", "first_program")
        ],
        "exam_points": [
            "JDK is required for Java development.",
            "javac is the Java compiler.",
            "java is the Java application launcher.",
            "PATH helps the operating system locate executable commands.",
            "JAVA_HOME conventionally identifies the JDK root directory.",
            "Java source files use the .java extension.",
            "Compiled Java bytecode is stored in .class files.",
            "Use java -version and javac -version to check installations."
        ]
    }
}
