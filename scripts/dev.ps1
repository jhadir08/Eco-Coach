param(
    [ValidateSet("api", "app", "test")]
    [string]$Task = "api"
)

$env:PYTHONPATH = "src"

switch ($Task) {
    "api" {
        uvicorn backend.app.main:app --reload
    }
    "app" {
        streamlit run frontend/streamlit_app.py
    }
    "test" {
        pytest
    }
}
