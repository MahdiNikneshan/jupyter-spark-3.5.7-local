# Local Spark 3.5.7 cluster with JupyterLab

A small Spark cluster on your own machine: one master, three workers and JupyterLab, started with Docker Compose.

## Why

Spark in local mode runs everything in one process, so it hides problems you meet on a real cluster, such as shuffles between workers or files that executors cannot see. This setup runs a real standalone cluster, with the same Spark version in the notebook and on the workers.

## Run it

You need Docker with Compose, and about 5 GB of memory for Docker.

```bash
cp .env.example .env    # then set JUPYTER_TOKEN
make up
make check              # runs a test job on the cluster
```

Open http://localhost:8888 and log in with your token. Stop everything with `make down`.

| Service | Address |
|---|---|
| JupyterLab | http://localhost:8888 |
| Spark master UI | http://localhost:8080 |
| Worker UIs | http://localhost:8081, 8082, 8083 |

## Use it in a notebook

```python
import os
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("my-notebook")
    .master(os.environ["SPARK_MASTER"])
    .getOrCreate()
)
spark.range(10).show()
```

The `notebooks/` folder is mounted at `/work` in Jupyter and in every worker, so files you put there can be read by the executors.

One open notebook takes all worker cores by default. Call `spark.stop()` before you start another one, or set `spark.cores.max`.

## Settings

Set the cores and memory per worker in `.env`. To change the number of workers, add or remove a `spark-worker-N` block in `docker-compose.yaml` and give it a free port.

## Limitations

- For local development only. Spark has no authentication here and Jupyter runs as root in its container.
- Ports are open on localhost only. Do not expose them to a network.
- All workers share one machine, so it is not useful for performance tests.

## Stack

Apache Spark 3.5.7 (Scala 2.12, Java 17), PySpark, JupyterLab 4, Docker Compose
