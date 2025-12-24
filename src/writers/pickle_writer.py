import pickle

def save_pickle_embeddings(embeddings, records, path):
    with open(path, "wb") as f:
        pickle.dump(
            {
                "embeddings": embeddings,
                "records": records
            },
            f
        )
