from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load an image, print its format and pixel content in RGB."""
    try:
        if not isinstance(path, str):
            print("Error: Path must be a string.")
            return None

        img = Image.open(path)
        if img.mode != "RGB":
            img = img.convert("RGB")

        img_array = np.array(img)
        print(f"The shape of image is: {img_array.shape}")
        print(img_array)
        return img_array

    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return None
    except Exception as e:
        print(f"Error loading image: {e}")
        return None


def main():
    """Testing ft_load directly."""
    print("Testing ft_load...")
    ft_load("landscape.jpg")


if __name__ == "__main__":
    main()
