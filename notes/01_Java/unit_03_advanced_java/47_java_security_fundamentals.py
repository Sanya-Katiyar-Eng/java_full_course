
NOTES = {
    "java_security_fundamentals": {
        "title": "Java Security Fundamentals",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
Java Security refers to the mechanisms used to protect Java applications, data and execution environments from unauthorized access and malicious activities.

Important security goals:
- Confidentiality: Prevent unauthorized access to information.
- Integrity: Prevent unauthorized modification of data.
- Availability: Ensure authorized users can access resources.
- Authentication: Verify identity.
- Authorization: Decide what an authenticated user can access.
"""
            },
            {
                "heading": "2. Java Security Architecture",
                "text": """
Important components include:

Class Loader:
Loads classes and helps maintain separation between class namespaces.

Bytecode Verifier:
Checks bytecode for structural and type-safety rules.

Security APIs:
Provide cryptographic, authentication and permission-related functionality.

Access Control:
Controls access to protected resources.

Modern Java security also relies on operating-system permissions, application design and secure configuration.
"""
            },
            {
                "heading": "3. Authentication vs Authorization",
                "text": """
Authentication:
Verifies who a user is.

Example:
Logging in using a username and password.

Authorization:
Determines what an authenticated user is allowed to do.

Example:
An administrator can manage users, while a normal user can only view permitted records.
"""
            },
            {
                "heading": "4. Secure Password Handling",
                "text": """
Passwords should never be stored as plain text.

Recommended practices:
- Use a password-hashing algorithm designed for passwords.
- Use a unique salt for every password.
- Prefer Argon2id, bcrypt, scrypt or PBKDF2 with appropriate parameters.
- Never log passwords.
- Use secure password-reset mechanisms.

A normal fast hash such as MD5 or SHA-256 alone is not suitable for password storage.
"""
            },
            {
                "heading": "5. Secure Coding Practices",
                "text": """
1. Validate untrusted input.
2. Use PreparedStatement for SQL parameters.
3. Avoid hardcoding passwords and API keys.
4. Keep dependencies updated.
5. Handle exceptions without exposing sensitive information.
6. Apply least-privilege access.
7. Protect sensitive data during transmission.
8. Avoid insecure deserialization.
"""
            },
            {
                "heading": "6. Java Security Manager",
                "text": """
The Java Security Manager historically provided a mechanism for restricting certain operations using security policies.

Important:
The Security Manager was deprecated for removal in Java 17 and permanently disabled in Java 24.

It should not be treated as the primary security mechanism in modern Java applications.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- Authentication verifies identity.
- Authorization controls permissions.
- Bytecode verification checks class-file safety rules.
- Least privilege means giving only necessary permissions.
- Plain-text password storage is insecure.
- Java Security Manager is no longer a modern application security solution.
"""
            }
        ],
        "related": (
            ("JVM Architecture", "jvm_architecture"),
            ("Java Modules", "java_modules"),
            ("JDBC", "jdbc"),
            ("Serialization and Deserialization", "serialization_deserialization")
        )
    }
}
