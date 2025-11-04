# 🐍 Use an official lightweight Python image
FROM python:3.10-slim

# 👷‍♀️ Set working directory inside the container
WORKDIR /app

# 🧾 Copy the requirements file first (for better caching)
COPY requirements.txt .

# 📦 Upgrade pip and install dependencies securely
RUN pip install --upgrade pip && \
    pip install --no-cache-dir --trusted-host pypi.org \
    --trusted-host pypi.python.org \
    --trusted-host files.pythonhosted.org \
    -r requirements.txt

# 📂 Copy all project files into the container
COPY . .

# ✅ Ensure the model file is copied correctly
COPY Employee_Attrition_Model.pkl ./Employee_Attrition_Model.pkl

# 🌐 Expose ports for FastAPI (8000) and Streamlit (8501)
EXPOSE 8000
EXPOSE 8501

# 🚀 Run both FastAPI and Streamlit apps together
CMD ["sh", "-c", "uvicorn mamfastapi:app --host 0.0.0.0 --port 8000 & streamlit run mamstreamlit.py --server.port 8501 --server.address 0.0.0.0"]
