# -------------------------------
# 1️⃣ Clone the repository
# -------------------------------
git clone https://github.com/kiki-oreo/resume-aligner.git
cd resume-aligner

# -------------------------------
# 2️⃣ Initialize Git (if not already done)
# -------------------------------
git init

# -------------------------------
# 3️⃣ Stage files and commit
# -------------------------------
git add app.py requirements.txt .gitignore README.md
git commit -m "Initial commit: ready for Streamlit deployment"

# -------------------------------
# 4️⃣ Add GitHub remote and push
# -------------------------------
git remote add origin https://github.com/kiki-oreo/resume-aligner.git
git branch -M main
git push -u origin main

# -------------------------------
# 5️⃣ Create and activate virtual environment
# -------------------------------
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS/Linux (uncomment if using macOS/Linux)
# python3 -m venv venv
# source venv/bin/activate

# -------------------------------
# 6️⃣ Install dependencies
# -------------------------------
pip install -r requirements.txt

# -------------------------------
# 7️⃣ Run the Streamlit app
# -------------------------------
streamlit run app.py

# -------------------------------
# 8️⃣ Open your browser at:
# http://localhost:8501
# -------------------------------
