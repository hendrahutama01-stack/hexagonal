# Arsitektur Sistem: Dual-Loop Agentic Framework

Deskripsi singkat: Dokumen ini menjelaskan arsitektur Dual-Loop (Fast Reactive Loop + Slow Deliberative Loop) untuk agen otonom yang mengumpulkan, mengevaluasi, dan mengindeks informasi dari web secara berkelanjutan.

## Ringkasan
- Fast Reactive Loop: tindakan taktis real-time (browsing, klik, ekstraksi awal).
- Slow Deliberative Loop: perencanaan strategis, verifikasi kredibilitas, sintesis pengetahuan, dan retraining triggers.

## Diagram Arsitektur

```mermaid
flowchart LR
  subgraph Fast[Fast Reactive Loop]
    A[Task Worker] --> B[Browser Agent (Playwright)]
    B --> C[Preprocessor / Extractor]
    C --> Q[Event Queue / Redis Stream]
  end

  subgraph Shared[Shared Infrastructure]
    Q --> D[Short-term Buffer (Redis)]
    Q --> E[Artifact storage (S3-like)]
    Q --> F[Message Bus (RabbitMQ)]
  end

  subgraph Slow[Slow Deliberative Loop]
    F --> G[Orchestrator / Planner]
    G --> H[LLM-as-Judge / Verifier]
    H --> I[Vector DB (Qdrant/Milvus)]
    H --> J[Knowledge Graph (Neo4j)]
    G --> K[Policy & Retrain Manager]
  end

  %% arrows for monitoring and control
  K --> A
  I --> G
  J --> G

  style Fast fill:#f9f,stroke:#333,stroke-width:1px
  style Slow fill:#9f9,stroke:#333,stroke-width:1px
  style Shared fill:#ff9,stroke:#333,stroke-width:1px
```

## Aliran Data (Data Flow)
1. High-level goal dikirimkan ke `Orchestrator / Planner`.
2. Planner memecahnya menjadi subtasks untuk `Task Worker` (fast loop).
3. `Browser Agent` menavigasi situs, mengekstrak teks, dan mengirim `extract_result` ke `Event Queue`.
4. Slow loop mengkonsumsi batch dari queue; menjalankan `LLM-as-Judge` untuk cross-check dan menghasilkan verdict.
5. Item yang tervalidasi di-embed dan di-ingest ke `Vector DB` dan `Knowledge Graph`.

## Kontrak Layanan (Payload contoh)
- `task` { id, goal, priority, budget_ms }
- `extract_result` { id, task_id, url, text_snippet, snapshot_path, timestamp }
- `credibility_assessment` { extract_id, score, evidence:[url], verdict }
- `embedding_ingest` { id, vector, metadata }

## Orkestrasi & Kebijakan
- Worker pools terpisah untuk fast (browsers) dan slow (LLM-heavy) tasks.
- Setiap task memiliki time & cost budget; gunakan circuit-breaker untuk deteksi blok/ban.

## Penyimpanan & Konsistensi
- Episodic logs (transcript, DOM snapshot) di penyimpanan objek untuk replay.
- Vector DB untuk pencarian semantik; Graph DB untuk hubungan antar-entitas.
- Deduplication via hashing + semantic-similarity threshold sebelum ingest.

## Observability & Metrix
- Prometheus metrics, Grafana dashboard, OpenTelemetry tracing.
- Metrics: extraction success-rate, credibility false-positive rate, avg latency per task, model cost.

## Rekomendasi Tech Stack (lokal / on-device)
- Fast loop: Playwright, headless browsers, lightweight local LLM (Llama/Mistral-mini) untuk parsing.
- Slow loop: FastAPI + Celery/RQ, local/open models for LLM-as-Judge or remote API if GPU limited.
- Storage: Redis, Qdrant, Neo4j, MinIO (S3 compatible).

## Next actions
1. Buat skema JSON Schema untuk `extract_result` dan `credibility_assessment`.
2. Scaffold prototype backend (FastAPI) dengan endpoint `POST /task` dan worker Playwright contoh.
3. Tambahkan contoh unit test dan instruksi setup lokal.

---
File ini dibuat sebagai titik awal arsitektur; beri tahu langkah mana yang mau dijalankan selanjutnya.
