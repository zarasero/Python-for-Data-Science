import os
from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray | None:
    """Load an image, print its format and pixel content in RGB.

    Args:
        path: Path to the image file (JPG/JPEG).

    Returns:
        NumPy array of the image pixels in RGB format, or None on error.
    """
    try:
        if not isinstance(path, str):
            print("Error: Path must be a string.")
            return None

        if not os.path.exists(path):
            print(f"Error: File '{path}' not found.")
            return None

        lower_path = path.lower()
        if not (lower_path.endswith(".jpg") or lower_path.endswith(".jpeg")):
            print("Error: Image format must be .jpg or .jpeg")
            return None

        img = Image.open(path)
        if img.format not in ["JPEG", "JPG"]:
            print("Error: Invalid image format (must be JPEG/JPG).")
            return None

        img_rgb = img.convert("RGB")
        img_array = np.array(img_rgb)

        return img_array

    except Exception as e:
        print(f"Error loading image: {e}")
        return None


def main():
    """Test the ft_load function with animal.jpeg."""
    img = ft_load("animal.jpeg")
    if img is not None:
        print(f"The shape of image is: {img.shape}")
        print(img)


if __name__ == "__main__":
    main()
