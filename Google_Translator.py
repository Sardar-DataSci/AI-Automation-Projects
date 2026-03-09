# ---------------- IMPORTS ----------------
from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

# ---------------- WINDOW ----------------
root = Tk()
root.title("Translator")
root.geometry("500x600")
root.config(bg="#243082")
lab_txt=Label(root,text="Translator",font=("Time New Roman","30","bold"),fg="white") 
lab_txt.place(x=100,y=40,height=50,width=300)
label_text=Label(root,text="“Built with Python & Tkinter”",font=("Time New Roman","20","bold"),bg="#1e1b4b")
label_text.place(x=300,y=5,height=40,width=400)
# ---------------- TITLE ----------------
Label(
    root,
    text="Translator",
    font=("Times New Roman", 30, "bold"),
    bg="#243082",
    fg="white"
).place(x=100, y=40, height=50, width=300)

# ---------------- MAIN FRAME ----------------
frame = Frame(root, bg="#243082")
frame.pack(fill=BOTH, expand=True)

# ---------------- SOURCE LABEL ----------------
Label(
    frame,
    text="Source Text",
    font=("Times New Roman", 20, "bold"),
    bg="#243082",
    fg="white"
).place(x=100, y=100, height=30, width=300)

# ---------------- SOURCE TEXT ----------------
source_text = Text(frame, font=("Times New Roman", 16))
source_text.place(x=10, y=140, height=120, width=480)

# ---------------- LANGUAGE LIST ----------------
languages = {
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "French": "fr",
    "Arabic": "ar",
    "Spanish": "es"
}

# ---------------- COMBO BOXES ----------------
from_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
from_lang.place(x=10, y=280, height=40, width=150)
from_lang.set("English")

to_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
to_lang.place(x=320, y=280, height=40, width=150)
to_lang.set("Urdu")

# ---------------- TRANSLATE FUNCTION ----------------
def translate_text():
    text = source_text.get("1.0", END).strip()
    if not text:
        return

    translated = GoogleTranslator(
        source=languages[from_lang.get()],
        target=languages[to_lang.get()]
    ).translate(text)

    dest_text.delete("1.0", END)
    dest_text.insert(END, translated)

# ---------------- BUTTON ----------------
Button(
    frame,
    text="Translate",
    font=("Times New Roman", 14, "bold"),
    command=translate_text
).place(x=180, y=280, height=40, width=140)

# ---------------- DEST LABEL ----------------
Label(
    frame,
    text="Destination Text",
    font=("Times New Roman", 20, "bold"),
    bg="#243082",
    fg="white"
).place(x=100, y=340, height=30, width=300)

# ---------------- DEST TEXT ----------------
dest_text = Text(frame, font=("Times New Roman", 16))
dest_text.place(x=10, y=380, height=120, width=480)

root.mainloop()
