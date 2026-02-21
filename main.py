import tkinter as tk
import os, math, random
from tkinter import filedialog, messagebox
from PIL import Image, ImageEnhance, ImageOps

def largest_rotated_rect(w, h, angle_rad):
    if w <= 0 or h <= 0:
        return 0, 0

    # quadrant = int(math.floor(angle_rad / (math.pi / 2))) & 3
    # sign_alpha = angle_rad if (quadrant & 1) == 0 else math.pi - angle_rad
    # alpha = abs(sign_alpha % math.pi)
    alpha = abs(angle_rad)

    bb_w = w * math.cos(alpha) + h * math.sin(alpha)
    bb_h = w * math.sin(alpha) + h * math.cos(alpha)

    gamma = math.atan2(h, w)
    delta = math.pi - alpha - gamma

    length = h if w < h else w
    d = length * math.cos(alpha)
    a = d * math.sin(alpha) / math.sin(delta)

    y = a * math.cos(gamma)
    x = y * math.tan(gamma)

    return (int(bb_w - 2 * x), int(bb_h - 2 * y))

def rotate_and_crop(image, angle):
    angle_rad = math.radians(angle)
    rotated = image.rotate(angle, expand=True)

    w, h = image.size
    crop_w, crop_h = largest_rotated_rect(w, h, angle_rad)

    rotated_w, rotated_h = rotated.size
    left = (rotated_w - crop_w) // 2
    top = (rotated_h - crop_h) // 2
    right = left + crop_w
    bottom = top + crop_h

    return rotated.crop((left, top, right, bottom))

def augment_image(image):
    augmentations = []

    augmentations.append(ImageOps.mirror(image))
    augmentations.append(ImageOps.flip(image))

    enhancer = ImageEnhance.Color(image)
    augmentations.append(enhancer.enhance(1.5))

    enhancer = ImageEnhance.Brightness(image)
    augmentations.append(enhancer.enhance(1.3))

    enhancer = ImageEnhance.Contrast(image)
    augmentations.append(enhancer.enhance(1.4))

    enhancer = ImageEnhance.Sharpness(image)
    augmentations.append(enhancer.enhance(2.0))

    augmentations.append(ImageOps.invert(image.convert("RGB")))

    angle = random.randint(-45, 45)
    rotated = rotate_and_crop(image, angle)
    augmentations.append(rotated)

    resized = image.resize((int(image.width * 1.1), int(image.height * 1.1)))
    crop_box = (10, 10, image.width, image.height)
    cropped = resized.crop(crop_box)
    augmentations.append(cropped)

    warm_image = image.convert("RGB")
    r, g, b = warm_image.split()
    r = r.point(lambda i: min(255, i + 30))
    g = g.point(lambda i: min(255, i + 15))
    b = b.point(lambda i: max(0, i - 20))
    warm = Image.merge("RGB", (r, g, b))
    augmentations.append(warm)

    return augmentations

def process_folder():
    folder = filedialog.askdirectory()
    if not folder:
        return

    image_list = [f for f in os.listdir(folder) if f.lower().endswith((".png", ".jpg", ".jpeg"))]

    if not image_list:
        messagebox.showinfo("Info", "No image files found in the selected folder.")
        return

    try:
        for image_file in image_list:
            filepath = os.path.join(folder, image_file)
            img = Image.open(filepath).convert("RGB")
            base_name = os.path.splitext(image_file)[0]

            # existing = [f for f in os.listdir(folder) if f.startswith(base_name + "_augmented_")]
            # if len(existing) >= 10:
            #     continue

            augmented = augment_image(img)
            for i, aug in enumerate(augmented):
                save_path = os.path.join(folder, f"{base_name}_augmented_{i+1}.jpg")
                aug.save(save_path)

        messagebox.showinfo("Success", "All images processed and 10 augmentations saved per image!")

    except Exception as e:
        messagebox.showerror("Error", str(e))
        
def on_exit():
    if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
        root.quit()

root = tk.Tk()
root.title("Image Augmentation")
root.geometry("400x300")  # Set window size
root.configure(bg="#f0f0f0")  # Background color
# Frame to center the buttons
frame = tk.Frame(root)
frame.pack(expand=True)

# Buttons
# Buttons with elegant colors
select_button = tk.Button(frame, text="Select Folder", command=process_folder,
                          width=20, height=2, bg="#5dade2", fg="white",
                          activebackground="#3498db", activeforeground="white",
                          font=("Arial", 12, "bold"), bd=0, relief="ridge")
select_button.pack(pady=10)

exit_button = tk.Button(frame, text="Exit", command=on_exit,
                        width=20, height=2, bg="#e74c3c", fg="white",
                        activebackground="#c0392b", activeforeground="white",
                        font=("Arial", 12, "bold"), bd=0, relief="ridge")
exit_button.pack(pady=10)

root.mainloop()