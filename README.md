# Jupyter + Spark 3.5.7 (Local Cluster)

This project spins up a local Apache Spark 3.5.7 cluster (1 master + 3 workers) and a JupyterLab container preloaded with `pyspark==3.5.7`. The Jupyter container connects to the Spark master so you can run Spark jobs from notebooks.

## What this project does
- Runs a Spark master and three Spark workers via Docker Compose.
- Builds a JupyterLab image on top of the Spark base image.
- Exposes JupyterLab and Spark UIs on localhost.
- Mounts `./notebooks` into the Jupyter container for persistent work.

## Services and ports
- Spark Master UI: http://localhost:8080
- Spark Worker 1 UI: http://localhost:8081
- Spark Worker 2 UI: http://localhost:8082
- Spark Worker 3 UI: http://localhost:8083
- JupyterLab: http://localhost:8888

## Quick start
```bash
docker compose up --build
```

Then open JupyterLab at http://localhost:8888.

## Notes on Jupyter auth
The Dockerfile intentionally disables the Jupyter token and password because a previous token-enabled version had a bug. Do not re-enable the token in this setup.

## GitHub CLI quick notes
```bash
# Login once
gh auth login

# Create a private repo and push current directory
gh repo create jupyter-spark-3.5.7-local --private --source . --remote origin --push
```

## Files
- `docker-compose.yaml` defines the Spark master, workers, and Jupyter service.
- `Dockerfile.jupyter` builds the Jupyter image with Spark + JupyterLab + PySpark.
- `notebooks/` is mounted into the Jupyter container.
