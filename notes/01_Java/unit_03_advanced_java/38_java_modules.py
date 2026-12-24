
NOTES = {
    "java_modules": {
        "title": "Java Module System",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
The Java Module System was introduced in Java 9 through the Java Platform Module System (JPMS).

A module is a group of related packages and resources with a defined identity and explicit dependencies.

Modules help organize large applications, control access, and declare dependencies.
"""
            },
            {
                "heading": "2. Advantages of Modules",
                "text": """
1. Strong encapsulation.
2. Explicit dependency declaration.
3. Better application organization.
4. Improved maintainability.
5. More reliable configuration.
"""
            },
            {
                "heading": "3. module-info.java",
                "text": """
The module-info.java file is called the module descriptor.

It declares the module name, dependencies, and accessible packages.

Example:

module com.college.student {
    requires java.sql;
    exports com.college.student;
}

Here:
- module declares a module.
- requires specifies a dependency.
- exports makes a package accessible to other modules.
"""
            },
            {
                "heading": "4. Important Module Directives",
                "text": """
requires:
Declares dependency on another module.

exports:
Makes a package accessible to other modules.

opens:
Allows reflective access to a package.

uses:
Declares a service used by the module.

provides ... with:
Declares a service implementation.

requires transitive:
Makes a dependency available to modules that depend on the current module.

requires static:
Declares a dependency needed at compile time but not necessarily at runtime.
"""
            },
            {
                "heading": "5. Example Module Structure",
                "text": """
project/
    src/
        com.college.student/
            module-info.java
            com/college/student/Student.java

module-info.java:

module com.college.student {
    exports com.college.student;
}

Student.java:

package com.college.student;

public class Student {
    public void display() {
        System.out.println("Student Module");
    }
}
"""
            },
            {
                "heading": "6. Classpath vs Module Path",
                "text": """
Classpath:
- Traditional mechanism for locating classes and JAR files.
- Does not provide the same module-level encapsulation.

Module path:
- Used to locate named modules.
- Supports module dependencies and module descriptors.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- Java Module System was introduced in Java 9.
- module-info.java defines a module.
- requires declares dependencies.
- exports exposes packages.
- opens supports reflective access.
- JPMS provides strong encapsulation.
"""
            }
        ],
        "related": (
            ("Packages", "packages"),
            ("Reflection API", "reflection_api"),
            ("JAR Files", "jar_files")
        )
    }
}
