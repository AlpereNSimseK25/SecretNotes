from tkinter import *
from tkinter import messagebox
import base64

#apply cryptography with vigenere ciphher
#https://stackoverflow.com/a/38223403

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

#kaydetme ve şifreleme fonksiyonu
def saveAndEncryptNotes():
    title = titleEntry.get()
    message = secretText.get("1.0",END)
    masterSecret = keyEntry.get()

    if title == "" or message == "" or masterSecret == "":
        messagebox.showinfo(title="Hata!", message="Giriş Alanları Boş Bırakılamaz")
    else:
        #encrypting
        messageEncrypted = encode(masterSecret, message)
        try:
            with open("mySecret.txt", "a") as dataFile:
                dataFile.write(f"{title}\n{messageEncrypted}")
        except FileNotFoundError: #burada mySecret i bulamazsa yapması gerekeni gösterdik bu nedenle doyayı write ile açtı
            with open("mySecret.txt", "w") as dataFile:
                dataFile.write(f"{title}\n{messageEncrypted}")
        finally:
            titleEntry.delete(0, END)
            secretText.delete("1.0", END)
            keyEntry.delete(0, END)

def decryptNotes():
    mesageEncrypted = secretText.get("1.0",END)
    masterSecret = keyEntry.get()
    if mesageEncrypted == "" or mesageEncrypted == "":
        messagebox.showinfo(title="Hata", message="Giriş Alanları Boş Bırakılamaz")
    else:
        try:
            messageDecrypted = decode(masterSecret, mesageEncrypted)
            secretText.delete("1.0", END)
            secretText.insert("1.0", messageDecrypted)
        except:
            messagebox.showinfo(title="Hata1", message="Lütfen Şifrelenmiş Bir String Giriniz!")

FONT = ("Verdana", 20, "normal")
window = Tk()
window.title("Secret Notes")
window.minsize(450, 600)

#görsel ekleme
photo = PhotoImage(file="topsecret.png")
canvas = Canvas(height = 200, width=200)
canvas.create_image(100, 100, image=photo)
canvas.pack()

titleLabel = Label(text="Metnin Başlığını Giriniz", font=FONT)
titleLabel.pack()
titleEntry = Entry(width=30)
titleEntry.pack()

secretLabel = Label(text="Gizli Notunuzu Giriniz", font=FONT)
secretLabel.pack()
secretText = Text(width=40, height=10)
secretText.pack()

keyLabel = Label(text="Anahtarınızı Giriniz", font=FONT)
keyLabel.pack()
keyEntry = Entry(width=30)
keyEntry.pack()

saveEncryptButton = Button(text="Save & Encrypt", command=saveAndEncryptNotes)
saveEncryptButton.pack()

decryptButton = Button(text="Decrypt", command=decryptNotes)
decryptButton.pack()

window.mainloop()