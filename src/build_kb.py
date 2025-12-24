import argparse
import re
from pathlib import Path
from src.loaders.icd_code_loader import load_icd_txt
from src.loaders.icd_order_loader import parse_icd_order_file
from src.embedders.pubmedbert import PubMedBERTEmbedder
from src.writers.kb_writer import build_knowledge_base

def get_embedder(name: str):
    if name == "pubmedbert":
        return PubMedBERTEmbedder()

    raise ValueError(f"Unknown embedder: {name}")

def safe_name(value: str) -> str:
    """
    Make strings filesystem-safe:
    - remove special chars
    - replace / and spaces
    """
    value = value.lower()
    value = value.replace("/", "-")
    value = value.replace(" ", "_")
    value = re.sub(r"[^a-z0-9._-]", "", value)
    return value

def resolve_output_dir(embedder: str, filename: str) -> Path:
    base = Path("outputs")
    embedder_folder = safe_name(embedder)

    name = filename.lower()

    if "code" in name:
        subfolder = "code"
    elif "order" in name:
        subfolder = "order"
    elif "guideline" in name:
        subfolder = "guidelines"
    else:
        subfolder = "misc"

    return base / embedder_folder / subfolder

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--icd_file", required=True)
    parser.add_argument("--embedder", required=True) # which embedding strategy/approach to use
    parser.add_argument("--faiss_index_type", required=True)
    args = parser.parse_args()
    if "code" in args.icd_file:
        records = load_icd_txt(args.icd_file)
    if "order" in args.icd_file:
        records = parse_icd_order_file(args.icd_file)

    texts = [r["text"] for r in records]

    embedder = get_embedder(args.embedder)
    vectors = embedder.embed(texts)

    output_dir = resolve_output_dir(args.embedder, args.icd_file)
    output_dir.mkdir(parents=True, exist_ok=True)

    build_knowledge_base(
        embeddings=vectors,
        records=records,
        output_dir=output_dir,
        faiss_type=args.faiss_index_type
    )

    print(f"✅ Knowledge base created at: {output_dir}")


if __name__ == "__main__":
    print("started")
    main()