# PDF Tool App using Python
# Install first:
# pip install pypdf

import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfReader, PdfWriter


# Merge PDFs
def merge_pdfs():
    files = filedialog.askopenfilenames(filetypes=[("PDF Files", "*.pdf")])
    
    if not files:
        return

    writer = PdfWriter()

    for file in files:
        reader = PdfReader(file)
        for page in reader.pages:
            writer.add_page(page)

    save_file = filedialog.asksaveasfilename(defaultextension=".pdf")

    if save_file:
        with open(save_file, "wb") as f:
            writer.write(f)

        messagebox.showinfo("Success", "PDFs Merged Successfully!")


# Split PDF
def split_pdf():
    file = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])

    if not file:
        return

    reader = PdfReader(file)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)

        output = f"page_{i+1}.pdf"
        with open(output, "wb") as f:
            writer.write(f)

    messagebox.showinfo("Success", "PDF Split Successfully!")


# Rotate PDF
def rotate_pdf():
    file = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])

    if not file:
        return

    reader = PdfReader(file)
    writer = PdfWriter()

    for page in reader.pages:
        page.rotate(90)
        writer.add_page(page)

    save_file = filedialog.asksaveasfilename(defaultextension=".pdf")

    if save_file:
        with open(save_file, "wb") as f:
            writer.write(f)

        messagebox.showinfo("Success", "PDF Rotated Successfully!")


# Main Window
root = tk.Tk()
root.title("PDF Tool App")
root.geometry("400x300")
root.config(bg="lightblue")

title = tk.Label(root, text="PDF Tool Application", font=("Arial", 18, "bold"), bg="lightblue")
title.pack(pady=20)

btn1 = tk.Button(root, text="Merge PDFs", width=20, command=merge_pdfs)
btn1.pack(pady=10)

btn2 = tk.Button(root, text="Split PDF", width=20, command=split_pdf)
btn2.pack(pady=10)

btn3 = tk.Button(root, text="Rotate PDF", width=20, command=rotate_pdf)
btn3.pack(pady=10)

btn4 = tk.Button(root, text="Exit", width=20, command=root.quit)
btn4.pack(pady=10)

root.mainloop()