from vector import Vector


def read_data_from_file(arg1) -> list[Vector]:
        """
        Implement this function to read data from a file and return a list of Vector objects.
        """
        data_points = []
        with open(arg1, 'r') as file:
            for line in file:
                values = list(map(float, line.strip().split()))
                data_points.append(Vector(values))
        return data_points

def read_csv_data_from_file(arg1) -> list[Vector]:
        """
        Implement this function to read data from a CSV file and return a list of Vector objects, removing header
        """
        data_points = []
        with open(arg1, 'r') as file:
            next(file)  # Skip the header line
            for line in file:
                values = list(map(float, line.strip().split(',')))
                data_points.append(Vector(values))
        return data_points

def read_data_from_image(arg1) -> list[Vector]:
        """
        Implement this function to read data from an image file and return a list of Vector objects.
        Each pixel's RGB values will be treated as a vector.
        """
        from PIL import Image
        import numpy as np

        with Image.open(arg1) as image:
            image_data = np.array(image.convert("RGB"))
        data_points = [Vector(pixel.tolist()) for pixel in image_data.reshape(-1, 3)]
        return data_points