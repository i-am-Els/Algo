from matplotlib import pyplot as plt
from vector import Vector


class Cluster(object):
    def __init__(self):
        super().__init__()

    def get_subsets(self) -> list[list['Vector']]:
        """
        Returns the subsets of data points assigned to each cluster after clustering.
        Raises a NotImplementedError if the method is not implemented in a subclass.
        """
        raise NotImplementedError("Subclasses should implement this method.")

    def get_centroids(self) -> list['Vector']:
        """
        Returns the centroids of the clusters after clustering.
        Raises a NotImplementedError if the method is not implemented in a subclass.
        """
        raise NotImplementedError("Subclasses should implement this method.")

    def draw(self):
        """
        Plots the clusters using either a 2D or 3D plot, depending on the dimensions of the data points in the first subset.
        Only 2D and 3D data are supported for plotting; other dimensions will raise a ValueError.
        """
        subsets = self.get_subsets()
        if not subsets:
            raise ValueError("No subsets available for plotting.")
        first_subset = subsets[0]
        if not first_subset:
            raise ValueError("The first subset is empty, cannot determine dimensions.")
        first_point = first_subset[0]
        if first_point.dimensions == 2:
            self.draw_2d_plot()
        elif first_point.dimensions == 3:
            self.draw_3d_plot()
        else:
            raise ValueError("Data points must be 2D or 3D for plotting.")

    def draw_2d_plot(self):
        subsets = self.get_subsets()
        colors = ['r', 'g', 'b', 'c', 'm', 'y', 'k']
        for i, subset in enumerate(subsets):
            x = [point.data[0] for point in subset]
            y = [point.data[1] for point in subset]
            plt.scatter(x, y, c=colors[i % len(colors)], label=f'Cluster {i+1}')
        centroids = self.get_centroids()
        # Plot the centroids
        if centroids:
            centroid_x = [centroid.data[0] for centroid in centroids]
            centroid_y = [centroid.data[1] for centroid in centroids]
            plt.scatter(centroid_x, centroid_y, c='black', marker='x', s=100, label='Centroids')

        plt.xlabel('X')
        plt.ylabel('Y')
        plt.title('K-Means Clustering')
        plt.legend()
        plt.show()

    def draw_3d_plot(self):

        subsets = self.get_subsets()
        colors = ['r', 'g', 'b', 'c', 'm', 'y', 'k']
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        for i, subset in enumerate(subsets):
            x = [point.data[0] for point in subset]
            y = [point.data[1] for point in subset]
            z = [point.data[2] for point in subset]
            ax.scatter(x, y, z, c=colors[i % len(colors)], label=f'Cluster {i+1}')

        centroids = self.get_centroids()
        # Plot the centroids
        if centroids:
            centroid_x = [centroid.data[0] for centroid in centroids]
            centroid_y = [centroid.data[1] for centroid in centroids]
            centroid_z = [centroid.data[2] for centroid in centroids]
            ax.scatter(centroid_x, centroid_y, centroid_z, c='black', marker='x', s=100, label='Centroids')

        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        plt.title('K-Means Clustering (3D)')
        plt.legend()
        plt.show()
