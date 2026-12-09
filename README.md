
# StockGuard AI

## AI-Powered Inventory Stockout Prediction and Replenishment Assistant

![Python](https://img.shields.io/badge/Python-3.14-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![React](https://img.shields.io/badge/React-Frontend-61DAFB)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-orange)
![Database](https://img.shields.io/badge/Database-SQLite-blue)
![LLM](https://img.shields.io/badge/LLM-Qwen2.5-purple)
![RAG](https://img.shields.io/badge/RAG-FAISS-green)
![Slack](https://img.shields.io/badge/Integration-Slack-4A154B)
![CI](https://github.com/karopkds/StockGuard-AI/actions/workflows/ci.yml/badge.svg)

---

## 1. Project Information

| Field | Details |
|---|---|
| Project Name | StockGuard AI |
| Team Name | MLOps Titans |
| Course | AML3303 |
| Program | Artificial Intelligence and Machine Learning |
| Institution | Lambton College, Ottawa |
| Project Theme | Supply Chain Resilience |
| Project Type | End-to-End AI and Machine Learning Application |
| Repository | https://github.com/karopkds/StockGuard-AI |

---

## 2. Project Overview

StockGuard AI is an AI-powered inventory decision-support application designed to identify potential stockout risks and assist inventory managers in making informed replenishment decisions.

The system uses historical retail sales and stockout data to predict whether a product-store combination is at risk of experiencing a stockout during the next seven days.

The application combines traditional machine learning, a large language model, Retrieval-Augmented Generation (RAG), database management, REST APIs, a React frontend, human-in-the-loop approval and real Slack notifications.

StockGuard AI does not automatically place purchase orders. Instead, it provides predictions, policy-based recommendations and escalation alerts to support human decision-making.

---

## 3. Business Problem

Inventory stockouts can negatively affect retail operations through:

- Lost sales opportunities.
- Reduced customer satisfaction.
- Supply chain disruptions.
- Increased emergency replenishment costs.
- Inefficient inventory management.
- Delayed identification of high-risk products.
- Excessive dependence on manual inventory monitoring.

Traditional inventory management processes may react to stockouts only after they occur.

StockGuard AI addresses this problem by identifying potential stockout risks using historical patterns and providing actionable recommendations before a potential shortage.

---

## 4. Project Objectives

The main objectives of StockGuard AI are:

1. Collect and preprocess historical retail inventory data.
2. Develop a machine learning model for seven-day stockout risk prediction.
3. Compare the trained model against baseline approaches.
4. Evaluate model performance using appropriate classification metrics.
5. Provide global and local model explainability.
6. Develop a FastAPI backend for application services.
7. Store inventory records, predictions and alerts in SQLite.
8. Build a React frontend with three functional screens.
9. Implement an LLM-based agent capable of selecting appropriate tools.
10. Retrieve inventory knowledge using RAG.
11. Provide visible document sources for knowledge responses.
12. Implement human approval before sending escalation alerts.
13. Deliver real Slack notifications.
14. Implement automated testing and continuous integration using GitHub Actions.

---

## 5. Key Features

### Inventory Dashboard

- Displays product-store combinations.
- Displays unique product counts.
- Displays total stores.
- Displays historical inventory records.
- Displays historical stockout statistics.
- Displays total generated predictions.
- Displays total created alerts.
- Retrieves actual statistics from the backend database.

### Stockout Prediction

- Allows users to select a store and product.
- Retrieves historical sales and stockout records.
- Generates seven-day stockout risk predictions.
- Displays the model risk score.
- Displays the decision threshold.
- Classifies products as High Risk or Low Risk.
- Provides inventory management recommendations.
- Stores prediction results in the database.

### AI Inventory Assistant

- Accepts natural language inventory questions.
- Identifies user intent.
- Selects appropriate tools.
- Explains why a tool was selected.
- Generates stockout predictions.
- Retrieves inventory policies.
- Supports combined prediction and knowledge requests.
- Displays retrieved document sources and similarity scores.
- Handles invalid product reference IDs.
- Handles unrelated questions without unnecessary tool execution.

### Human-in-the-Loop Alert Management

- Creates pending alerts for high-risk predictions.
- Requires explicit human approval.
- Allows users to approve or reject alerts.
- Sends approved alerts to Slack.
- Prevents rejected alerts from being sent.
- Stores alert lifecycle information in SQLite.

---

## 6. Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Storage Format | Parquet |
| Machine Learning | Scikit-learn |
| Classification Model | Random Forest |
| Model Serialization | Joblib |
| Visualization | Matplotlib, Seaborn |
| Backend | FastAPI |
| API Server | Uvicorn |
| Database | SQLite |
| Frontend | React |
| Frontend Build Tool | Vite |
| Frontend Routing | React Router |
| Large Language Model | Qwen2.5:3b |
| LLM Runtime | Ollama |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Knowledge Retrieval | Retrieval-Augmented Generation |
| External Integration | Slack Incoming Webhook |
| Environment Management | python-dotenv |
| Automated Testing | Pytest |
| Frontend Code Validation | ESLint |
| Version Control | Git |
| Repository Management | GitHub |
| Continuous Integration | GitHub Actions |
| Development Environment | Visual Studio Code |
| ML Experimentation | Jupyter Notebook |

---

## 7. System Architecture

```mermaid
flowchart TD

    subgraph Data_and_ML["Data and Machine Learning Pipeline"]
        A[FreshRetailNet-50K Dataset]
        B[Data Collection and Cleaning]
        C[Exploratory Data Analysis]
        D[Feature Engineering]
        E[Chronological Train Validation Test Split]
        F[Baseline and Random Forest Training]
        G[Model Evaluation and Explainability]
        H[Saved Random Forest Model]

        A --> B
        B --> C
        C --> D
        D --> E
        E --> F
        F --> G
        G --> H
    end

    subgraph Frontend["React Frontend"]
        I[Inventory Dashboard]
        J[Stockout Prediction]
        K[AI Inventory Assistant]
    end

    subgraph Backend["FastAPI Backend"]
        L[REST API]
        M[Prediction Service]
        N[AI Agent]
        O[Alert Management Service]
        P[(SQLite Database)]
    end

    subgraph Knowledge["RAG Knowledge Pipeline"]
        Q[Inventory Policy Documents]
        R[Document Chunking]
        S[Sentence Transformer Embeddings]
        T[(FAISS Vector Store)]
        U[Knowledge Retrieval Tool]
        V[Ollama Qwen2.5 LLM]

        Q --> R
        R --> S
        S --> T
        T --> U
        U --> V
    end

    subgraph Alert_Workflow["Human Approval and Slack"]
        W[Pending Alert]
        X{Human Approval}
        Y[Approved Alert]
        Z[Rejected Alert]
        AA[Send to Slack]
        AB[Slack Notification]

        W --> X
        X -->|Approve| Y
        X -->|Reject| Z
        Y --> AA
        AA --> AB
    end

    I --> L
    J --> L
    K --> L

    L --> M
    L --> N
    L --> O
    L --> P

    B --> P
    H --> M
    M --> P

    N --> V
    N -->|Prediction Tool| M
    N -->|Knowledge Tool| U

    M -->|High Risk Prediction| J
    J -->|Create Alert| O
    O --> W
    O --> P

    subgraph CI["Continuous Integration"]
        AC[GitHub Repository]
        AD[GitHub Actions]
        AE[Install Dependencies]
        AF[Initialize Test Database]
        AG[Run Pytest]
        AH[CI Result]

        AC --> AD
        AD --> AE
        AE --> AF
        AF --> AG
        AG --> AH
    end
```

---

## 8. Dataset

### Dataset Name

FreshRetailNet-50K

### Dataset Source

Dingdong-Inc FreshRetailNet-50K dataset hosted on Hugging Face.

https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K

### Dataset Description

FreshRetailNet-50K is a retail dataset containing historical sales and stockout information for perishable retail products.

The original dataset contains approximately:

- 50,000 retail time series.
- 898 stores.
- 18 cities.
- 865 perishable product SKUs.
- 90 days of historical observations.

The dataset contains anonymized identifiers and historical sales and stockout information.

### Dataset Used in This Project

A subset of the original dataset was selected to make the project computationally manageable.

| Metric | Value |
|---|---:|
| Initial Selected Records | 100,000 |
| Cleaned Records | 99,990 |
| Product-Store Combinations | 1,111 |
| Unique Products | 273 |
| Stores | 13 |
| Historical Stockout Records | 44,416 |
| Historical Non-Stockout Records | 55,574 |
| Historical Stockout Rate | 44.42% |
| Historical Start Date | March 28, 2024 |
| Historical End Date | June 25, 2024 |

### Dataset Limitations

The dataset does not provide all information required for a complete real-world replenishment system.

Unavailable information includes:

- Current physical inventory quantities.
- Supplier lead times.
- Pending purchase order quantities.
- Product procurement costs.
- Actual future customer demand.
- Warehouse capacity.
- Real-time inventory movements.

Therefore, StockGuard AI predicts stockout risk and provides decision-support recommendations rather than calculating exact replenishment quantities.

---

## 9. Data Preprocessing

The following preprocessing steps were performed:

1. Loaded the selected retail dataset.
2. Inspected dataset structure and data types.
3. Examined missing values and data quality.
4. Converted historical dates into appropriate datetime formats.
5. Organized observations by store, product and date.
6. Removed incomplete product-store time series.
7. Prepared daily sales and stockout information.
8. Created historical stockout indicators.
9. Performed exploratory data analysis.
10. Saved the cleaned dataset in Parquet format.

### Data Storage

Raw dataset:

`data/raw/retail_data.parquet`

Processed dataset:

`data/processed/retail_cleaned.parquet`

Parquet was selected because it provides efficient storage and supports structured analytical data.

---

## 10. Exploratory Data Analysis

Exploratory data analysis was performed to understand:

- Historical sales distributions.
- Stockout frequency.
- Product-level stockout patterns.
- Store-level stockout patterns.
- Product category behavior.
- Historical stockout rates.
- Class imbalance.
- Temporal inventory behavior.

The historical daily stockout rate was approximately 44.42%.

The seven-day prediction target has a higher positive-class prevalence because it represents whether at least one stockout occurs during the future seven-day window.

---

## 11. Feature Engineering

Feature engineering was performed to capture historical sales behavior, stockout patterns and calendar information.

The model uses 17 input features.

| Feature | Description |
|---|---|
| store_id | Store identifier |
| product_id | Product identifier |
| first_category_id | First-level product category |
| second_category_id | Second-level product category |
| third_category_id | Third-level product category |
| sales_lag_1 | Sales from the previous day |
| sales_lag_7 | Sales from seven days earlier |
| sales_lag_14 | Sales from fourteen days earlier |
| sales_avg_7 | Historical seven-day average sales |
| sales_avg_14 | Historical fourteen-day average sales |
| stockout_lag_1 | Previous-day stockout indicator |
| stockout_count_7 | Historical seven-day stockout count |
| stockout_count_14 | Historical fourteen-day stockout count |
| stockout_hours_avg_7 | Historical seven-day average stockout hours |
| day_of_week | Day of the week |
| month | Calendar month |
| is_weekend | Weekend indicator |

Categorical identifiers are encoded as part of the machine learning preprocessing pipeline.

Historical features are calculated using observations available before the prediction anchor date.

### Engineered Dataset

| Metric | Value |
|---|---:|
| Engineered Records | 76,659 |
| Positive Target Records | 69,399 |
| Negative Target Records | 7,260 |
| Positive Class Prevalence | 90.53% |
| Input Features | 17 |

---

## 12. Target Variable

The machine learning task is a binary classification problem.

The target indicates whether a product-store combination experiences at least one stockout during the next seven days.

| Target | Meaning |
|---|---|
| 0 | No stockout in the future seven-day window |
| 1 | At least one stockout in the future seven-day window |

For a prediction anchor date `t`, the target window is:

`t + 1` through `t + 7`

Historical input features exclude observations from the anchor date and future target window.

This design reduces temporal data leakage.

---

## 13. Machine Learning Methodology

### Models and Baselines

The following approaches were evaluated:

1. Majority-class baseline.
2. Historical stockout rule-based baseline.
3. Random Forest V1.
4. Random Forest V2 with class balancing.

### Majority-Class Baseline

Predicts the majority target class for every observation.

This baseline helps determine whether a trained model provides value beyond simply predicting the most common class.

### Historical Rule-Based Baseline

Predicts stockout risk based on whether a stockout occurred during the previous seven days.

This provides a practical comparison against a simple inventory monitoring rule.

### Random Forest

Random Forest is an ensemble learning algorithm that combines multiple decision trees.

It was selected because it:

- Supports nonlinear relationships.
- Handles complex interactions between historical features.
- Works effectively with structured tabular data.
- Supports feature importance analysis.
- Provides class scores for threshold-based classification.

### Final Selected Model

Random Forest V1 was selected based on validation performance and the project objective of maintaining high stockout recall while improving balanced accuracy.

---

## 14. Training, Validation and Testing

A chronological split was used instead of randomly shuffling historical observations.

Initial split proportions:

- Training: 60%
- Validation: 25%
- Testing: 15%

A seven-day purge was applied around temporal split boundaries to reduce overlap between future target windows.

### Final Dataset Distribution

| Dataset | Records |
|---|---:|
| Training | 37,774 |
| Validation | 11,110 |
| Testing | 12,221 |
| Purged Records | 15,554 |
| Total | 76,659 |

The training dataset was used to fit the models.

The validation dataset was used for model selection and decision threshold optimization.

The test dataset was reserved for final performance evaluation.

---

## 15. Decision Threshold

The final Random Forest model uses a decision threshold of:

**0.88**

The threshold was selected using validation data to improve balanced accuracy while maintaining a recall target of at least 90%.

### Risk Classification

| Model Risk Score | Classification |
|---|---|
| Below 0.88 | Low Risk |
| Greater than or equal to 0.88 | High Risk |

The risk score represents the model's estimated positive-class score.

It should not be interpreted as a guaranteed or calibrated probability of a future stockout.

---

## 16. Model Performance

### Test Dataset Comparison

| Model | Accuracy | Balanced Accuracy | Recall | Macro F1 |
|---|---:|---:|---:|---:|
| Majority-Class Baseline | 90.94% | 50.00% | 100.00% | 47.63% |
| Historical Rule-Based Baseline | 86.81% | 62.17% | 92.26% | 61.64% |
| Random Forest V1 | 85.41% | 64.20% | 90.10% | 62.03% |

### Final Random Forest Metrics

| Metric | Result |
|---|---:|
| Accuracy | 85.41% |
| Balanced Accuracy | 64.20% |
| Positive-Class Precision | 93.61% |
| Positive-Class Recall | 90.10% |
| Negative-Class Recall | 38.30% |
| Macro F1 Score | 62.03% |
| Average Precision | 95.95% |

### Confusion Matrix

| Actual / Predicted | No Stockout | Stockout |
|---|---:|---:|
| Actual No Stockout | 424 | 683 |
| Actual Stockout | 1,100 | 10,014 |

- True Negatives: 424
- False Positives: 683
- False Negatives: 1,100
- True Positives: 10,014

### Performance Interpretation

The majority-class baseline achieves higher raw accuracy because the seven-day target is highly imbalanced.

However, it cannot identify negative-class observations.

Random Forest V1 provides the highest balanced accuracy among the three approaches shown above.

Compared with the historical rule-based baseline, Random Forest V1 improves balanced accuracy by approximately 2.03 percentage points.

The historical rule-based baseline achieves higher raw accuracy and positive-class recall.

Therefore, the Random Forest improvement is modest and should not be interpreted as superiority across every evaluation metric.

Average precision must also be interpreted relative to the high positive-class prevalence of approximately 90.94% in the test dataset.

---

## 17. Training and Testing Comparison

| Metric | Training | Testing |
|---|---:|---:|
| Accuracy | 92.74% | 85.41% |
| Balanced Accuracy | 77.17% | 64.20% |
| Average Precision | 99.00% | 95.95% |
| Macro F1 Score | 76.41% | 62.03% |

The difference between training and testing performance indicates a generalization gap.

Additional data, model tuning and independent validation would be required before deploying the model in a production inventory environment.

---

## 18. Model Explainability

### Global Explainability

Permutation importance was used to evaluate the contribution of individual features to model performance.

Important features included:

| Feature | Permutation Importance |
|---|---:|
| stockout_count_7 | 0.014417 |
| second_category_id | 0.011255 |
| stockout_hours_avg_7 | 0.009936 |

The results indicate that recent stockout history and product category information contribute to stockout risk prediction.

### Local Explainability

Local sensitivity analysis was performed on three individual test predictions:

- True positive example.
- False positive example.
- False negative example.

Selected feature values were replaced with reference median values to observe changes in the model risk score.

This analysis helps investigate how individual feature changes influence predictions.

The results represent model sensitivity and should not be interpreted as causal explanations.

### Model Artifacts

The trained model and evaluation artifacts are stored in the `models/` directory.

- `stockout_model.joblib`
- `model_metrics.json`
- `model_comparison.csv`
- `feature_importance.csv`
- `train_test_comparison.csv`

---

## 19. Database Design

SQLite is used to store structured application data.

Database location:

`data/stockguard.db`

### Database Tables

| Table | Purpose |
|---|---|
| products | Stores product-store combinations |
| sales_history | Stores historical sales and stockout records |
| predictions | Stores machine learning prediction results |
| alerts | Stores alert information and lifecycle status |

### Entity Relationship Diagram

```mermaid
erDiagram

    PRODUCTS ||--o{ SALES_HISTORY : contains
    PRODUCTS ||--o{ PREDICTIONS : receives
    PREDICTIONS ||--o{ ALERTS : generates

    PRODUCTS {
        integer id PK
        integer store_id
        integer product_id
    }

    SALES_HISTORY {
        integer product_ref_id FK
        date dt
        float sale_amount
        float stockout_hours
        integer daily_stockout
    }

    PREDICTIONS {
        integer prediction_id PK
        integer product_ref_id FK
        date prediction_date
        float risk_score
        string risk_level
    }

    ALERTS {
        integer alert_id PK
        integer prediction_id FK
        string message
        string status
        datetime created_at
        datetime approved_at
        datetime sent_at
    }
```

The diagram represents the principal application entities and relationships.

The product reference ID uniquely identifies a product-store combination within the application.

It is different from the original product ID in the dataset.

---

## 20. FastAPI Backend

FastAPI provides the REST API layer connecting the frontend, database, machine learning model, AI agent and Slack integration.

### Backend Responsibilities

- Retrieve inventory statistics.
- Retrieve product information.
- Retrieve historical sales records.
- Generate stockout predictions.
- Store prediction results.
- Process AI Assistant questions.
- Manage alert lifecycle.
- Send approved Slack notifications.
- Provide application health status.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| GET | `/dashboard` | Retrieve dashboard statistics |
| GET | `/products` | Retrieve product-store combinations |
| GET | `/products/{id}/history` | Retrieve historical sales data |
| POST | `/predict` | Generate stockout prediction |
| POST | `/chat` | Process AI Assistant question |
| GET | `/alerts` | Retrieve alerts |
| POST | `/alerts` | Create a pending alert |
| POST | `/alerts/{alert_id}/approve` | Approve an alert |
| POST | `/alerts/{alert_id}/reject` | Reject an alert |
| POST | `/alerts/{alert_id}/send` | Send an approved alert |

### API Documentation

FastAPI automatically provides interactive Swagger documentation.

http://127.0.0.1:8000/docs

Alternative API documentation:

http://127.0.0.1:8000/redoc

### Health Check Example

Request:

```http
GET /health
```

Response:

```json
{
  "status": "healthy",
  "application": "StockGuard AI"
}
```

### Prediction Request Example

```http
POST /predict
```

```json
{
  "product_ref_id": 1
}
```

### Prediction Response Example

```json
{
  "product_ref_id": 1,
  "store_id": 0,
  "product_id": 4,
  "prediction_date": "2024-06-26",
  "forecast_start": "2024-06-27",
  "forecast_end": "2024-07-03",
  "risk_score": 0.9258603586821362,
  "threshold": 0.88,
  "prediction": 1,
  "risk_level": "High Risk",
  "model_name": "Random Forest V1",
  "prediction_id": 14
}
```

The prediction ID changes when a new prediction is generated.

The example forecast uses historical data and does not represent current inventory conditions.

### Input Validation and Error Handling

The application validates prediction requests and handles conditions such as:

- Invalid product reference IDs.
- Products that do not exist.
- Insufficient historical information.
- Invalid alert state transitions.
- External Slack notification failures.
- Unexpected backend errors.

---

## 21. React Frontend

The frontend is developed using React and Vite.

It communicates with the FastAPI backend using HTTP requests.

The application contains three primary screens.

### Screen 1: Inventory Dashboard

Displays:

- Product-store combinations.
- Unique products.
- Total stores.
- Historical stockout rate.
- Total predictions.
- Total alerts.
- Historical inventory overview.

### Screen 2: Stockout Prediction

Allows users to:

1. Select a product-store combination.
2. Generate a stockout prediction.
3. Review the model risk score.
4. Review the decision threshold.
5. Review historical sales information.
6. Review the recommended action.
7. Create an alert for a high-risk prediction.
8. Approve or reject the alert.
9. Send approved alerts to Slack.

### Screen 3: AI Inventory Assistant

Allows users to:

- Ask inventory-related questions.
- Request product-specific predictions.
- Retrieve inventory policies.
- Combine ML predictions with policy recommendations.
- Review agent tool selection.
- Review tool selection reasoning.
- View document sources and similarity scores.

The integrated frontend uses real backend responses rather than simulated mock responses.

---

## 22. Large Language Model

StockGuard AI uses Qwen2.5:3b through Ollama.

### LLM Responsibilities

- Understand natural language questions.
- Identify user intent.
- Assist with agent tool selection.
- Generate inventory knowledge responses.
- Provide concise inventory management guidance.
- Handle unrelated requests.

### Why Ollama?

Ollama enables local LLM execution.

Benefits include:

- No external paid LLM API requirement.
- Local development and experimentation.
- Reduced dependency on external LLM providers.
- Greater control over the model runtime.
- Ability to run the assistant using locally available resources.

### Model

`qwen2.5:3b`

### Ollama Endpoint

http://localhost:11434

---

## 23. AI Agent and Tool Selection

The AI agent acts as an orchestration layer between user questions and application tools.

The agent selects the appropriate tool based on the user's intent.

### Available Tools

| Tool | Purpose |
|---|---|
| Prediction Tool | Generates stockout predictions for valid product reference IDs |
| Knowledge Tool | Retrieves relevant inventory policies and recommendations |

### Supported Routing Decisions

| Routing Decision | Description |
|---|---|
| prediction_tool | Execute the stockout prediction tool |
| knowledge_tool | Execute the RAG knowledge tool |
| both | Execute prediction and knowledge tools |
| none | Do not execute a tool |

### Agent Workflow

```mermaid
flowchart TD

    A[User Question] --> B[AI Agent]
    B --> C{Identify User Intent}

    C -->|Prediction| D[Validate Product Reference]
    C -->|Knowledge| E[RAG Knowledge Tool]
    C -->|Both| F[Prediction and Knowledge Tools]
    C -->|Unrelated| G[No Tool Selected]

    D --> H{Valid Product}
    H -->|Yes| I[Random Forest Prediction]
    H -->|No| J[Product Not Found Response]

    E --> K[Retrieve Relevant Documents]
    K --> L[Generate Knowledge Answer]

    F --> M[Combined ML and RAG Response]

    I --> N[Structured Agent Response]
    J --> N
    L --> N
    M --> N
    G --> N

    N --> O[React AI Assistant]
```

### Structured Agent Response

The agent returns information such as:

- Original user question.
- Selected tool.
- Tool selection reason.
- Prediction result, when applicable.
- Inventory knowledge answer, when applicable.
- Retrieved document sources.

### Example Questions

Prediction:

> Predict stockout risk for product reference ID 1.

Knowledge:

> What is the inventory replenishment policy?

Combined:

> Predict stockout risk for product reference ID 1 and explain the replenishment policy.

Escalation:

> When should a stockout risk be escalated?

Invalid product:

> Predict stockout risk for product reference ID 999999.

Out-of-domain:

> Who is the president of France?

---

## 24. Prompt Engineering

Three prompt versions were developed and evaluated.

### Prompt Version 1

Initial agent instructions and tool selection behavior.

### Prompt Version 2

Improved instructions covering:

- Tool selection.
- Inventory management boundaries.
- Human approval requirements.
- Restrictions on automatic replenishment.
- More consistent response generation.

### Prompt Version 3

Final prompt configuration used by the application.

The final agent configuration uses a low-variability generation setting with temperature set to zero.

Prompt improvements were evaluated together with retrieval configuration improvements.

The objective was to reduce unsupported answers and improve tool selection consistency.

---

## 25. Retrieval-Augmented Generation

RAG enables the AI Assistant to retrieve relevant information from project-specific inventory documents before generating knowledge responses.

### Knowledge Base

The knowledge base contains five inventory policy documents.

| Document | Purpose |
|---|---|
| replenishment_policy.md | Replenishment guidelines |
| stockout_management.md | Stockout risk management |
| safety_stock.md | Safety stock concepts |
| inventory_best_practices.md | Inventory monitoring practices |
| escalation_policy.md | Escalation and approval procedures |

### RAG Pipeline

```mermaid
flowchart LR

    A[Inventory Documents]
    B[Document Chunking]
    C[Sentence Transformer Embeddings]
    D[(FAISS Index)]
    E[User Question]
    F[Query Embedding]
    G[Similarity Search]
    H[Keyword-Assisted Ranking]
    I[Relevant Document Chunks]
    J[Ollama LLM]
    K[Knowledge Answer and Sources]

    A --> B
    B --> C
    C --> D

    E --> F
    F --> G
    D --> G

    G --> H
    H --> I
    I --> J
    E --> J
    J --> K
```

### Vector Store

The inventory knowledge base contains 28 document chunks.

Vector store files:

- `data/vector_store/inventory.index`
- `data/vector_store/chunks.json`

### Retrieval Improvements

The initial retrieval configuration used the top three matching chunks.

The improved configuration retrieves up to five relevant chunks.

Keyword-assisted ranking was added to improve escalation policy retrieval.

For escalation-related questions, additional ranking weight is assigned to:

- The escalation policy document.
- The Escalation Criteria section.

This helps retrieve policy-specific information that may otherwise be ranked below more general inventory documents.

### Source Attribution

The AI Assistant displays:

- Source document filename.
- Document section heading.
- Similarity score.

Similarity scores indicate retrieval relevance and are not measures of answer correctness.

---

## 26. Agent Evaluation

The AI agent was evaluated using 20 predefined questions.

The evaluation covered:

| Category | Questions |
|---|---:|
| Prediction Requests | 5 |
| Knowledge Requests | 5 |
| Combined Requests | 5 |
| Invalid Product Requests | 3 |
| Unrelated Questions | 2 |
| Total | 20 |

### Final Evaluation Results

| Metric | Result |
|---|---:|
| Tool Routing Accuracy | 20/20 |
| Product Reference Accuracy | 10/10 |
| Prediction Consistency | 10/10 |
| Knowledge Response Availability | 10/10 |
| Manual Answer Assessment | 20/20 |
| Service Errors | 0 |
| Average Response Time | Approximately 1.41 seconds |

### Evaluation Improvement

| Version | Manual Answer Assessment |
|---|---:|
| Initial Version | 18/20 — 90% |
| Improved Version | 19/20 — 95% |
| Final Version | 20/20 — 100% |

### Failure Analysis

#### Failure 1: Unsupported Automatic Replenishment

The initial response incorrectly implied that the system could automatically perform replenishment.

Improvements:

- Added explicit system capability restrictions.
- Clarified that purchase orders are not automatically created.
- Reinforced human approval requirements.

#### Failure 2: Incorrect Escalation Policy Retrieval

The initial retrieval configuration failed to prioritize the relevant escalation criteria.

Improvements:

- Increased the retrieval count.
- Introduced keyword-assisted ranking.
- Prioritized the escalation policy and Escalation Criteria section.

### Evaluation Limitations

The same evaluation questions were reused to measure improvements.

Therefore, the final results represent performance on a predefined regression evaluation set rather than independent generalization to unseen questions.

The evaluated product prediction examples also predominantly represent high-risk cases.

Additional evaluation would be required to measure performance across broader product and question distributions.

### Evaluation Artifacts

- `evaluation/agent_questions.csv`
- `evaluation/evaluate_agent.py`
- `evaluation/agent_results.csv`
- `evaluation/evaluation_metrics.json`
- `evaluation/agent_results_baseline.csv`
- `evaluation/evaluation_metrics_baseline.json`
- `evaluation/agent_results_v2.csv`
- `evaluation/evaluation_metrics_v2.json`
- `evaluation/failure_analysis.md`

---

## 27. Human-in-the-Loop Workflow

StockGuard AI requires explicit human approval before sending inventory escalation alerts.

This prevents the system from automatically executing external escalation actions without user authorization.

### Alert Lifecycle

```mermaid
stateDiagram-v2

    [*] --> Pending

    Pending --> Approved : Human approves
    Pending --> Rejected : Human rejects

    Approved --> Sent : Slack delivery succeeds
    Approved --> Failed : Slack delivery fails

    Rejected --> [*]
    Sent --> [*]
    Failed --> [*]
```

### Alert States

| Status | Description |
|---|---|
| pending | Alert created and awaiting approval |
| approved | Alert approved by the user |
| rejected | Alert rejected by the user |
| sent | Slack notification successfully delivered |
| failed | Slack notification delivery failed |

### Business Rules

- High-risk predictions can be escalated through the frontend.
- Low-risk predictions receive routine monitoring recommendations.
- Pending alerts require approval or rejection.
- Rejected alerts cannot be sent.
- Approved alerts require a separate send action.
- Alert status is recorded in the database.
- Replenishment decisions remain under human control.

---

## 28. Slack Integration

Slack Incoming Webhooks are used to deliver real inventory escalation notifications.

The webhook URL is loaded from an environment variable.

The webhook URL is not stored directly in the source code.

### Notification Workflow

1. Generate a high-risk prediction.
2. Create a pending alert.
3. Review the prediction and recommendation.
4. Approve the alert.
5. Select Send to Slack.
6. Deliver the notification.
7. Update the alert status.

### Example Slack Notification

```text
StockGuard AI - High Stockout Risk

Store: 0
Product: 4
Risk Score: 92.59%
Forecast: 2024-06-27 to 2024-07-03

Recommendation:
Review inventory and replenishment requirements.
```

### Verified Integration

The Slack integration was tested through:

- Backend API requests.
- Automated integration tests.
- React frontend alert management.
- Approved alert delivery.
- Rejected alert handling.

Real Slack notifications were successfully received.

---

## 29. Repository Structure

The following tree shows the principal project directories and files.

```text
StockGuard-AI/
|
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|
|-- backend/
|   |-- api/
|   |   `-- main.py
|   |-- agent/
|   |   |-- agent_service.py
|   |   `-- tools.py
|   |-- services/
|   |   |-- alert_service.py
|   |   `-- slack_service.py
|   |-- database.py
|   |-- init_db.py
|   |-- seed_db.py
|   `-- validate_db.py
|
|-- data/
|   |-- raw/
|   |   `-- retail_data.parquet
|   |-- processed/
|   |   `-- retail_cleaned.parquet
|   |-- vector_store/
|   |   |-- inventory.index
|   |   `-- chunks.json
|   `-- stockguard.db
|
|-- evaluation/
|   |-- agent_questions.csv
|   |-- evaluate_agent.py
|   |-- agent_results.csv
|   |-- evaluation_metrics.json
|   |-- agent_results_baseline.csv
|   |-- evaluation_metrics_baseline.json
|   |-- agent_results_v2.csv
|   |-- evaluation_metrics_v2.json
|   `-- failure_analysis.md
|
|-- frontend/
|   |-- public/
|   |-- src/
|   |   |-- pages/
|   |   |   |-- Dashboard.jsx
|   |   |   |-- Prediction.jsx
|   |   |   `-- Assistant.jsx
|   |   |-- App.jsx
|   |   |-- api.js
|   |   |-- main.jsx
|   |   `-- style.css
|   |-- .env.example
|   |-- package.json
|   |-- package-lock.json
|   `-- vite.config.js
|
|-- models/
|   |-- stockout_model.joblib
|   |-- model_metrics.json
|   |-- model_comparison.csv
|   |-- feature_importance.csv
|   `-- train_test_comparison.csv
|
|-- notebooks/
|-- tests/
|   `-- test_api.py
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
`-- README.md
```

Additional supporting files and directories may exist in the repository.

---

## 30. Installation and Setup

### Prerequisites

Install the following software:

- Python 3.14 or a compatible project environment.
- Node.js and npm compatible with the frontend dependencies.
- Git.
- Ollama.
- Visual Studio Code or another code editor.
- Slack workspace and Incoming Webhook for notification testing.

Recommended system resources:

- At least 8 GB RAM.
- 16 GB RAM recommended for local LLM execution.
- Sufficient disk space for Python dependencies, datasets and the Ollama model.

### Step 1: Clone the Repository

```bash
git clone https://github.com/karopkds/StockGuard-AI.git
```

```bash
cd StockGuard-AI
```

### Step 2: Create a Python Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 3: Install Backend Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Backend Environment Variables

Create a `.env` file in the project root.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Configure the Slack webhook:

```env
SLACK_WEBHOOK_URL=your_slack_incoming_webhook_url
```

Replace the placeholder with a valid Slack Incoming Webhook URL.

Do not commit the actual `.env` file.

### Step 5: Install and Configure Ollama

Download Ollama from:

https://ollama.com/download

Download the required model:

```bash
ollama pull qwen2.5:3b
```

Start Ollama if it is not already running:

```bash
ollama serve
```

Verify installed models:

```bash
ollama list
```

Alternatively, on Windows PowerShell:

```powershell
Invoke-RestMethod http://localhost:11434/api/tags
```

The response should include the Qwen2.5 model.

### Step 6: Initialize the Database

From the project root:

```bash
python backend/init_db.py
```

Populate the database using the processed dataset:

```bash
python backend/seed_db.py
```

Validate database contents:

```bash
python backend/validate_db.py
```

The repository includes database and model artifacts used for the project demonstration.

Database initialization and seeding should be performed when preparing a fresh environment. Back up existing database records before reseeding.

### Step 7: Install Frontend Dependencies

```bash
cd frontend
```

```bash
npm ci
```

### Step 8: Configure Frontend Environment Variables

Create the frontend `.env` file.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Configure:

```env
VITE_USE_MOCK=false
VITE_API_URL=http://127.0.0.1:8000
```

The frontend must use the real backend configuration for the complete application demonstration.

---

## 31. Running the Application

Use separate terminals for the backend and frontend.

Ensure Ollama is running before testing the AI Assistant.

### Terminal 1: FastAPI Backend

From the project root:

```powershell
.\.venv\Scripts\Activate.ps1
```

```bash
python -m uvicorn backend.api.main:app --reload
```

Backend:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

### Terminal 2: React Frontend

From the project root:

```bash
cd frontend
```

```bash
npm run dev
```

Frontend:

http://localhost:5173

### Terminal 3: Ollama Verification

Windows PowerShell:

```powershell
Invoke-RestMethod http://localhost:11434/api/tags
```

### Application Services

| Service | Port |
|---|---:|
| FastAPI | 8000 |
| React Vite | 5173 |
| Ollama | 11434 |

Keep the required services running during application testing.

---

## 32. Application Demonstration

### Scenario 1: Inventory Dashboard

1. Open the frontend.
2. Navigate to Dashboard.
3. Review historical inventory statistics.
4. Review product, store, prediction and alert counts.

### Scenario 2: High-Risk Prediction

1. Navigate to Prediction.
2. Select Store 0, Product 4, Reference ID 1.
3. Click Predict Risk.
4. Review the model output.

Expected example:

| Parameter | Value |
|---|---|
| Product Reference ID | 1 |
| Store ID | 0 |
| Product ID | 4 |
| Risk Score | Approximately 92.59% |
| Threshold | 88% |
| Classification | High Risk |
| Model | Random Forest V1 |

### Scenario 3: Human Approval and Slack

1. Generate a high-risk prediction.
2. Click Create Slack Alert.
3. Verify the pending status.
4. Click Approve Alert.
5. Verify the approved status.
6. Click Send to Slack.
7. Verify notification delivery.

### Scenario 4: Alert Rejection

1. Generate another high-risk prediction.
2. Create an alert.
3. Click Reject Alert.
4. Verify the rejected status.
5. Confirm that no Slack notification is delivered.

### Scenario 5: AI Assistant Prediction

Enter:

> Predict stockout risk for product reference ID 1.

Verify that the Prediction Tool is selected and a model result is returned.

### Scenario 6: RAG Knowledge Retrieval

Enter:

> What is the inventory replenishment policy?

Verify that the Knowledge Tool is selected and relevant document sources are displayed.

### Scenario 7: Combined Tool Execution

Enter:

> Predict stockout risk for product reference ID 1 and explain the replenishment policy.

Verify that the assistant returns both a machine learning prediction and inventory knowledge recommendations.

### Scenario 8: Invalid Product Handling

Enter:

> Predict stockout risk for product reference ID 999999.

Verify that the application reports an invalid product and does not generate a fabricated prediction.

### Scenario 9: Unrelated Question Handling

Enter:

> Who is the president of France?

Verify that the agent does not execute an inventory tool and provides appropriate domain guidance.

---

## 33. Automated Testing

Pytest is used to validate backend functionality.

### Run Backend Tests

From the project root:

```bash
python -m pytest -v
```

### Backend Test Coverage

| Test Scenario | Result |
|---|---|
| Health endpoint | Passed |
| Products endpoint | Passed |
| Product history endpoint | Passed |
| Valid prediction | Passed |
| Invalid prediction | Passed |
| Alert creation | Passed |
| Alert approval | Passed |
| Alert rejection | Passed |
| Prevent sending rejected alerts | Passed |
| Real Slack integration | Passed |

### Test Result

```text
10 passed
```

The automated tests use an isolated database setup to reduce interference with normal application records.

The Slack integration test sends a real notification and requires a valid webhook configuration.

---

## 34. Frontend Testing

### Production Build

```bash
cd frontend
npm run build
```

Result:

```text
Build successful
```

### ESLint Validation

```bash
npm run lint
```

Result:

```text
Completed without errors or warnings
```

### AI Assistant Functional Testing

| Scenario | Result |
|---|---|
| Prediction Tool | Passed |
| Knowledge Tool | Passed |
| Combined Tool Execution | Passed |
| Escalation Policy Retrieval | Passed |
| Unrelated Question Handling | Passed |
| Invalid Product Handling | Passed |

All six core functional scenarios passed during frontend integration testing.

Minor response-quality and UI messaging limitations remain documented.

---

## 35. Running Agent Evaluation

From the project root:

```bash
python evaluation/evaluate_agent.py
```

Ensure Ollama is running and the required model and vector store are available.

The evaluation generates structured results and performance metrics in the `evaluation/` directory.

The evaluation includes automated checks and manual answer assessment.

Manual assessment is required to verify response quality beyond basic tool routing and response availability.

---

## 36. Continuous Integration

GitHub Actions is used to automate backend validation.

Workflow file:

`.github/workflows/ci.yml`

### CI Workflow

```mermaid
flowchart TD

    A[Developer Commit]
    B[Push to GitHub]
    C[Pull Request]
    D[GitHub Actions Trigger]
    E[Checkout Repository]
    F[Configure Python Environment]
    G[Install Dependencies]
    H[Initialize and Seed Database]
    I[Run Pytest]
    J{Tests Passed}
    K[Successful CI Check]
    L[Failed CI Check]

    A --> B
    B --> D
    B --> C
    C --> D

    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J

    J -->|Yes| K
    J -->|No| L
```

### CI Responsibilities

- Check out repository code.
- Configure the Python environment.
- Install project dependencies.
- Initialize and seed the database.
- Load required GitHub Secrets.
- Execute automated backend tests.
- Report workflow success or failure.

### GitHub Secrets

The following repository secret is required for the real Slack integration test:

`SLACK_WEBHOOK_URL`

Configure it under:

Settings > Secrets and variables > Actions

### CI Results

At the final frontend integration checkpoint:

| Metric | Result |
|---|---:|
| Successful Workflow Runs | 8 |
| Failed Workflow Runs | 0 |
| Observed Workflow Success Rate | 100% |
| Latest Main Branch Workflow | Passed |
| Latest Workflow Duration | 2 minutes 58 seconds |

GitHub Actions dashboard:

https://github.com/karopkds/StockGuard-AI/actions

### CI Scope

The current workflow provides automated backend continuous integration.

Frontend production build and lint checks were performed locally.

Automated continuous deployment is not implemented in the current project.

---

## 37. Git and Collaboration Workflow

The project uses Git and GitHub for version control and team collaboration.

### Branching Strategy

- `main`: Integrated project branch.
- Individual contributor branches: Component development.
- `frontend-integration`: Frontend and backend integration.

### Development Workflow

```mermaid
flowchart LR

    A[Contributor Branch]
    B[Develop Component]
    C[Commit Changes]
    D[Push Branch]
    E[Create Pull Request]
    F[Review and CI Validation]
    G[Merge into Main]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

The diagram represents the intended collaborative development workflow.

### Collaboration Practices

- Component-based development.
- Separate contributor branches.
- Meaningful commit messages.
- Pull requests for integration.
- Automated CI validation.
- Preservation of contributor commit history.
- Exclusion of secrets and generated files.

Frontend integration was merged into the main branch through pull request #10.

Original frontend contributor commits were preserved through merge commits.

Formal review evidence should be verified separately in the GitHub pull request history.

---

## 38. Security and Responsible AI

StockGuard AI incorporates responsible AI and application security considerations.

### Environment Security

- Slack webhook URLs are stored in environment variables.
- Secret values are excluded from version control.
- GitHub Secrets are used for CI configuration.
- Environment example files contain configuration placeholders.

### Input Validation

- Product reference IDs are validated.
- Invalid product requests do not generate fabricated predictions.
- Alert state transitions are controlled.
- Unrelated questions do not execute inventory tools.

### Human Oversight

- High-risk alerts require human approval.
- Rejected alerts are not delivered.
- The system does not automatically place purchase orders.
- Replenishment decisions remain the responsibility of inventory managers.

### AI Transparency

- The model risk score is displayed.
- The decision threshold is displayed.
- The selected agent tool is displayed.
- Tool selection reasoning is displayed.
- Retrieved knowledge sources are displayed.
- Model performance limitations are documented.

### Data Privacy

The project uses anonymized retail data.

The dataset does not contain direct customer identity information used by the application.

### Deployment Security Limitations

The current application is designed for local academic demonstration.

Production deployment would require additional controls such as:

- User authentication.
- Role-based authorization.
- HTTPS.
- API rate limiting.
- Secure secret management.
- Centralized monitoring.
- Audit logging.
- Database access controls.

---

## 39. Troubleshooting

### FastAPI Does Not Start

Verify that the virtual environment is activated.

```bash
python -m pip install -r requirements.txt
```

Start the API from the project root:

```bash
python -m uvicorn backend.api.main:app --reload
```

### Frontend Cannot Connect to Backend

Verify the backend health endpoint:

http://127.0.0.1:8000/health

Verify frontend environment configuration:

```env
VITE_USE_MOCK=false
VITE_API_URL=http://127.0.0.1:8000
```

Restart Vite after changing environment variables.

### Frontend CORS Error

Verify that the backend CORS configuration allows the frontend origin.

Default frontend origin:

http://localhost:5173

If Vite starts on a different port, update the allowed origin accordingly.

### Ollama Connection Error

Verify Ollama is running:

```bash
ollama list
```

Windows PowerShell alternative:

```powershell
Invoke-RestMethod http://localhost:11434/api/tags
```

Verify the required model is installed:

```bash
ollama pull qwen2.5:3b
```

### Slack Notification Not Received

Verify:

- The Slack webhook URL is configured.
- The webhook is valid.
- The backend has loaded the environment variables.
- The alert is approved.
- The Send to Slack action was executed.
- Network connectivity is available.

### Database Records Missing

Initialize and seed the database if preparing a fresh environment:

```bash
python backend/init_db.py
python backend/seed_db.py
python backend/validate_db.py
```

Back up existing database records before reseeding.

### Pytest Module Not Found

Activate the virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python -m pytest -v
```

---

## 40. Project Limitations

The current implementation has the following limitations:

1. The model is trained using a subset of historical retail data.
2. The dataset does not contain real-time inventory quantities.
3. The dataset does not contain supplier lead times.
4. Exact replenishment quantities cannot be calculated.
5. The seven-day prediction target is highly imbalanced.
6. Negative-class recall requires improvement.
7. The model exhibits a training-to-testing generalization gap.
8. Model risk scores are not calibrated probabilities.
9. Forecast dates are based on the historical dataset.
10. RAG responses depend on retrieval quality and document coverage.
11. LLM responses may omit relevant policy details.
12. Agent evaluation uses a predefined regression question set.
13. Local LLM performance depends on available hardware.
14. The application does not implement production authentication or authorization.
15. Automated continuous deployment is not implemented.
16. The current system is an academic decision-support prototype rather than a production-ready inventory platform.

---

## 41. Future Enhancements

Potential future improvements include:

- Integration with real-time inventory systems.
- Supplier lead-time prediction.
- Demand forecasting.
- Automated safety stock calculations.
- Reorder point optimization.
- Cost-sensitive stockout prediction.
- Probability calibration.
- Improved negative-class prediction.
- Independent agent evaluation datasets.
- Improved document retrieval and reranking.
- Advanced model monitoring.
- Data drift and concept drift detection.
- Scheduled inventory risk predictions.
- Email notification integration.
- Role-based access control.
- Docker containerization.
- Kubernetes deployment.
- Cloud infrastructure deployment.
- MLflow experiment tracking.
- Automated model retraining.
- Automated frontend CI checks.
- Continuous deployment pipelines.
- Production observability using Prometheus and Grafana.

These enhancements are proposed future work and are not represented as implemented features.

---

## 42. Project Demonstration Video

Three-minute project demonstration:

**Video link:** TO BE ADDED BEFORE SUBMISSION

The demonstration covers:

- Inventory Dashboard.
- Machine learning prediction.
- Human approval workflow.
- Real Slack notification.
- AI Assistant tool selection.
- RAG document sources.
- GitHub Actions CI results.

---

## 43. Team

### MLOps Titans

Artificial Intelligence and Machine Learning

Lambton College, Ottawa

The project was developed collaboratively across the following workstreams:

- Data collection and preprocessing.
- Machine learning development.
- Database development.
- Backend API development.
- AI agent development.
- RAG implementation.
- Frontend development.
- Slack integration.
- Automated testing.
- GitHub Actions CI.
- Integration and documentation.

Individual contributions are recorded through the GitHub commit and pull request history.

Repository contributors:

https://github.com/karopkds/StockGuard-AI/graphs/contributors

---

## 44. AI Usage Disclosure

AI-assisted development tools were used during the project for activities including:

- Technical learning and research.
- Code development assistance.
- Debugging and troubleshooting.
- Architecture planning.
- Prompt engineering.
- Testing assistance.
- Documentation preparation.

The project team is responsible for reviewing, understanding, validating and testing the final implementation.

Detailed AI usage information should be maintained in `AI_USE.md` in accordance with academic requirements.

---

## 45. References

1. Dingdong-Inc. FreshRetailNet-50K Dataset.

   https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K

2. Scikit-learn Documentation.

   https://scikit-learn.org/stable/

3. FastAPI Documentation.

   https://fastapi.tiangolo.com/

4. React Documentation.

   https://react.dev/

5. Vite Documentation.

   https://vite.dev/

6. Ollama.

   https://ollama.com/

7. Qwen2.5 Model.

   https://ollama.com/library/qwen2.5

8. FAISS.

   https://github.com/facebookresearch/faiss

9. Sentence Transformers Documentation.

   https://www.sbert.net/

10. SQLite Documentation.

    https://www.sqlite.org/docs.html

11. Slack Incoming Webhooks Documentation.

    https://api.slack.com/messaging/webhooks

12. GitHub Actions Documentation.

    https://docs.github.com/en/actions

13. Pytest Documentation.

    https://docs.pytest.org/

14. Pandas Documentation.

    https://pandas.pydata.org/docs/

15. NumPy Documentation.

    https://numpy.org/doc/

---

## 46. Conclusion

StockGuard AI demonstrates the integration of machine learning, large language models, Retrieval-Augmented Generation, REST APIs, database management, frontend development, external notifications and continuous integration into a single inventory decision-support application.

The system identifies potential stockout risks using historical retail data and provides inventory management recommendations through an interactive interface.

The human-in-the-loop workflow ensures that escalation notifications require explicit approval.

The AI Assistant extends the application by allowing users to request predictions and retrieve inventory knowledge using natural language.

Automated backend testing and GitHub Actions support software reliability and reproducibility.

Although additional improvements are required before production deployment, StockGuard AI demonstrates a functional end-to-end AI application addressing supply chain resilience and inventory management challenges.

---

**StockGuard AI — MLOps Titans**

**Predict Risk. Support Decisions. Strengthen Supply Chain Resilience.**
