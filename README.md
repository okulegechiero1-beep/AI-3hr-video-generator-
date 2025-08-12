AI 3-Hour Video Generator Package
=================================

Files included:
- AI_3hr_Video_Generator.ipynb  : Colab notebook (runtime key widget, demo generator)
- app_streamlit.py              : Streamlit demo app (produces demo clip)
- requirements.txt              : Python dependencies
- README.md                     : This file

How to use (Colab):
1. Upload AI_3hr_Video_Generator.ipynb to Google Colab.
2. Run cells top to bottom. When prompted, paste your Stability API key into the secure widget.
3. Use Quick Test mode to run a short demo before doing full runs.

How to use (Streamlit local):
1. Create a Python virtualenv and install requirements: `pip install -r requirements.txt`
2. Run: `streamlit run app_streamlit.py`
3. Use the sidebar to configure settings and click Generate (demo).

Security note:
- The notebook uses a runtime widget to accept your Stability API key; it is NOT saved to disk.
- Do NOT embed private keys into the notebook files if you plan to share them publicly.

