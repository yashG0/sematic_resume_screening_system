from pathlib import Path

from src.services.embedding_service import embedding_service
from src.services.metadata_extraction_service import extract_metadata
from src.services.pdf_parser import pdf_to_text

pdf_path = Path("uploads/resume5.pdf")

text = pdf_to_text(pdf_path)
print(text)
metadata = extract_metadata(text)
embedding_service.load_model()
embedding = embedding_service.generate_embedding(text)

print(metadata)
print(len(embedding))
