import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
from modules import image_operations

from modules._int_ import (
    to_gray, blur_image, sharpen_image,
    flip_horizontal, flip_vertical,
    adjust_contrast, detect_faces
)


class ImageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Processing App")

        # Mở to toàn màn hình khi khởi động
        self.root.state('zoomed')

        self.original_image = None
        self.display_image = None

        # Label hiển thị ảnh
        self.image_label = tk.Label(self.root, bg="black")
        self.image_label.pack(fill=tk.BOTH, expand=True)

        # Menu chính
        self.menu = tk.Menu(self.root)
        self.root.config(menu=self.menu)

        # Menu File
        file_menu = tk.Menu(self.menu, tearoff=0)
        file_menu.add_command(label="Open", command=self.open_image)
        file_menu.add_command(label="Reset", command=self.reset_image)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        self.menu.add_cascade(label="File", menu=file_menu)

        # Menu xử lý ảnh
        process_menu = tk.Menu(self.menu, tearoff=0)
        process_menu.add_command(label="chuyển sang ảnh xám", command=lambda: self.process_image(to_gray))
        process_menu.add_command(label="làm mờ ảnh", command=lambda: self.process_image(blur_image))
        process_menu.add_command(label="làm sắc nét ảnh", command=lambda: self.process_image(sharpen_image))
        process_menu.add_command(label="Lật theo chiều ngang", command=lambda: self.process_image(flip_horizontal))
        process_menu.add_command(label="Lật theo chiều dọc", command=lambda: self.process_image(flip_vertical))
        process_menu.add_command(label="điểu chỉnh độ tương phản", command=lambda: self.process_image(adjust_contrast))
        process_menu.add_command(label="phát hiện khuôn mặt", command=lambda: self.process_image(detect_faces))
        self.menu.add_cascade(label="Process", menu=process_menu)

    def update_contrast(self, alpha, beta):
        if self.display_image is not None:
            adjusted = adjust_contrast(self.display_image, alpha=alpha, beta=beta)
            self.display_image = adjusted
            self.show_image()
    # slider để điều chỉnh độ tương phản
    def update_contrast_slider(self, event):
        alpha = self.alpha_slider.get()
        beta = self.beta_slider.get()
        self.update_contrast(alpha, beta)


    
    def open_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")]
        )
        if not path:
            return

        try:
            pil_img = Image.open(path)
            self.original_image = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
            self.display_image = self.original_image.copy()
            self.show_image()
        except Exception as e:
            messagebox.showerror("Error", f"Không thể mở ảnh: {e}")
            self.original_image = None
            self.display_image = None

    def reset_image(self):
        if self.original_image is None:
            messagebox.showwarning("Warning", "Chưa mở ảnh!")
            return
        self.display_image = self.original_image.copy()
        self.show_image()

    def show_image(self):
        if self.display_image is None:
            return

        # Lấy kích thước cửa sổ
        win_w = self.root.winfo_width()
        win_h = self.root.winfo_height()

        # Chuyển ảnh sang RGB
        img_rgb = cv2.cvtColor(self.display_image, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb)

        # Giữ tỷ lệ ảnh khi scale
        img_pil.thumbnail((win_w, win_h), Image.Resampling.LANCZOS)

        img_tk = ImageTk.PhotoImage(img_pil)
        self.image_label.config(image=img_tk)
        self.image_label.image = img_tk

    def process_image(self, func):
        if self.display_image is None:
            messagebox.showwarning("Warning", "Chưa mở ảnh!")
            return
        try:
            self.display_image = func(self.display_image)
            self.show_image()
        except Exception as e:
            messagebox.showerror("Error", f"Lỗi xử lý ảnh: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageApp(root)
    root.mainloop()
