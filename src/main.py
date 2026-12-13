
# how to setup a virtual environment and install dependencies
# python -m venv venv
# source venv/bin/activate  # On Windows use `venv\Scripts\activate`

import fileio
from kmeans import KMeans

if __name__ == "__main__":
    # Example usage
    # read data from a csv file
    # data_points = fileio.read_csv_data_from_file("./data/arr/dataset2d.csv")
    data_points = fileio.read_csv_data_from_file("./data/arr/dataset2d_long.csv")
    # data_points = fileio.read_data_from_image("./data/image/neon_A.png")
    kmeans = KMeans(k=3, data=data_points)
    kmeans.cluster()

    # Drawing the clusters and centroids
    kmeans.draw()