import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def manual_transpose(array: np.ndarray) -> np.ndarray:
    """Transpose a 2D array manually without using library functions.

    Args:
        array: 2D numpy array.

    Returns:
        Transposed 2D numpy array.
    """
    h, w = array.shape
    transposed_list = [[0] * h for _ in range(w)]
    for i in range(h):
        for j in range(w):
            transposed_list[j][i] = array[i][j]
    return np.array(transposed_list)


def main():
    """Load animal.jpeg, cut a square, transpose it, display and print."""
    try:
        img_array = ft_load("animal.jpeg")
        if img_array is None:
            return

        height, width, _ = img_array.shape
        zoom_size = 400
        start_y = height // 2 - zoom_size // 2
        start_x = width // 2 - zoom_size // 2

        square_3d = img_array[
            start_y:start_y + zoom_size,
            start_x:start_x + zoom_size,
            0:1
        ]

        print(f"The shape of image is: {square_3d.shape}")
        print(square_3d)

        # 2D
        square_2d = square_3d[:, :, 0]

        transposed = manual_transpose(square_2d)

        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)
        plt.imshow(transposed, cmap="gray")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
