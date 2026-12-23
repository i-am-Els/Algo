'''
naive K-means implementation

Steps:
1. choose k initial centroids.
2. create subsets by assigning each point to the nearest centroid.
3. Calculate the mean of each subset
4. use those means as the new centroids.
5. Repeat steps 2-4 until the assignments stop changing.

∑i=1 to k ∑x∈Si ||x - μi||^2

variables:
k - number of clusters
d - number of dimensions
n - number of data points
'''

import random
from lib.cluster import Cluster
from lib.vector import Vector

class KMeans(Cluster):
    def __init__(self, k: int, max_iterations: int=100, data: list['Vector']=None):
        super().__init__()
        self.k: int = k
        self.max_iterations: int = max_iterations
        self.data: list['Vector'] = data
        self.centroids: list['Vector'] = None
        self._subsets = None

    def cluster(self):
        """
        Performs the K-means clustering algorithm on the provided data.
        :return: List of subsets, where each subset corresponds to a cluster.
        Raises a ValueError if no data is provided for clustering.
        """
        if self.data is None:
            raise ValueError("No data provided for clustering.")
        if not self.data:
            raise ValueError("Data must contain at least one vector.")
        if self.k <= 0:
            raise ValueError("Number of clusters (k) must be a positive integer.")
        if self.max_iterations <= 0:
            raise ValueError("Maximum iterations must be a positive integer.")
        if self.k > len(self.data):
            raise ValueError("Number of clusters (k) cannot be greater than the number of data points.")
        dimensions = self.data[0].dimensions
        if any(point.dimensions != dimensions for point in self.data):
            raise ValueError("All data vectors must have the same dimensions.")

        self.centroids = self.create_initial_centroids(self.data)
        for _ in range(self.max_iterations):
            subsets = self.create_subsets(self.centroids, self.data)
            subsets, self.centroids = self.resolve_empty_subset_error(
                self.centroids,
                subsets,
                self.data,
            )
            new_centroids = self.update_centroids(subsets)
            if new_centroids == self.centroids:
                break
            self.centroids = new_centroids
        self._subsets = subsets
        return subsets

    def create_initial_centroids(self, data: list['Vector']) -> list:
        """
        Creates initial centroids by randomly selecting k points from the data.
        :param data: List of data points to cluster.
        :return: List of initial centroids.
        """
        # find minimum and maximum values for each dimension to use as space boundaries for random centroid generation
        dimension_values = list(zip(*(point.data for point in data)))
        min_vector = Vector([min(values) for values in dimension_values])
        max_vector = Vector([max(values) for values in dimension_values])

        centroids: list['Vector'] = []
        for _ in range(self.k):
            centroid = Vector([
                round(random.uniform(minimum, maximum), 2)
                for minimum, maximum in zip(min_vector.data, max_vector.data)
            ])
            centroids.append(centroid)
        return centroids

    def create_subsets(self, centroids: list['Vector'], data: list['Vector']=None) -> list[list['Vector']]:
        """
        Creates subsets of data points assigned to each cluster based on the nearest centroid.
        If data is not provided, it uses the data stored in the KMeans instance.
        :param centroids: List of current centroids.
        :param data: Optional list of data points to cluster. If None, uses self.data.
        :return: List of subsets, where each subset corresponds to a cluster.
        Raises a ValueError if data is None and self.data is also None.
        """
        if data is None:
            data = self.data
        if not data:
            raise ValueError("No data provided for subset creation.")
        subsets = [[] for _ in range(self.k)]
        for point in data:
            distances = [point.distance(centroid) for centroid in centroids]
            closest_centroid_index = distances.index(min(distances))
            subsets[closest_centroid_index].append(point)

        return subsets

    def resolve_empty_subset_error(
        self,
        centroids: list['Vector'],
        subsets: list[list['Vector']],
        data: list['Vector'],
    ) -> tuple[list[list['Vector']], list['Vector']]:
        """
        Reinitializes empty clusters at the points farthest from existing centroids.

        :param centroids: Current cluster centroids.
        :param subsets: Data points assigned to each centroid.
        :param data: All data points available for reinitialization.
        :return: Reassigned subsets and the updated centroid list.
        """
        updated_centroids = list(centroids)
        selected_indices = set()

        for cluster_index, subset in enumerate(subsets):
            if subset:
                continue

            candidates = [
                (index, point)
                for index, point in enumerate(data)
                if index not in selected_indices
            ]
            if not candidates:
                raise ValueError("Cannot reinitialize an empty cluster.")

            candidate_index, candidate = max(
                candidates,
                key=lambda item: min(
                    item[1].distance(centroid)
                    for centroid in updated_centroids
                ),
            )
            selected_indices.add(candidate_index)
            updated_centroids[cluster_index] = candidate

        subsets = [[] for _ in range(self.k)]
        for point in data:
            distances = [point.distance(centroid) for centroid in updated_centroids]
            subsets[distances.index(min(distances))].append(point)

        if any(not subset for subset in subsets):
            raise ValueError("Cannot create a non-empty subset for every cluster.")

        return subsets, updated_centroids

    def update_centroids(self, subsets: list[list['Vector']]) -> list['Vector']:
        """
        Updates the centroids based on the mean of each subset.
        :param subsets: List of subsets, where each subset corresponds to a cluster.
        :return: List of updated centroids.
        """
        return [Vector.mean(subset) for subset in subsets]

    def get_subsets(self) -> list[list['Vector']]:
        """
        Returns the subsets of data points assigned to each cluster after clustering.
        Raises a ValueError if the subsets have not been created yet.
        """
        if self._subsets is None:
            raise ValueError("Subsets have not been created yet. Call cluster() first.")
        return self._subsets

    def get_centroids(self) -> list['Vector']:
        """
        Returns the centroids of the clusters after clustering.
        Raises a ValueError if the centroids have not been created yet.
        """
        if self.centroids is None:
            raise ValueError("Centroids have not been created yet. Call cluster() first.")
        return self.centroids
