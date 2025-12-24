# vectorstore/faiss_hnsw_builder.py
import faiss
import pickle
from typing import List, Iterator

# def batch_records(records: List, batch_size: int) -> Iterator[List]:
#     for i in range(0, len(records), batch_size):
#         yield records[i:i + batch_size]

def save_hnsw_faiss_index(
    records: List[dict],
    embeddings,
    index_path: str,
    metadata_path: str
):
    dim = None
    index = None
    metadata = []

    if index is None:
        dim = embeddings.shape[1]
        index = faiss.IndexHNSWFlat(dim, 32)
        index.hnsw.efConstruction = 200
        index.hnsw.efSearch = 50

    faiss.normalize_L2(embeddings)
    index.add(embeddings)

    metadata.extend([r["metadata"] for r in records])

    faiss.write_index(index, index_path)
    with open(metadata_path, "wb") as f:
        pickle.dump(metadata, f)
