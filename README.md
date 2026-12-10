# Banking Data Analytics and Distributed Machine Learning

An end-to-end Apache Hadoop, Apache Hive, Apache Spark, and PySpark project for analyzing Portuguese bank marketing data and predicting whether a customer subscribes to a term deposit.

The project combines:

- Exploratory and statistical data analysis
- Spark SQL and Spark ML machine learning
- Spark Structured Streaming simulation
- Distributed MapReduce-style batch processing
- Hive-based distributed SQL analytics
- Docker-based Hadoop and Hive services

The dataset contains 4,521 customer records and 17 columns. It is stored at `data/raw/bank.csv`.

## Project Objective

Build and compare distributed data-processing workflows that answer banking and campaign questions, including:

- What customer characteristics are associated with term deposit subscriptions?
- Which demographics and campaign attributes influence subscription decisions?
- How can Hadoop MapReduce, Hive, and Spark process the same dataset at scale?
- Can a machine-learning model predict a customer's likely subscription outcome?

## Dataset

The input file is `data/raw/bank.csv`. The target variable is `y`:

- `yes`: the customer subscribed to a term deposit
- `no`: the customer did not subscribe

| Column | Description |
| --- | --- |
| `age` | Customer age |
| `job` | Job category |
| `marital` | Marital status |
| `education` | Education level |
| `default` | Whether the customer has credit in default |
| `balance` | Average yearly account balance |
| `housing` | Whether the customer has a housing loan |
| `loan` | Whether the customer has a personal loan |
| `contact` | Contact communication type |
| `day` | Last contact day |
| `month` | Last contact month |
| `duration` | Duration of the last contact in seconds |
| `campaign` | Number of contacts made during this campaign |
| `pdays` | Days since the customer was previously contacted; `-1` means never contacted |
| `previous` | Number of previous contacts |
| `poutcome` | Outcome of the previous marketing campaign |
| `y` | Subscription target variable |

## Repository Structure

```text
.
├── Financial_Forecasting_Frontier_Distributed_ML.ipynb
├── README.md
├── docker-compose.yml
├── data/
│   └── raw/
│       └── bank.csv
└── mapreduce/
    ├── mapper.py
    ├── mapper2.py
    ├── mapper3.py
    ├── mapper4.py
    ├── mapper5.py
    ├── reducer.py
    ├── reducer2.py
    ├── reducer3.py
    ├── reducer4.py
    └── reducer5.py
```

## Technologies

- **Python 3** for data-processing and MapReduce scripts
- **Apache Spark / PySpark** for distributed analysis and machine learning
- **Spark SQL** for tabular queries
- **Spark ML** for preprocessing and classification
- **Spark Structured Streaming** for file-based batch-stream simulation
- **Apache Hadoop HDFS and YARN** for distributed storage and resource management
- **Apache Hive** for SQL-style analytics
- **Docker Compose** for launching the Hadoop and Hive environment
- **Pandas and Matplotlib** for supporting analysis and visualizations

## Notebook Workflow

Open `Financial_Forecasting_Frontier_Distributed_ML.ipynb` in Jupyter or Google Colab.

The notebook contains the following main stages:

1. Spark and library setup
2. Dataset upload and schema inspection
3. Duplicate, null, and descriptive-statistics checks
4. Data cleaning and exploratory visualizations
5. Feature engineering and model training
6. Model evaluation and saved-pipeline demonstration
7. Structured Streaming simulation
8. Spark data partitioning and parallel processing
9. Hadoop MapReduce and Hive analytics overview

### Exploratory Analysis

The notebook explores customer subscription behavior and campaign patterns, including:

- Subscription counts
- Job distribution
- Subscription rates by education
- Housing-loan impact on subscription behavior
- Average account balance by outcome

The target is imbalanced because most records have `y = no`. For this reason, accuracy should not be the only measure of model quality.

### Machine-Learning Pipeline

The PySpark classification workflow uses:

| Stage | Purpose |
| --- | --- |
| `StringIndexer` | Converts categorical values to numeric category indexes |
| `OneHotEncoder` | Encodes categories as sparse vectors |
| `VectorAssembler` | Combines indexed, encoded, and numeric features |
| `LogisticRegression` | Trains a binary classification model |

The data is split into training and test sets, with the target column converted into a numeric `label`. The pipeline uses the training set to learn transformations and then applies the fitted pipeline to test data.

The project records the following notebook test results:

| Metric | Result |
| --- | ---: |
| Accuracy | 89.29% |
| ROC-AUC | 0.8632 |

These values can vary if the split seed or Spark environment changes.

> **Important:** `duration` is known only after a call has ended. It can improve predictive performance, but it should be excluded from a model intended to decide whom to contact before a call. Recommended future work is to retrain and evaluate the model without `duration`.

