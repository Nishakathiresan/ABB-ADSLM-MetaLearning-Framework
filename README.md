# Adaptive Data Science Language Model (ADSLM)

An intelligent, meta-learning framework built for the **ABB Hackathon 2026**. ADSLM acts as an AI orchestrator that interprets natural language queries, automatically selects/configures downstream data science models, and returns explainable engineering insights without manual pipeline construction.

## 🏗️ 7-Layer System Architecture
1. **Input Layer:** `spaCy` NER, REST API, & MQTT Connectors for live sensor tracking.
2. **Understanding Layer:** `Mistral-7B` LLM serving as an Intent Classifier and Schema Mapper.
3. **Retrieval Layer:** Retrieval-Augmented Generation (RAG) using `FAISS` and `Neo4j` domain knowledge graphs.
4. **Model Selection:** Adaptive Router powered by Reinforcement Learning (PPO).
5. **Execution Layer:** Automated machine learning orchestration via `FLAML`, `PyCaret`, and `Prophet`.
6. **Output Layer:** Transparent explainability reports built using `SHAP` and `LIME`.
7. **Feedback Layer:** Continuous evaluations tracked natively in `MLflow` and monitored with `Prometheus`.

## 📦 Core Deliverables Handled
* **ADSLM Model Package:** Fine-tuned Mistral-7B with quantized 4-bit LoRA adapters.
* **Adaptive Router Module (`core_router/`):** RL-trained python library targeting custom DS model selection.
* **REST API Service (`api_service/`):** FastAPI microservice containerized with Docker, exposing `/analyze`, `/explain`, and `/retrain`.
* **Domain RAG Index (`rag_pipeline/`):** 768-dimension FAISS vector store grounded in ABB-specific manuals.

## 📊 Targeted Performance Improvements
* **Model Selection Time:** Reduced from **45 minutes to < 30 seconds** (-98%).
* **Inference Latency (P95):** Maintained strict **< 200 ms** runtime constraints.
* **Task Improvements:** Average of +10% Classification F1 and -27% Forecasting MAPE over basic AutoML baselines.