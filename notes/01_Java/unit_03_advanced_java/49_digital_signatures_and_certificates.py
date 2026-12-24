
NOTES = {
    "digital_signatures_and_certificates": {
        "title": "Digital Signatures and Certificates",
        "content": """
## Digital Signatures and Certificates

Digital signatures are used to verify the authenticity and integrity
of digital messages or documents.

### Digital Signature

A digital signature is created using the sender's private key.

The receiver verifies it using the sender's public key.

### Working

1. Sender creates a hash of the message.
2. Hash is signed using the sender's private key.
3. Receiver verifies the signature using the public key.
4. Receiver compares the calculated hash with the verified hash.

### Digital Certificate

A digital certificate is an electronic document that connects
a public key with the identity of its owner.

It is generally issued by a Certificate Authority (CA).

### Important Terms

| Term | Meaning |
|---|---|
| Private Key | Secret key used for signing |
| Public Key | Key used for signature verification |
| CA | Certificate Authority |
| PKI | Public Key Infrastructure |
| Hash | Fixed-length message digest |

### Uses

- Secure websites (HTTPS).
- Secure email.
- Software authenticity verification.
- Online transactions.

### Exam Points

- Digital signatures provide authentication and integrity.
- Private key creates the signature.
- Public key verifies the signature.
- CA issues digital certificates.
"""
    }
}
