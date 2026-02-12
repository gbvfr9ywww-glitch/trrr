import argparse
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding


def encrypt_file(input_file, output_file, key, iv):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    with open(input_file, 'rb') as file:
        plaintext = file.read()

    padder = padding.PKCS7(128).padder()
    padded_plaintext = padder.update(plaintext) + padder.finalize()

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()

    with open(output_file, 'wb') as file:
        file.write(ciphertext)


def main():
    parser = argparse.ArgumentParser(description='Encrypt the input file using AES.')
    parser.add_argument('input_filename', nargs='?', help='The input file to encrypt using AES.')
    parser.add_argument('cipher_filename', nargs='?', help='The output file after encryption using AES.')
    args = parser.parse_args()

    my_name = ""
    while my_name == "":
        my_name = input("Please enter your name and your student id: ")

    if args.input_filename is None:
        args.input_filename = input("Please enter the input filename: ")

    if args.cipher_filename is None:
        args.cipher_filename = input("Please enter the cipher filename: ")

    print(f"Hello, {my_name}! You are about to encrypt the file '{args.input_filename}'")
    print(f"and save the output to '{args.cipher_filename}'.")

    key = os.urandom(32)  # 256-bit AES key
    iv = os.urandom(16)   # 128-bit IV

    encrypt_file(args.input_filename, args.cipher_filename, key, iv)
    print(f"File '{args.input_filename}' has been encrypted to '{args.cipher_filename}'.")

    with open('aes_key.bin', 'wb') as key_file:
        key_file.write(key)
    with open('aes_iv.bin', 'wb') as iv_file:
        iv_file.write(iv)


if __name__ == '__main__':
    main()
