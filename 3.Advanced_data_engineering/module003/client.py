# 1) Install the qrant_client library:
from qrant_client import QRantClient

client = QRantClient(url="http://localhost:6333")
# 2) Create a collection with specific vector parameters:
from qdrant_client.models import Distance, VectorParams

client.recreate_collection(
    collection_name="test_collection",
    vectors_config=VectorParams(size=4, distance=Distance.COSINE),
)

# 3) Insert some data into the collection:
from qdrant_client.models import PointStruct

operation_info = client.upsert(
    collection_name="test_collection",
    wait=True,
    points=[
        PointStruct(id=1, vector=[0.05, 0.61, 0.76, 0.74], payload={"city": "Berlin"}),
        PointStruct(id=2, vector=[0.19, 0.81, 0.75, 0.11], payload={"city": "London"}),
        PointStruct(id=3, vector=[0.36, 0.55, 0.47, 0.94], payload={"city": "Moscow"}),
        PointStruct(id=4, vector=[0.18, 0.01, 0.85, 0.80], payload={"city": "New York"}),
        PointStruct(id=5, vector=[0.24, 0.18, 0.22, 0.44], payload={"city": "Beijing"}),
        PointStruct(id=6, vector=[0.35, 0.08, 0.11, 0.44], payload={"city": "Mumbai"}),
    ],
)
print("# 3) Data inserted successfully.\n")
print(operation_info)

# 4) Perform a search query to find similar vectors:
search_result = client.query_points(
    collection_name="test_collection",
    query_vector=[0.21, 0.51, 0.72, 0.91],
    limit=3,   
).points

print("# 4) Search results:")
print(search_result)

# 5) Add a filter to query

filtered_search_result = client.query_points(
    collection_name="test_collection",
    query_vector=[0.21, 0.51, 0.72, 0.91],
    limit=3,
    filter={"must": [{"key": "city", "match": {"value": "Berlin"}}]},
).points

print("# 5) Filtered search results:")
print(filtered_search_result)

# 6) Experiment with parameters
experiment_result = client.query_points(
    collection_name="test_collection",
    query_vector=[0.21, 0.51, 0.72, 0.91],
    limit=3,
    filter={"must": [{"key": "city", "match": {"value": "Berlin"}}]},
    with_payload=True,
)
print("# 6) Experiment with parameters:")
print(experiment_result)