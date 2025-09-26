import base64
from Cryptodome.Cipher import AES
from Cryptodome.Random import get_random_bytes
from Cryptodome.Util.Padding import pad,unpad
from Cryptodome.Protocol.KDF import PBKDF2
import os,sys

try:
    key = 'keypassword'
    #iv = 'initializationve'
    salt = 'salt1'

    if not (key and salt):
        raise Exception("Error while fetching details")
except Exception as e:
    print(f"Error : {e}")
    sys.exit(0)

# BS = 16
# pad = lambda data: bytes(data + (BS - len(data)% BS) * chr(BS - len(data)%BS),'utf-8')
# unpad = lambda padded_data: padded_data[0:-ord(padded_data[-1:])]

def get_private_key():
    salt_bytes = salt.encode('utf-8')
    return PBKDF2(key, salt_bytes, dkLen=32, count=1000)


def encrypt(raw):
    iv = get_random_bytes(16)
    raw_bytes = pad(raw.encode('utf-8'),AES.block_size)
    cipher = AES.new(get_private_key(), AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(raw_bytes)
    return base64.b64encode(iv + encrypted).decode('utf-8')

def decrypt(enc):
    data = base64.b64decode(enc)
    iv = data[:16]
    encrypted_bytes = data[16:]
    cipher = AES.new(get_private_key(), AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(encrypted_bytes)
    return unpad(decrypted,AES.block_size).decode('utf-8')

enc_pass = encrypt("12345")
print(f"encrypted password : {enc_pass}")
# print(f"decrypted password : {decrypt(enc_pass)}")