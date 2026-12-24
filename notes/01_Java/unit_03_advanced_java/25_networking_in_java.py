
NOTES = {
    "networking_in_java": {
        "title": "Networking in Java",
        "sections": [
            {
                "heading": "1. Introduction to Networking",
                "content": """
Java networking allows applications to communicate over
a network.

Java provides networking classes mainly through:
- java.net
- java.io

Common networking concepts:
- IP address
- Port number
- Client
- Server
- Socket
- TCP
- UDP

A socket is an endpoint used for communication between
two programs over a network.
"""
            },
            {
                "heading": "2. IP Address and Port Number",
                "content": """
IP address identifies a device or network interface
on a network.

Port number identifies a communication endpoint associated
with an application or service.

Example:
127.0.0.1:8080

127.0.0.1 = Loopback IP address
8080 = Port number

Important classes:
- InetAddress
- Socket
- ServerSocket
- DatagramSocket
- DatagramPacket
"""
            },
            {
                "heading": "3. InetAddress Class",
                "content": """
InetAddress represents an IP address.

It is used to obtain host and address information.

Example:

```java
import java.net.*;

class Main {
    public static void main(String[] args)
            throws UnknownHostException {

        InetAddress address =
            InetAddress.getByName("example.com");

        System.out.println(address.getHostName());
        System.out.println(address.getHostAddress());
    }
}
```

Common methods:
- getByName()
- getAllByName()
- getLocalHost()
- getHostName()
- getHostAddress()

DNS resolution may require network connectivity.
"""
            },
            {
                "heading": "4. TCP Networking",
                "content": """
TCP stands for Transmission Control Protocol.

Features:
- Connection-oriented.
- Reliable data transmission.
- Maintains data order.
- Uses error detection and retransmission mechanisms.
- Commonly used in client-server applications.

Java TCP classes:
- Socket
- ServerSocket

Socket is commonly used by the client.
ServerSocket listens for incoming connections on the server.
"""
            },
            {
                "heading": "5. TCP Server Program",
                "content": """
A ServerSocket listens for client connections.

Example:

```java
import java.io.*;
import java.net.*;

class Server {
    public static void main(String[] args)
            throws IOException {

        try (ServerSocket server =
                 new ServerSocket(5000)) {

            System.out.println("Server waiting...");

            try (Socket socket = server.accept();
                 BufferedReader in =
                     new BufferedReader(
                         new InputStreamReader(
                             socket.getInputStream()));
                 PrintWriter out =
                     new PrintWriter(
                         socket.getOutputStream(), true)) {

                String message = in.readLine();

                System.out.println("Client: " + message);
                out.println("Message received");
            }
        }
    }
}
```

accept() waits for an incoming connection.

Run the server before running the client.
"""
            },
            {
                "heading": "6. TCP Client Program",
                "content": """
A client connects to a server using Socket.

Example:

```java
import java.io.*;
import java.net.*;

class Client {
    public static void main(String[] args)
            throws IOException {

        try (Socket socket =
                 new Socket("localhost", 5000);
             PrintWriter out =
                 new PrintWriter(
                     socket.getOutputStream(), true);
             BufferedReader in =
                 new BufferedReader(
                     new InputStreamReader(
                         socket.getInputStream()))) {

            out.println("Hello Server");

            System.out.println(in.readLine());
        }
    }
}
```

The client sends a message and receives the server response.

Run both programs on the same machine for this example.
"""
            },
            {
                "heading": "7. UDP Networking",
                "content": """
UDP stands for User Datagram Protocol.

Features:
- Connectionless.
- Does not guarantee delivery.
- Does not guarantee ordering.
- Lower protocol overhead than TCP.
- Suitable for applications where low latency is important.

Java UDP classes:
- DatagramSocket
- DatagramPacket

UDP communication uses datagrams instead of a TCP connection.
"""
            },
            {
                "heading": "8. UDP Example",
                "content": """
Example of sending a UDP datagram:

```java
import java.net.*;

class UDPClient {
    public static void main(String[] args)
            throws Exception {

        try (DatagramSocket socket =
                 new DatagramSocket()) {

            String message = "Hello UDP";

            byte[] data = message.getBytes();

            InetAddress address =
                InetAddress.getByName("localhost");

            DatagramPacket packet =
                new DatagramPacket(
                    data,
                    data.length,
                    address,
                    5001
                );

            socket.send(packet);

            System.out.println("Message sent");
        }
    }
}
```

A UDP receiver must bind to the destination port and call
receive() to obtain the datagram.
"""
            },
            {
                "heading": "9. TCP vs UDP",
                "content": """
TCP:
- Connection-oriented.
- Reliable delivery.
- Maintains byte-stream order.
- Uses connection establishment.
- Example: Socket and ServerSocket.

UDP:
- Connectionless.
- No delivery guarantee.
- No ordering guarantee.
- Uses datagrams.
- Example: DatagramSocket and DatagramPacket.
"""
            },
            {
                "heading": "10. URL and URLConnection",
                "content": """
URL stands for Uniform Resource Locator.

Java provides URL and URLConnection classes for working
with network resources.

Example:

```java
import java.net.*;

class Main {
    public static void main(String[] args)
            throws Exception {

        URL url = new URL("https://example.com");

        URLConnection connection =
            url.openConnection();

        System.out.println(connection.getContentType());
    }
}
```

Modern applications commonly use java.net.http.HttpClient
for HTTP requests.
"""
            },
            {
                "heading": "11. Important Exam Points",
                "content": """
- java.net is the main networking package.
- InetAddress represents an IP address.
- Socket is used for TCP client communication.
- ServerSocket listens for TCP connections.
- accept() waits for an incoming connection.
- DatagramSocket supports UDP communication.
- DatagramPacket represents a UDP datagram.
- TCP is connection-oriented.
- UDP is connectionless.
- TCP provides reliable ordered byte-stream delivery.
- UDP does not guarantee delivery or ordering.
- A port identifies an application endpoint.
"""
            }
        ],
        "related": [
            ("Exception Handling", "exception_handling"),
            ("Multithreading", "multithreading"),
            ("Inter-Thread Communication", "inter_thread_communication")
        ]
    }
}
