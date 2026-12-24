
NOTES = {
    "jdbc": {
        "title": "JDBC - Java Database Connectivity",
        "unit": "Unit III - Advanced Java",
        "sections": [
            {
                "heading": "1. Introduction to JDBC",
                "body": '''
JDBC stands for **Java Database Connectivity**.

It is a Java API used to connect Java applications with relational databases and execute SQL statements.

JDBC allows Java programs to:
- Establish database connections.
- Execute SQL queries.
- Insert, update and delete records.
- Retrieve database results.
- Manage database transactions.

Common databases used with JDBC include MySQL, PostgreSQL and Oracle Database.
'''
            },
            {
                "heading": "2. JDBC Architecture",
                "body": '''
JDBC provides communication between a Java application and a database through a JDBC driver.

**Architecture:**

```text
Java Application
       |
       v
    JDBC API
       |
       v
  DriverManager
       |
       v
   JDBC Driver
       |
       v
    Database
```

**Components:**

1. Java Application: Program that performs database operations.
2. JDBC API: Provides interfaces and classes for database access.
3. DriverManager: Manages available JDBC drivers and helps establish connections.
4. JDBC Driver: Enables communication with a specific database.
5. Database: Stores application data.
'''
            },
            {
                "heading": "3. JDBC Drivers",
                "body": '''
JDBC drivers are traditionally classified into four types.

**Type 1: JDBC-ODBC Bridge Driver**
- Converts JDBC calls into ODBC calls.
- Required an ODBC driver.
- Removed from Java 8 and unavailable in modern Java.

**Type 2: Native API Driver**
- Uses database-specific native libraries.
- Requires native installation.

**Type 3: Network Protocol Driver**
- Sends JDBC calls to middleware.
- Middleware communicates with the database.

**Type 4: Thin Driver**
- Pure Java driver.
- Communicates directly using the database protocol.
- Commonly used in modern applications.

**Exam point:** Type 4 is the most commonly used modern JDBC driver category.
'''
            },
            {
                "heading": "4. Important JDBC Interfaces and Classes",
                "body": '''
| Component | Purpose |
|---|---|
| DriverManager | Establishes database connections |
| Connection | Represents a database connection |
| Statement | Executes ordinary SQL statements |
| PreparedStatement | Executes parameterized SQL statements |
| CallableStatement | Calls stored procedures |
| ResultSet | Holds query results |
| SQLException | Represents database access errors |

Most JDBC interfaces are available in `java.sql`.
'''
            },
            {
                "heading": "5. Steps to Connect Java with Database",
                "body": '''
Typical JDBC workflow:

1. Add the database JDBC driver to the project.
2. Define the database URL, username and password.
3. Establish a connection.
4. Create a Statement or PreparedStatement.
5. Execute the SQL query.
6. Process the ResultSet if the query returns rows.
7. Close resources.

**Example connection URL for MySQL:**

```java
String url =
    "jdbc:mysql://localhost:3306/college";
```

Modern JDBC drivers are generally discovered automatically when their driver JAR is on the classpath. Explicit `Class.forName()` is usually not required.
'''
            },
            {
                "heading": "6. Statement Interface",
                "body": '''
Statement is used to execute ordinary SQL statements.

Common methods:

- `executeQuery()` - Executes a query that returns a ResultSet.
- `executeUpdate()` - Executes INSERT, UPDATE or DELETE and returns the affected row count.
- `execute()` - Executes SQL when the result type may vary.

**Example:**

```java
Statement stmt = con.createStatement();

ResultSet rs = stmt.executeQuery(
    "SELECT * FROM students"
);
```

For user-provided values, PreparedStatement is generally safer.
'''
            },
            {
                "heading": "7. PreparedStatement",
                "body": '''
PreparedStatement is used to execute parameterized SQL statements.

It uses `?` placeholders for values.

**Advantages:**
- Helps prevent SQL injection when values are passed as parameters.
- Supports repeated execution.
- Makes parameter handling easier.
- Can improve performance for repeated execution, depending on the driver and database.

**Example:**

```java
String sql =
    "INSERT INTO students(id, name) VALUES (?, ?)";

PreparedStatement ps = con.prepareStatement(sql);

ps.setInt(1, 101);
ps.setString(2, "Aman");

ps.executeUpdate();
```

Parameter indexing starts from 1, not 0.
'''
            },
            {
                "heading": "8. ResultSet",
                "body": '''
ResultSet stores the rows returned by a query.

The cursor initially points before the first row.

The `next()` method moves the cursor to the next row.

Common methods:
- `next()`
- `getInt()`
- `getString()`
- `getDouble()`
- `getDate()`

**Example:**

```java
while (rs.next()) {
    int id = rs.getInt("id");
    String name = rs.getString("name");

    System.out.println(id + " " + name);
}
```

Column values can be retrieved using column labels or valid column indexes.
'''
            },
            {
                "heading": "9. CallableStatement",
                "body": '''
CallableStatement is used to call stored procedures in a database.

**Example:**

```java
CallableStatement cs =
    con.prepareCall("{call getStudents()}");

ResultSet rs = cs.executeQuery();
```

It supports IN, OUT and INOUT parameters for stored procedures.
'''
            },
            {
                "heading": "10. JDBC Transactions",
                "body": '''
A transaction is a group of database operations treated as one logical unit.

JDBC connections use auto-commit mode by default in typical JDBC usage.

To manage multiple operations as one transaction:

```java
con.setAutoCommit(false);

try {
    // SQL operations

    con.commit();
}
catch (SQLException e) {
    con.rollback();
}
```

Important methods:
- `setAutoCommit(false)`
- `commit()`
- `rollback()`

Transactions help maintain database consistency.
'''
            },
            {
                "heading": "11. Exception Handling and Resource Management",
                "body": '''
JDBC operations can throw SQLException.

Use try-with-resources to automatically close JDBC resources.

Resources commonly closed:
- Connection
- Statement
- PreparedStatement
- ResultSet

**Important:** Closing a Connection normally releases its database connection resources. Connection pooling is commonly used in larger applications to reuse connections efficiently.
'''
            }
        ],
        "code": '''import java.sql.*;

public class Main {

    public static void main(String[] args) {

        String url =
            "jdbc:mysql://localhost:3306/college";

        String username = "root";
        String password = "your_password";

        String sql =
            "SELECT id, name FROM students WHERE id = ?";

        try (
            Connection con = DriverManager.getConnection(
                url, username, password
            );

            PreparedStatement ps = con.prepareStatement(sql)
        ) {

            ps.setInt(1, 101);

            try (ResultSet rs = ps.executeQuery()) {

                while (rs.next()) {

                    int id = rs.getInt("id");
                    String name = rs.getString("name");

                    System.out.println(id + " " + name);
                }
            }

        }
        catch (SQLException e) {
            System.out.println("Database error: " + e.getMessage());
        }
    }
}''',
        "output": '''Example output if the database contains the matching record:

101 Aman

Note: Actual output depends on the database and its records.''',
        "related": [
            ("Exception Handling", "exception_handling"),
            ("Try-with-Resources", "throw_throws_finally"),
            ("Generics in Java", "generics"),
            ("Collections Framework", "collections_framework")
        ],
        "exam_points": [
            "JDBC stands for Java Database Connectivity.",
            "JDBC is used to connect Java applications with databases.",
            "JDBC API is mainly available in java.sql.",
            "There are four traditional JDBC driver types.",
            "Type 4 is a pure Java driver.",
            "Connection represents a database connection.",
            "Statement executes ordinary SQL statements.",
            "PreparedStatement uses parameter placeholders.",
            "CallableStatement calls stored procedures.",
            "ResultSet stores query results.",
            "ResultSet.next() moves the cursor forward.",
            "PreparedStatement parameter indexing starts at 1.",
            "executeQuery() returns ResultSet.",
            "executeUpdate() returns the affected row count.",
            "commit() permanently commits the transaction.",
            "rollback() reverses uncommitted transaction changes.",
            "Auto-commit is enabled by default for a new JDBC connection.",
            "Try-with-resources can automatically close JDBC resources.",
            "PreparedStatement helps prevent SQL injection when parameters are used correctly.",
            "The JDBC-ODBC Bridge was removed in Java 8."
        ]
    }
}
