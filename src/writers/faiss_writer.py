import faiss
import pickle
import numpy as np

def save_faiss_index(embeddings, records, index_path, metadata_path):
    """
    embeddings: np.ndarray (N, dim)
    records: list of ICD metadata
    """

    # Normalize once for cosine similarity
    faiss.normalize_L2(embeddings)

    dim = embeddings.shape[1]

    # Exact cosine similarity index
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)

    # Save index
    faiss.write_index(index, index_path)

    # Save metadata separately
    with open(metadata_path, "wb") as f:
        pickle.dump(records, f)
