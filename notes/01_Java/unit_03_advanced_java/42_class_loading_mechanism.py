
NOTES = {
    "class_loading_mechanism": {
        "title": "Java Class Loading Mechanism",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
Class loading is the process through which JVM loads class definitions into memory when they are needed.

Java uses class loaders to locate and load class files.
"""
            },
            {
                "heading": "2. Types of Class Loaders",
                "text": """
Bootstrap Class Loader:
Loads core Java platform classes.

Platform Class Loader:
Loads platform modules and other platform classes.

Application Class Loader:
Loads application classes from the classpath or application module path.

Custom Class Loader:
A developer can create a custom class loader by extending ClassLoader.
"""
            },
            {
                "heading": "3. Parent Delegation Model",
                "text": """
Java class loaders generally follow the parent delegation model.

When a class loader receives a request:
1. It checks whether the class has already been loaded.
2. It delegates the request to its parent.
3. The parent attempts to load the class.
4. If the parent cannot load it, the current loader attempts to load it.

This helps prevent unnecessary reloading of core Java classes.
"""
            },
            {
                "heading": "4. Class.forName()",
                "text": """
Class.forName() can load a class using its fully qualified name.

Example:

public class Main {
    public static void main(String[] args)
            throws ClassNotFoundException {

        Class<?> cls = Class.forName("java.lang.String");

        System.out.println(cls.getName());
    }
}

Output:
java.lang.String

The one-argument Class.forName() form initializes the class as part of loading it.
"""
            },
            {
                "heading": "5. ClassLoader Methods",
                "text": """
Important methods include:

loadClass():
Loads a class using the class loader's delegation process.

findClass():
Can be overridden to define how a custom class loader locates class bytes.

defineClass():
Converts class bytecode into a Class object.

getParent():
Returns the parent class loader.

getSystemClassLoader():
Returns the system/application class loader.
"""
            },
            {
                "heading": "6. Custom Class Loader",
                "text": """
A custom class loader can be created by extending ClassLoader.

Example:

class MyClassLoader extends ClassLoader {

    public Class<?> loadFromBytes(
            byte[] data, int offset, int length) {

        return defineClass(data, offset, length);
    }
}

The example demonstrates defining a class from bytecode. It does not itself locate or read a class file.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- Bootstrap Class Loader loads core platform classes.
- Platform Class Loader is a standard Java class loader.
- Application Class Loader loads application classes.
- Parent delegation helps protect core classes.
- Class.forName() loads a class by name.
- defineClass() creates a Class object from bytecode.
- Class loading is part of JVM's class-loading subsystem.
"""
            }
        ],
        "related": (
            ("JVM Architecture", "jvm_architecture"),
            ("Reflection API", "reflection_api"),
            ("JVM", "jvm"),
            ("Java Modules", "java_modules")
        )
    }
}
