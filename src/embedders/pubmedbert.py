import numpy as np
import torch
from sentence_transformers import SentenceTransformer
from .base import BaseEmbedder


class PubMedBERTEmbedder(BaseEmbedder):
    def __init__(self, device=None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")

        self.model = SentenceTransformer(
            "NeuML/pubmedbert-base-embeddings",
            device=self.device
        )

        self.model.eval()  # inference mode

    def embed(self, texts):
        """
        Returns:
            np.ndarray of shape (N, dim), dtype=float32
        """

        with torch.no_grad():
            embeddings = self.model.encode(
                texts,
                batch_size=32,
                show_progress_bar=True,
                convert_to_numpy=True,
                normalize_embeddings=False  # IMPORTANT  because we are not indexing/searching here.
            )

        return embeddings.astype(np.float32)
