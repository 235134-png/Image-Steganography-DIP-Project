import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class SteganoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Steganography Tool - DIP Assignment")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f0f0")

        # Variables to store image paths
        self.cover_path = ""
        self.secret_path = ""
        self.stego_img = None

        # --- UI Layout ---
        title = tk.Label(root, text="Image Steganography Tool", font=("Arial", 24, "bold"), bg="#002b5b", fg="white", pady=10)
        title.pack(fill=tk.X)

        # Buttons Frame
        btn_frame = tk.Frame(root, bg="#f0f0f0", pady=20)
        btn_frame.pack()

        tk.Button(btn_frame, text="Select Cover", command=self.load_cover, width=15, bg="#0056b3", fg="white").grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Select Secret", command=self.load_secret, width=15, bg="#0056b3", fg="white").grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Encode", command=self.encode, width=15, bg="#28a745", fg="white").grid(row=0, column=2, padx=10)
        tk.Button(btn_frame, text="Extract Secret", command=self.decode, width=15, bg="#17a2b8", fg="white").grid(row=0, column=3, padx=10)
        tk.Button(btn_frame, text="Save Result", command=self.save_image, width=15, bg="#6c757d", fg="white").grid(row=0, column=4, padx=10)

        # Preview Frame
        self.preview_frame = tk.Frame(root, bg="white", bd=2, relief=tk.SUNKEN)
        self.preview_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)

        self.lbl_cover = tk.Label(self.preview_frame, text="Cover Image Preview", bg="white")
        self.lbl_cover.pack(side=tk.LEFT, expand=True)

        self.lbl_output = tk.Label(self.preview_frame, text="Output Preview", bg="white")
        self.lbl_output.pack(side=tk.RIGHT, expand=True)

    def load_cover(self):
        self.cover_path = filedialog.askopenfilename()
        if self.cover_path:
            img = Image.open(self.cover_path).resize((300, 300))
            img = ImageTk.PhotoImage(img)
            self.lbl_cover.config(image=img)
            self.lbl_cover.image = img

    def load_secret(self):
        self.secret_path = filedialog.askopenfilename()
        if self.secret_path:
            messagebox.showinfo("Success", "Secret Image Selected!")

    def encode(self):
        if not self.cover_path or not self.secret_path:
            messagebox.showerror("Error", "Please select both Cover and Secret images")
            return
        
        cover = cv2.imread(self.cover_path)
        secret = cv2.imread(self.secret_path)
        secret = cv2.resize(secret, (cover.shape[1], cover.shape[0]))
        
        # 2-bit LSB substitution
        self.stego_img = cv2.bitwise_and(cover, 0xFC) | (secret >> 6)
        
        # Show preview
        preview = cv2.cvtColor(self.stego_img, cv2.COLOR_BGR2RGB)
        preview = Image.fromarray(preview).resize((300, 300))
        preview = ImageTk.PhotoImage(preview)
        self.lbl_output.config(image=preview)
        self.lbl_output.image = preview
        messagebox.showinfo("Success", "Encoding Complete!")

    def decode(self):
        file_path = filedialog.askopenfilename(title="Select Encoded Image to Extract from")
        if file_path:
            stego = cv2.imread(file_path)
            extracted = (stego & 0x03) << 6
            
            preview = cv2.cvtColor(extracted, cv2.COLOR_BGR2RGB)
            preview = Image.fromarray(preview).resize((300, 300))
            preview = ImageTk.PhotoImage(preview)
            self.lbl_output.config(image=preview)
            self.lbl_output.image = preview
            messagebox.showinfo("Success", "Extraction Complete!")

    def save_image(self):
        if self.stego_img is not None:
            path = filedialog.asksaveasfilename(defaultextension=".png")
            if path:
                cv2.imwrite(path, self.stego_img)
                messagebox.showinfo("Saved", f"Image saved to {path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SteganoApp(root)
    root.mainloop()