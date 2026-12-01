import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received."""
    inverted = 255 - array
    plt.imshow(inverted)
    plt.title("Invert")
    plt.show()
    return inverted


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keeps only the red channel."""
    red = array.copy()
    red[:, :, 1] = red[:, :, 1] * 0
    red[:, :, 2] = red[:, :, 2] * 0
    plt.imshow(red)
    plt.title("Red")
    plt.show()
    return red


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keeps only the green channel."""
    green = array.copy()
    green[:, :, 0] = green[:, :, 0] - green[:, :, 0]
    green[:, :, 2] = green[:, :, 2] - green[:, :, 2]
    plt.imshow(green)
    plt.title("Green")
    plt.show()
    return green


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keeps only the blue channel."""
    blue = array.copy()
    blue[:, :, 0] = 0
    blue[:, :, 1] = 0
    plt.imshow(blue)
    plt.title("Blue")
    plt.show()
    return blue


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Converts the image to grayscale."""
    grey = array.copy()
    grey_vals = np.sum(array, axis=2) / 3
    grey[:, :, 0] = grey_vals
    grey[:, :, 1] = grey_vals
    grey[:, :, 2] = grey_vals
    plt.imshow(grey.astype(np.uint8))
    plt.title("Grey")
    plt.show()
    return grey


def main():
    """Testing all filters directly."""
    print("Testing filters...")
    array = ft_load("landscape.jpg")
    if array is not None:
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)


if __name__ == "__main__":
    main()
