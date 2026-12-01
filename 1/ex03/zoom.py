import matplotlib.pyplot as plt
from load_image import ft_load


def main():
    """Load animal.jpeg, zoom into a square region, and display it."""
    try:
        img_array = ft_load("animal.jpeg")
        if img_array is None:
            return

        height, width, _ = img_array.shape
        zoom_size = 400
        start_y = height // 2 - zoom_size // 2
        start_x = width // 2 - zoom_size // 2

        zoomed_gray = img_array[
            start_y:start_y + zoom_size,
            start_x:start_x + zoom_size,
            0:1
        ]

        print(f"New shape after slicing: {zoomed_gray.shape}")
        print(zoomed_gray)

        plt.imshow(zoomed_gray[:, :, 0], cmap='gray')
        # plt.title("Zoomed Image")
        # plt.xlabel("X axis (pixels)")
        # plt.ylabel("Y axis (pixels)")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
