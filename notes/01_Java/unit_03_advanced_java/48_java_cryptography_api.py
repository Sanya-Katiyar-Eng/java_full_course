
NOTES = {
    "java_cryptography_api": {
        "title": "Java Cryptography API",
        "content": [
            {
                "heading": "1. Introduction",
                "text": """
Cryptography is the technique of protecting information using mathematical algorithms.

Java provides cryptographic functionality through the Java Cryptography Architecture (JCA) and Java Cryptography Extension (JCE).

These APIs support encryption, decryption, hashing, digital signatures and key management.
"""
            },
            {
                "heading": "2. Types of Cryptography",
                "text": """
Symmetric Encryption:
Uses the same secret key for encryption and decryption.

Example:
AES.

Asymmetric Encryption:
Uses a public key and a private key.

Example:
RSA and Elliptic Curve Cryptography.

Hashing:
Converts input data into a fixed-length digest. It is designed as a one-way operation.

Example:
SHA-256.
"""
            },
            {
                "heading": "3. Important Java Cryptography Classes",
                "text": """
MessageDigest:
Used to generate cryptographic hash digests.

Cipher:
Used for encryption and decryption.

KeyGenerator:
Generates secret keys.

KeyPairGenerator:
Generates public-private key pairs.

Signature:
Creates and verifies digital signatures.

SecureRandom:
Generates cryptographically strong random values.
"""
            },
            {
                "heading": "4. Hashing Example",
                "text": """
import java.security.MessageDigest;
import java.util.HexFormat;

public class HashExample {

    public static void main(String[] args)
            throws Exception {

        String message = "Hello Java";

        MessageDigest md =
            MessageDigest.getInstance("SHA-256");

        byte[] digest =
            md.digest(message.getBytes(
                java.nio.charset.StandardCharsets.UTF_8
            ));

        System.out.println(
            HexFormat.of().formatHex(digest)
        );
    }
}

Explanation:
- MessageDigest creates a digest algorithm instance.
- digest() calculates the hash.
- HexFormat converts the byte array into hexadecimal text.

This is a demonstration of hashing, not password storage.
"""
            },
            {
                "heading": "5. AES Encryption",
                "text": """
AES stands for Advanced Encryption Standard.

It is a symmetric block cipher.

Common AES key sizes:
- 128 bits
- 192 bits
- 256 bits

AES is commonly used with authenticated encryption modes such as GCM.

Authenticated encryption protects confidentiality and helps detect tampering.
"""
            },
            {
                "heading": "6. Public Key Cryptography",
                "text": """
Public Key:
Can be shared with others.

Private Key:
Must be kept secret.

Common uses:
- Digital signatures.
- Secure key exchange.
- Encryption in suitable protocols.

RSA and elliptic-curve algorithms are common asymmetric cryptography examples.
"""
            },
            {
                "heading": "7. Important Exam Points",
                "text": """
- JCA provides Java cryptographic architecture.
- Cipher performs encryption and decryption.
- MessageDigest performs hashing.
- Signature supports digital signatures.
- SecureRandom generates secure random values.
- AES is symmetric.
- RSA is asymmetric.
- SHA-256 is a hash algorithm, not an encryption algorithm.
"""
            }
        ],
        "related": (
            ("Java Security Fundamentals", "java_security_fundamentals"),
            ("Serialization and Deserialization", "serialization_deserialization"),
            ("JDBC", "jdbc")
        )
    }
}
