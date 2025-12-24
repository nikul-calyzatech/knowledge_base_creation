# ICD-10 Knowledge Base Creation

A Python project for building semantic knowledge bases from ICD-10 medical codes using PubMedBERT embeddings and FAISS indexing.

## Overview

This project processes ICD-10 medical codes and creates searchable knowledge bases using:
- **PubMedBERT** for generating medical domain-specific embeddings
- **FAISS** for efficient similarity search indexing (HNSW or Flat)
- **Pickle** for metadata storage

## Features

- Support for both ICD-10 code files and order files
- PubMedBERT embeddings optimized for medical text
- Multiple FAISS index types (HNSW for speed, Flat for accuracy)
- Batch processing for large datasets
- Automatic output organization by embedder and file type

## Project Structure

```
knowledge_base_creation/
├── .venv/                  # Virtual environment (ignored by git)
├── .vscode/               # VS Code configuration
│   └── launch.json        # Debug configuration
├── src/
│   ├── embedders/         # Embedding implementations
│   │   ├── __init__.py
│   │   ├── base.py        # Base embedder interface
│   │   └── pubmedbert.py  # PubMedBERT implementation
│   ├── loaders/           # Data loading utilities
│   │   ├── __init__.py
│   │   ├── icd_code_loader.py    # ICD code file loader
│   │   └── icd_order_loader.py   # ICD order file loader
│   ├── writers/           # Knowledge base writers
│   │   ├── __init__.py
│   │   ├── kb_writer.py         # Main KB builder
│   │   ├── faiss_writer.py      # Flat FAISS index
│   │   ├── faiss_hnsw_writer.py # HNSW FAISS index
│   │   └── pickle_writer.py     # Pickle storage
│   ├── __init__.py
│   └── build_kb.py        # Main entry point
├── inputs/                # Input data files (ignored by git)
│   ├── icd10cm-codes-2026.txt      # Full ICD codes
│   ├── icd10cm-codes-test.txt      # Sample ICD codes
│   ├── icd10cm-order-2026.txt      # Full ICD order file
│   └── icd10cm-order-test.txt      # Sample ICD order file
├── outputs/               # Generated knowledge bases (ignored by git)
│   └── pubmedbert/
│       ├── code/          # Knowledge bases from code files
│       └── order/         # Knowledge bases from order files
├── .gitignore            # Git ignore rules
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Setup

### Prerequisites

- Python 3.8+
- CUDA-compatible GPU (optional, for faster processing)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd knowledge_base_creation
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   
   # On Windows
   .venv\Scripts\activate
   
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your ICD-10 data files**
   - Place your ICD-10 files in the `inputs/` directory
   - Supported formats:
     - **Code files**: `CODE    DESCRIPTION` format
     - **Order files**: `ORDER CODE LEVEL DESCRIPTION` format

## Usage

### Basic Command

```bash
python src/build_kb.py --icd_file <input_file> --embedder <embedder_name> --faiss_index_type <index_type>
```

### Parameters

- `--icd_file`: Path to your ICD-10 input file
- `--embedder`: Embedding model to use (`pubmedbert`)
- `--faiss_index_type`: FAISS index type (`hnsw` or `flat`)

### Examples

#### 1. Process ICD-10 codes with HNSW index
```bash
python src/build_kb.py --icd_file inputs/icd10cm-codes-2026.txt --embedder pubmedbert --faiss_index_type hnsw
```

#### 2. Process ICD-10 order file with Flat index
```bash
python src/build_kb.py --icd_file inputs/icd10cm-order-2026.txt --embedder pubmedbert --faiss_index_type flat
```

#### 3. Test with small sample files
```bash
# Test with code sample
python src/build_kb.py --icd_file inputs/icd10cm-codes-test.txt --embedder pubmedbert --faiss_index_type flat

# Test with order sample
python src/build_kb.py --icd_file inputs/icd10cm-order-test.txt --embedder pubmedbert --faiss_index_type hnsw
```

## Input File Formats

### ICD Code Files
Files containing "code" in the filename are processed as code files:
```
A000    Cholera due to Vibrio cholerae 01, biovar cholerae
A001    Cholera due to Vibrio cholerae 01, biovar eltor
A009    Cholera, unspecified
```

### ICD Order Files
Files containing "order" in the filename are processed as order files:
```
00001 A00 1 Cholera
00002 A000 2 Cholera due to Vibrio cholerae 01, biovar cholerae
00003 A001 2 Cholera due to Vibrio cholerae 01, biovar eltor
```

## Output Structure

Generated knowledge bases are organized as:
```
outputs/
└── <embedder_name>/
    ├── code/              # From code files
    │   ├── kb_<index>.faiss
    │   ├── metadata.pkl
    │   └── embeddings.pkl
    └── order/             # From order files
        ├── kb_<index>.faiss
        ├── metadata.pkl
        └── embeddings.pkl
```

### Output Files

- **`kb_<index>.faiss`**: FAISS search index (hnsw or flat)
- **`metadata.pkl`**: Record metadata (codes, descriptions, hierarchy)
- **`embeddings.pkl`**: Raw embedding vectors

## Index Types

### HNSW (Hierarchical Navigable Small World)
- **Best for**: Large datasets, fast approximate search
- **Trade-off**: Speed vs accuracy
- **Use case**: Production systems requiring fast queries

### Flat
- **Best for**: Smaller datasets, exact search
- **Trade-off**: Accuracy vs speed
- **Use case**: Research, high-precision requirements

## Performance

### Processing Times (Approximate)
- **Small test files** (10 records): ~5 seconds
- **Full ICD-10 dataset** (~25,000 records): ~3-4 hours
- **Batch size**: 32 records per batch
- **GPU acceleration**: Significantly faster with CUDA

### Memory Requirements
- **RAM**: 4-8GB recommended for full datasets
- **Storage**: ~500MB per complete knowledge base
- **GPU**: 2GB+ VRAM recommended for GPU acceleration

## Troubleshooting

### Common Issues

1. **CUDA out of memory**
   - Reduce batch size in `src/embedders/pubmedbert.py`
   - Use CPU instead: set `device="cpu"`

2. **Slow processing**
   - Ensure GPU is being used (check CUDA installation)
   - Consider using smaller test files first

3. **File not found errors**
   - Verify file paths are correct
   - Ensure input files are in the `inputs/` directory

### Performance Optimization

1. **Increase batch size** (if you have more GPU memory):
   ```python
   # In src/embedders/pubmedbert.py
   batch_size=64  # or 128
   ```

2. **Use GPU acceleration**:
   ```bash
   # Verify CUDA is available
   python -c "import torch; print(torch.cuda.is_available())"
   ```

## Development

### Adding New Embedders

1. Create a new embedder class in `src/embedders/`
2. Inherit from `BaseEmbedder`
3. Implement the `embed()` method
4. Register in `get_embedder()` function in `build_kb.py`

### Adding New Index Types

1. Create a new writer in `src/writers/`
2. Implement the indexing logic
3. Update `build_knowledge_base()` in `kb_writer.py`

## Dependencies

Key dependencies include:
- `sentence-transformers`: PubMedBERT embeddings
- `faiss-cpu` or `faiss-gpu`: Vector similarity search
- `torch`: PyTorch for neural networks
- `numpy`: Numerical computations
- `tqdm`: Progress bars

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]

## Support

For issues and questions:
- Check the troubleshooting section above
- Review the example commands
- Ensure all dependencies are properly installed