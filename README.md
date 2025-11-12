# HIDFM: Hierarchical Interactive Data and Geospatial Framework for Modeling

HIDFM is a Python-based framework designed for data analytics, geospatial processing, and visualization. It integrates modern libraries like Polars, Pandas, DuckDB, Plotly, and FastAPI to provide a comprehensive toolkit for data-driven applications.

## Project Structure

```
├── data/                # Directory for raw and processed data
├── notebooks/           # Jupyter notebooks for exploration and prototyping
├── src/                 # Source code for the HIDFM package
│   ├── hidfm/           # Main package directory
│   │   ├── api/         # FastAPI application and routes
│   │   ├── data/        # Data loaders and validators
│   │   ├── processing/  # Data processing and transformation
│   │   ├── utils/       # Utility functions and configuration
│   │   ├── visualization/ # Visualization utilities
├── pyproject.toml       # Project configuration
├── uv.lock              # Dependency lock file
└── README.md            # Project documentation
```

## Prerequisites

- Python 3.11+
- `uv` package manager

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/aladinoster/hidfm.git
   cd hidfm
   ```

2. Sync dependencies using `uv`:
   ```bash
   uv sync
   ```

## Launching the Project

### Running the FastAPI Application

1. Start the FastAPI server:
   ```bash
   uvicorn src.hidfm.api.app:create_app --reload
   ```

2. Open your browser and navigate to:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to view the interactive API documentation.

### Using Jupyter Notebooks

1. Launch Jupyter Lab:
   ```bash
   jupyter lab
   ```

2. Open and explore the notebooks in the `notebooks/` directory.

## Contributing

Feel free to submit issues or pull requests to improve the project. Contributions are welcome!