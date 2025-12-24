from writers.pickle_writer import save_pickle_embeddings
from writers.faiss_writer import save_faiss_index
from writers.faiss_hnsw_writer import save_hnsw_faiss_index

def build_knowledge_base(
    embeddings,
    records,
    output_dir,
    save_pickle=True,
    save_faiss=True,
    faiss_type: str = "flat"
):
    """
    faiss_type:
        - "flat"  → Flat FAISS implementation
        - "hnsw"  → HNSW FAISS implementation
    """

    if save_pickle:
        save_pickle_embeddings(
            embeddings,
            records,
            f"{output_dir}/embeddings.pkl"
        )

    if save_faiss:
        if faiss_type == "flat":
            save_faiss_index(
                embeddings=embeddings,
                records=records,
                index_path=f"{output_dir}/kb_flat.faiss",
                metadata_path=f"{output_dir}/metadata.pkl"
            )

        elif faiss_type == "hnsw":
            save_hnsw_faiss_index(
                embeddings=embeddings,
                records=records,
                index_path=f"{output_dir}/kb_hnsw.faiss",
                metadata_path=f"{output_dir}/metadata.pkl"
            )
        else:
            raise ValueError(f"Unsupported faiss_type: {faiss_type}")

