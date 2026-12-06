def encrypt(text , shift) :
    result = ""
    
    for char in text :
        if char.isalpha() :
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift ) % 26 + start )
        else :
            result += char
    
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

message = input("Enter Message : ")

try :
    key = int(input("Enter key (number) :"))
except ValueError:
    print("❌ Please enter a valid number 1")
    exit()

encrypted = encrypt(message , key)
print("\nEncrypted :",encrypt)

decrypted = decrypt(encrypted ,  key)
print("Decrypted :",decrypted)