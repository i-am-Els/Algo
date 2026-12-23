
# how to setup a virtual environment and install dependencies
# python -m venv venv
# source venv/bin/activate  # On Windows use `venv\Scripts\activate`

import lib.fileio as fileio
from kmeans import KMeans
from sklearn.cluster import KMeans as SKLearnKMeans
from lib.vector import Vector

if __name__ == "__main__":
    # Example usage
    # read data from a csv file
    # data_points = fileio.read_csv_data_from_file("./data/arr/dataset2d.csv")
    # data_points = fileio.read_csv_data_from_file("./data/arr/dataset2d_long.csv")
    data_points = fileio.read_data_from_image("./data/image/neon_A.png")
    kmeans = KMeans(k=3, data=data_points)
    kmeans.cluster()

    # Drawing the clusters and centroids
    kmeans.draw()
    centroids = kmeans.get_centroids()
    print("Centroids:")
    for centroid in centroids:
        print(f"  {centroid}")

    # create an image: divide image into a grid of len(centroids)/2 x len(centroids)/2 and fill each grid cell with the color of the those centroid
    fileio.create_image_from_centroids(centroids, "./data/image/neon_A_centroids.png")


    # Use real Kmeans from scikit-learn for comparison
    
    sk_kmeans = SKLearnKMeans(n_clusters=3, random_state=42)
    sk_kmeans.fit([point.data for point in data_points])
    sk_centroids = sk_kmeans.cluster_centers_
    print("Sklearn Centroids:")
    for centroid in sk_centroids:
        print(f"  {Vector(centroid)}")

    fileio.create_image_from_centroids(sk_centroids, "./data/image/neon_A_sk_centroids.png")
