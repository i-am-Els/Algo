from ..ui import dbscan_display, kmeans_display

supported_algorithms = {
    "kmeans": {
        "name": "KMeans",
        "description": "KMeans clustering algorithm",
        "ui": kmeans_display.KMeansDisplay
    },
    "dbscan": {
        "name": "DBSCAN",
        "description": "DBSCAN clustering algorithm",
        "ui": dbscan_display.DBSCANDisplay
    }
}