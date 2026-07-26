# RAG Pipeline Architecture

```
[Raw Document / URL]
        |
        v
[Parser Factory] -> (PDF, DOCX, XLSX, CSV, TXT, PPTX, HTML, Markdown)
        |
        v
[Document Chunker] -> (500 tokens, 50 overlap)
        |
        v
[Sentence Transformers] -> Embeddings
        |
        v
[ChromaDB Vector Store] -> (Scoped Collection: campus_ai_{college_id})
        |
        v
[Retriever & Re-Ranker] -> Semantic Search Top-K
        |
        v
[Prompt Engine + LLM] -> Response Generation with Document Citations
```

## Supported Parsers
- PDF, DOCX, XLSX, CSV, TXT, PPTX, HTML, Markdown via `DocumentParserFactory`.

## Vector DB Isolation
- Each college gets a isolated ChromaDB collection prefix (`campus_ai_{college_id}`).
- Document chunks maintain `vector_id` mapping to ChromaDB records.
