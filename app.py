import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageEnhance


class ImageEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Brightness & Contrast Adjuster")
        self.root.geometry("500x600")

        self.original_image = None
        self.modified_image = None

        # ---------- Buttons ----------
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Open Image", command=self.open_image).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Save Image", command=self.save_image).grid(row=0, column=1, padx=5)

        # ---------- Brightness Slider ----------
        self.brightness_slider = tk.Scale(
            root,
            from_=0.1,
            to=2.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            label="Brightness",
            command=self.update_image
        )
        self.brightness_slider.set(1.0)
        self.brightness_slider.pack(fill="x", padx=20, pady=10)

        # ---------- Contrast Slider ----------
        self.contrast_slider = tk.Scale(
            root,
            from_=0.1,
            to=2.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            label="Contrast",
            command=self.update_image
        )
        self.contrast_slider.set(1.0)
        self.contrast_slider.pack(fill="x", padx=20, pady=10)

        # ---------- Image Display ----------
        self.image_label = tk.Label(root)
        self.image_label.pack(pady=20)

    # ---------- Open Image ----------
    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
        )
        if file_path:
            self.original_image = Image.open(file_path)
            self.modified_image = self.original_image.copy()
            self.show_image(self.modified_image)

    # ---------- Update Image ----------
    def update_image(self, event=None):
        if self.original_image is None:
            return

        img = self.original_image.copy()

        # Apply Brightness
        brightness_value = self.brightness_slider.get()
        img = ImageEnhance.Brightness(img).enhance(brightness_value)

        # Apply Contrast
        contrast_value = self.contrast_slider.get()
        img = ImageEnhance.Contrast(img).enhance(contrast_value)

        self.modified_image = img
        self.show_image(img)

    # ---------- Show Image ----------
    def show_image(self, img):
        display_image = img.resize((400, 400))
        img_tk = ImageTk.PhotoImage(display_image)
        self.image_label.config(image=img_tk)
        self.image_label.image = img_tk

    # ---------- Save Image ----------
    def save_image(self):
        if self.modified_image is None:
            messagebox.showwarning("Warning", "No image to save!")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg")]
        )

        if file_path:
            self.modified_image.save(file_path)
            messagebox.showinfo("Success", "Image saved successfully!")


# ---------- Run App ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEditor(root)
    root.mainloop()
