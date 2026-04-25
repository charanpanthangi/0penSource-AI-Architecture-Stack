# HuggingFace Spaces Deployment

1. Create a new **Docker Space**.
2. Push this repository.
3. Set startup command to run API or Streamlit depending on use-case:
   - API: `uvicorn api.main:app --host 0.0.0.0 --port 7860`
   - UI: `streamlit run frontend/streamlit_app/app.py --server.port=7860 --server.address=0.0.0.0`
4. Add environment variables from `.env.example`.
