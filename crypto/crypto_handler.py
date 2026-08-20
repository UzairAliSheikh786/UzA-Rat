#!/usr/bin/env python3

"""
UzA Rat - Educational Cryptography Demonstration

This module demonstrates reversible XOR transformation
for understanding how application-layer data can be
transformed before TCP transmission.

WARNING:
    XOR is NOT secure cryptography.
    This is only an educational demonstration.
"""

def xor_transform(data, key):
    """
    Apply a repeating-key XOR transformation.

    XOR is reversible, so applying the same transformation
    twice restores the original data.
    """

    if not key:
        raise ValueError("Key cannot be empty.")

    result = bytearray()

    for index, byte in enumerate(data):
        key_byte = key[index % len(key)]
        result.append(byte ^ key_byte)

    return bytes(result)


def encrypt_message(message, key):
    """
    Convert plaintext text into demonstration ciphertext.
    """

    plaintext = message.encode("utf-8")

    transformed = xor_transform(
        plaintext,
        key
    )

    # Hex encoding makes the resulting bytes easy to
    # transmit and inspect during the laboratory exercise.
    return transformed.hex().encode("ascii")


def decrypt_message(encrypted_data, key):
    """
    Reverse the encryption process.
    """

    transformed = bytes.fromhex(
        encrypted_data.decode("ascii")
    )

    plaintext = xor_transform(
        transformed,
        key
    )

    return plaintext.decode("utf-8")


if __name__ == "__main__":

    key = b"UzA-Rat-Lab-Key!"

    original = "PING"

    encrypted = encrypt_message(
        original,
        key
    )

    decrypted = decrypt_message(
        encrypted,
        key
    )

    print("Original : ", original)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
