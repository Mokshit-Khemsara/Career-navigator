# Career Navigator & Automated Resume Matcher Engine 🚀

A data-driven, multi-tab web application built with Python and Streamlit designed to bridge the gap between academic portfolios, student resumes, and real-world tech market dynamics in India.

---

## 🌟 Key Features
* **Tab 1: Market Dynamics Analyzer** – Visualizes a 10-year outlook of job market trends and salary tracking calibrated in Indian Rupees (**₹ LPA**) using Matplotlib and Seaborn.
* **Tab 2: Interactive Roadmap Grid** – Generates a vertical learning tree of domain competencies that dynamically transitions from pending (Blue) to mastered (Green ✓) upon resume verification.
* **Tab 3: Automated Resume Parser** – Extracts raw characters from binary PDF streams via `pypdf`, normalizes text strings, and runs an automated keyword-matching matrix.
* **Tab 4: Analytical Progress Scorecard** – Evaluates your profile to provide a holistic readiness ratio and visual progress milestone tracking bar.

---

## 🛠️ Tech Stack & Architecture
* **Frontend UI & State Control:** Python Streamlit, `st.session_state`
* **Document Processing & Parsing:** PyPDF (`PdfReader`), native text tokenization
* **Data Visualization Engines:** Matplotlib, Seaborn
* **Database Layer:** Self-contained nested dictionary registries (`data_source.py`)

---

## ⚙️ Local Installation & Execution

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/Mokshit-Khemsara/Career-navigator.git](https://github.com/Mokshit-Khemsara/Career-navigator.git)
   cd Career-navigator
