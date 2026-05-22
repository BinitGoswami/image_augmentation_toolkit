# Image Augmentation Toolkit

A lightweight, user-friendly desktop application built with Python and Tkinter designed to perform batch image augmentation. This tool simplifies the process of generating multiple variations of images, making it an excellent utility for preparing datasets for computer vision and machine learning models.

## 🚀 Features

- **Intuitive Graphical User Interface (GUI):** Easy-to-use interface powered by Tkinter, allowing users to select directories with a single click.
- **Batch Processing:** Processes all `.png`, `.jpg`, and `.jpeg` images within a selected directory simultaneously.
- **10 Unique Augmentations:** Automatically generates 10 different augmented versions for every single input image.
- **Smart Rotation & Cropping:** Includes a custom algorithm to calculate the largest rotated rectangle, ensuring that rotated images are dynamically cropped to eliminate unwanted black borders.
- **Robust Error Handling:** Provides user feedback through message boxes for success states, errors, or empty folder selections.

## 🛠️ Augmentation Techniques Applied

For each image, the toolkit generates the following 10 variations using the powerful `Pillow` (PIL) library:

1. **Mirroring:** Horizontal reflection.
2. **Flipping:** Vertical reflection.
3. **Color Enhancement:** Boosts color vibrancy by 50% (factor: 1.5).
4. **Brightness Enhancement:** Increases overall brightness by 30% (factor: 1.3).
5. **Contrast Enhancement:** Enhances contrast by 40% (factor: 1.4).
6. **Sharpness Enhancement:** Doubles image sharpness (factor: 2.0).
7. **Color Inversion:** Inverts RGB color channels.
8. **Random Rotation:** Rotates the image by a random angle between -45° and 45°, intelligently cropped to retain maximum content without borders.
9. **Resize & Crop:** Slightly upscales the image (10%) and crops it back to the original dimensions, effectively creating a zoom-in effect.
10. **Warm Color Filter:** Adjusts RGB channels to apply a customized warm temperature filter.

## 💻 Technologies Used

- **Python 3.x:** Core programming language.
- **Tkinter:** Standard GUI library for Python used for building the interface.
- **Pillow (PIL):** Python Imaging Library used for advanced image processing and augmentation.

## ⚙️ Installation & Setup

1. **Clone the repository** (or download the source code):
   ```bash
   git clone <repository-url>
   cd image_augmentation_toolkit
   ```

2. **Set up a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install required dependencies:**
   Use the included `requirements.txt` file to install all necessary packages (`Pillow`):
   ```bash
   pip install -r requirements.txt
   ```
   > **Note:** `tkinter`, `os`, `math`, and `random` are part of Python's standard library and do not need to be installed via `pip`. *(If you are on Linux, you might need to install `python3-tk` via your system's package manager if it's not already installed).*

## 🎮 How to Use

1. **Run the application:**
   ```bash
   python main.py
   ```
2. The GUI window will open. Click on **"Select Folder"**.
3. Choose a folder on your system that contains the images you wish to augment.
4. The application will automatically process all images in the folder and save the 10 variations of each image directly into the same folder, appending `_augmented_1`, `_augmented_2`, etc., to the original filenames.
5. A success message will appear once processing is complete. You can then click **"Exit"** to close the application.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page or submit a pull request if you have ideas for adding new augmentation techniques or improving the smart cropping algorithm.
