
class Vector(object):
    def __init__(self, *args: int | float | list[int | float]):
        """
        Creates a vector from a list or from individual components.

        Examples:
            Vector([1, 2, 3])
            Vector(1, 2, 3)
        """
        super().__init__()
        if len(args) == 1 and isinstance(args[0], list):
            self.data = args[0].copy()
        else:
            self.data = list(args)
        self.dimensions = len(self.data)

    # a method for calculating the Euclidean distance between two vectors.
    def distance(self, other: 'Vector') -> int | float:
        """
        Calculates the Euclidean distance between this vector and another vector.
        :param other: The other vector to calculate the distance to.
        :return: The Euclidean distance as a float.
        Raises a ValueError if the vectors have different dimensions.
        """
        if self.dimensions != other.dimensions:
            raise ValueError("Vectors must have the same dimensions to calculate distance.")
        return sum((a - b) ** 2 for a, b in zip(self.data, other.data)) ** 0.5

    # a method for calculating the mean of a list of vectors.
    @staticmethod
    def mean(vectors: list['Vector']) -> 'Vector':
        """
        Calculates the mean vector from a list of vectors.
        :param vectors: List of vectors to calculate the mean from.
        :return: A new Vector representing the mean of the input vectors.
        Raises a ValueError if the list is empty or if the vectors have different dimensions.
        """
        if not vectors:
            raise ValueError("Cannot calculate mean of an empty list.")
        dimensions = vectors[0].dimensions
        for vector in vectors:
            if vector.dimensions != dimensions:
                raise ValueError("All vectors must have the same dimensions to calculate mean.")
        mean_data = [sum(vector.data[i] for vector in vectors) / len(vectors) for i in range(dimensions)]
        return Vector(mean_data)

    # a method for representing the vector as a string.
    def __str__(self):
        """
        Returns a string representation of the vector.
        :return: A string in the format "Vector([x1, x2, ..., xn])".
        """
        return f"Vector({self.data})"

    def __repr__(self): 
        """
        Returns a string representation of the vector for debugging purposes.
        :return: A string in the format "Vector([x1, x2, ..., xn])".
        """
        return self.__str__()   

    def __eq__(self, other: 'Vector') -> bool:
        """
        Checks if this vector is equal to another vector.
        :param other: The other vector to compare with.
        :return: True if the vectors are equal, False otherwise.
        """
        return self.data == other.data

    def __ne__(self, other: 'Vector') -> bool:
        """
        Checks if this vector is not equal to another vector.
        :param other: The other vector to compare with.
        :return: True if the vectors are not equal, False otherwise.
        """
        return not self.__eq__(other)

    def __getitem__(self, index: int) -> int | float:
        """
        Allows indexing into the vector to access its components.
        :param index: The index of the component to access.
        :return: The value of the component at the specified index.
        Raises an IndexError if the index is out of bounds.
        """
        return self.data[index]

    def __setitem__(self, index: int, value: int | float):
        """
        Allows setting the value of a component in the vector using indexing.
        :param index: The index of the component to set.
        :param value: The new value for the component.
        Raises an IndexError if the index is out of bounds.
        """
        self.data[index] = value

    def __len__(self) -> int:
        """
        Returns the number of dimensions (components) of the vector.
        :return: The number of dimensions as an integer.
        """
        return self.dimensions

    def __add__(self, other: 'Vector') -> 'Vector':
        """
        Adds this vector to another vector.
        :param other: The other vector to add.
        :return: A new Vector representing the sum of the two vectors.
        Raises a ValueError if the vectors have different dimensions.
        """
        if self.dimensions != other.dimensions:
            raise ValueError("Vectors must have the same dimensions to add.")
        return Vector([a + b for a, b in zip(self.data, other.data)])

    def __sub__(self, other: 'Vector') -> 'Vector':
        """
        Subtracts another vector from this vector.
        :param other: The other vector to subtract.
        :return: A new Vector representing the difference of the two vectors.
        Raises a ValueError if the vectors have different dimensions.
        """
        if self.dimensions != other.dimensions:
            raise ValueError("Vectors must have the same dimensions to subtract.")
        return Vector([a - b for a, b in zip(self.data, other.data)])

    def __mul__(self, scalar: int | float) -> 'Vector':
        """
        Multiplies this vector by a scalar.
        :param scalar: The scalar value to multiply with.
        :return: A new Vector representing the scaled vector.
        """
        return Vector([a * scalar for a in self.data])

    def __truediv__(self, scalar: int | float) -> 'Vector':
        """
        Divides this vector by a scalar.
        :param scalar: The scalar value to divide by.
        :return: A new Vector representing the scaled vector.
        Raises a ValueError if the scalar is zero.
        """
        if scalar == 0:
            raise ValueError("Cannot divide by zero.")
        return Vector([a / scalar for a in self.data])

    def __iter__(self):
        """
        Returns an iterator for the vector's components.
        :return: An iterator over the vector's components.
        """
        return iter(self.data) 
    