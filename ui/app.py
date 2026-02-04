import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
from core.encoder import encode_image
from core.decoder import decode_image

class StegoApp:
    def __init__(self, root):
        self.root = root
        root.title("Secure Image Steganography")
        root.geometry("500x700")

        self.image_path = None
        self.preview_img = None

        note_text = "Note: This tool uses AES-256 encryption. You must use the EXACT same password to decode as you did to encode."
        tk.Label(root, text=note_text, wraplength=400, fg="#555", font=("Arial", 8, "italic")).pack(pady=5)

        self.select_btn = tk.Button(root, text="Select Image", command=self.open_image, bg="#e1e1e1")
        self.select_btn.pack(pady=10)
        
        self.file_label = tk.Label(root, text="No file selected", fg="gray")
        self.file_label.pack()

        self.canvas = tk.Label(root, text="[ Image Preview ]", width=30, height=10, relief="sunken")
        self.canvas.pack(pady=10)

        tk.Label(root, text="Secret Message:").pack()
        self.msg_entry = tk.Text(root, width=50, height=5)
        self.msg_entry.pack(pady=5)

        tk.Label(root, text="Encryption Password:").pack()
        self.pass_entry = tk.Entry(root, show="*", width=50)
        self.pass_entry.pack(pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Encode & Save", command=self.encode, bg="#c8f7c5", width=15).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Decode Image", command=self.decode, bg="#cfe2ff", width=15).grid(row=0, column=1, padx=5)

        tk.Label(root, text="Decoded Result:", font=("Arial", 10, "bold")).pack()
        self.output_text = tk.Text(root, width=50, height=5, state="disabled", bg="#f8f9fa")
        self.output_text.pack(pady=5)
        
        tk.Button(root, text="Copy Message", command=self.copy_to_clipboard).pack()

    def open_image(self):
        path = filedialog.askopenfilename(filetypes=[("PNG Images", "*.png")])
        if path:
            self.image_path = path
            filename = os.path.basename(path)
            self.file_label.config(text=f"Selected: {filename}", fg="black")
            
            img = Image.open(path)
            img.thumbnail((250, 250))
            self.preview_img = ImageTk.PhotoImage(img)
            self.canvas.config(image=self.preview_img, text="")

    def clear_inputs(self):
        """Clears input fields for the next operation"""
        self.msg_entry.delete("1.0", tk.END)
        self.pass_entry.delete(0, tk.END)

    def encode(self):
        if not self.image_path:
            messagebox.showerror("Error", "Please select an image.")
            return
        
        msg = self.msg_entry.get("1.0", tk.END).strip()
        pwd = self.pass_entry.get()
        
        if not msg or not pwd:
            messagebox.showerror("Error", "Message and Password are required.")
            return

        try:
            out = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Images", "*.png")])
            if out:
                encode_image(self.image_path, out, msg, pwd)
                messagebox.showinfo("Success", "Encoded successfully!")
                self.clear_inputs()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def decode(self):
        pwd = self.pass_entry.get()
        if not self.image_path or not pwd:
            messagebox.showerror("Error", "Image and Password are required.")
            return

        try:
            msg = decode_image(self.image_path, pwd)
            self.output_text.config(state="normal")
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", msg)
            self.output_text.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", "Decryption failed. Check your password.")

    def copy_to_clipboard(self):
        content = self.output_text.get("1.0", tk.END).strip()
        if content:
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            messagebox.showinfo("Clipboard", "Message copied!")


            