## Running the Notebook in Google Colab

1. Upload `Financial_Forecasting_Frontier_Distributed_ML.ipynb` to Google Colab.
2. Upload `data/raw/bank.csv` to the Colab runtime or place it at `/content/bank.csv`.
3. Run the notebook's setup cells before the analysis and model cells.
4. Select **Runtime > Run all**.

Colab files are temporary. Download generated models or processed datasets when the runtime is finished.

## Running with Docker

The Docker Compose configuration starts a Hadoop cluster and Hive services:

- HDFS NameNode
- HDFS DataNode
- YARN ResourceManager
- YARN NodeManager
- Job History Server
- Hive Metastore
- PostgreSQL metastore database
- HiveServer

Start the environment:

```bash
cd /path/to/banking-hadoop
docker compose up -d
```

Check service status:

```bash
docker compose ps
```

Useful web interfaces:

| Service | Address |
| --- | --- |
| NameNode | http://localhost:50070 |
| DataNode | http://localhost:50075 |
| YARN ResourceManager | http://localhost:8088 |
| Job History | http://localhost:8188 |
| HiveServer | `localhost:10000` |
| Hive Metastore | `localhost:9083` |

Stop the environment:

```bash
docker compose down
```

To remove persisted HDFS and metastore data, use:

```bash
docker compose down -v
```

## MapReduce Simulation

The `mapreduce/` directory contains Python mapper and reducer pairs that can be used with UNIX pipelines or Hadoop Streaming.

The available analyses are:

| Files | Analysis |
| --- | --- |
| `mapper.py` / `reducer.py` | Average balance by job category |
| `mapper2.py` / `reducer2.py` | Housing-loan counts by education level |
| `mapper3.py` / `reducer3.py` | Counts by month and subscription outcome |
| `mapper4.py` / `reducer4.py` | Average call duration by previous campaign outcome |
| `mapper5.py` / `reducer5.py` | Average balance and customer count by age group |

Run an example locally:

```bash
python3 mapreduce/mapper.py < data/raw/bank.csv | sort | python3 mapreduce/reducer.py
```

Run local housing-loan aggregation:

```bash
python3 mapreduce/mapper2.py < data/raw/bank.csv | sort | python3 mapreduce/reducer2.py
```

Run local previous-campaign duration aggregation:

```bash
python3 mapreduce/mapper4.py < data/raw/bank.csv | sort | python3 mapreduce/reducer4.py
```

Run the age-group analysis:

```bash
python3 mapreduce/mapper5.py < data/raw/bank.csv | sort | python3 mapreduce/reducer5.py
```

## Structured Streaming Simulation

The notebook demonstrates Spark Structured Streaming using batches of CSV files generated from the source dataset.

Examples include:

- Running average balance and call duration by job
- Processing-timestamp windows
- One-minute grouping windows
- Watermarks for late-data handling
- Streaming checkpoints for query recovery
- Applying the trained Spark ML pipeline to incoming records

The simulation replays existing records; it does not connect to an external live message broker.

## Spark Data Parallelism

The notebook demonstrates distributed processing by:

- Repartitioning the dataset into multiple partitions
- Aggregating average balances by job
- Filtering and counting customers with balances above 5,000
- Converting balances into thousands
- Exporting processed records as CSV

## Hive Analytics

The project concept uses Hive as a SQL-style distributed query layer over Hadoop-compatible storage. Typical analyses include:

- Customers grouped by education or job category
- Housing-loan status by education
- Subscription counts by month
- Average balance by customer group
- Previous campaign outcome comparisons

When Hive is running, it can also be accessed through `docker compose exec hive-server beeline -u jdbc:hive2://localhost:10000` if the Hive image provides Beeline in the container.

## Limitations

- The notebook is primarily designed for Google Colab and local Spark execution.
- The MapReduce scripts are local Python Stream implementations, not a full Hadoop cluster submission example.
- The streaming example is file-based and replayed rather than live.
- The Docker configuration does not add a Spark service.
- `duration` should be used carefully for pre-contact prediction.
- Class imbalance means AUC and minority-class precision/recall are more informative than accuracy alone.

## Future Improvements

- Add precision, recall, F1 score, a confusion matrix, and class-balanced evaluation
- Compare the model with a majority-class baseline
- Retrain without `duration` for pre-contact predictions
- Tune the logistic-regression threshold and regularization
- Compare additional classifiers such as random forest and gradient boosting
- Create reusable Hive table definitions and loading scripts
- Add Hadoop Streaming commands and MapReduce test cases
- Improve the streaming simulation by introducing live file arrivals
- Add Docker support for Spark and notebook execution
- Run the workflow on a real multi-node Spark cluster

## Author

**Shyam Sundar Paul**
