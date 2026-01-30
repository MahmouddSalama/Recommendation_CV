# Recommendation_CV

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)
![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)

**Empowering recruiters and candidates with AI-driven CV analysis and recommendations.**

---

## 🌟 Visual Appeal

![Recommendation_CV Banner](https://raw.githubusercontent.com/MahmouddSalama/Recommendation_CV/main/docs/assets/banner.png)

> [!NOTE]
> *Screenshots and demo GIFs will be added once available in the repository.*

---

## 📖 Table of Contents

- [About the Project](#-about-the-project)
- [✨ Key Features](#-key-features)
- [🚀 Tech Stack](#-tech-stack)
- [📂 Project Structure](#-project-structure)
- [🛠 Prerequisites](#-prerequisites)
- [⚙️ Installation](#-installation)
- [🖥 Usage](#-usage)
- [📈 Roadmap](#-roadmap)
- [🤝 Contributing](#-contributing)
- [⚖️ License](#-license)
- [📧 Contact & Support](#-contact--support)
- [🙏 Acknowledgments](#-acknowledgments)

---

## 🧐 About the Project

**Recommendation_CV** is an intelligent CV recommendation system designed to bridge the gap between job seekers and recruitment needs. Using advanced Natural Language Processing (NLP) and Machine Learning (ML) techniques, it analyzes resume content to categorize candidates and recommend the most suitable roles.

Whether you're an HR professional looking to automate initial screening or a developer interested in NLP applications, this project provides a robust foundation for automated CV processing.

---

## ✨ Key Features

- **Automated CV Categorization**: Classifies resumes into predefined job categories using Machine Learning.
- **NLP Powered Insights**: Utilizes NLTK, WordNet, and stopword removal for precise text preprocessing.
- **Flask API Deployment**: A ready-to-use API for making predictions and recommendations in real-time.
- **Recommendation Engine**: Suggests top candidate profiles based on specific search criteria.
- **Data Persistence**: Ability to save and manage registered candidate data via a simple CSV interface.
- **Scalable Architecture**: Modular design separating training, deployment, and data management.

---

## 🚀 Tech Stack

### Backend & ML
- **Python**: The core language for development and analysis.
- **Flask**: Lightweight web framework for API deployment.
- **Scikit-learn**: For building and training classification models (Logistic Regression, KNN, etc.).
- **NLTK**: For Natural Language Processing tasks like lemmatization and tokenization.
- **Pandas & NumPy**: For efficient data manipulation and numerical computations.

### Visualization & Utilities
- **Matplotlib & Seaborn**: For data visualization and analytics.
- **WordCloud**: To generate visual representations of resume content.
- **Joblib**: For efficient model serialization and loading.

---

## 📂 Project Structure

```text
Recommendation_CV/
├── data/
│   ├── UpdatedResumeDataSet.csv  # Original training dataset
│   ├── archive.zip             # Compressed data archives
│   └── registerdData.csv       # Candidate data for recommendations
├── deploy/
│   ├── api.py                  # Flask API main entry point
│   ├── load_model.py           # Model loading and pipeline logic
│   └── __pycache__/            # Python bytecode cache
├── weights/
│   ├── cv                      # Saved CountVectorizer instance
│   ├── le                      # Saved LabelEncoder instance
│   └── pip2                    # Saved ML pipeline (model + vectorizer)
├── code.ipynb                  # Main Jupyter Notebook for training/analysis
├── requirements.txt            # Project dependencies
├── CONTRIBUTING.md             # Guidelines for contributors
├── LICENSE                     # MIT License file
└── README.md                   # Project documentation
```

---

## 🛠 Prerequisites

- **Python 3.9+**
- **pip** (Python package manager)
- **Virtual Environment** (Recommended)

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/MahmouddSalama/Recommendation_CV.git
   cd Recommendation_CV
   ```

2. **Set up a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare NLTK data**
   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('wordnet'); nltk.download('stopwords')"
   ```

---

## 🖥 Usage

### Running the API
To start the Flask server for real-time predictions:
```bash
python deploy/api.py
```
The server will start on `http://127.0.0.1:5000`.

### API Endpoints

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/predict` | `POST` | Predicts the category of a given resume text. |
| `/recommend` | `POST` | Recommends candidates based on a search term. |
| `/save_data` | `POST` | Saves new candidate data to `registerdData.csv`. |

### Example Prediction (Python)
```python
import requests

url = "http://127.0.0.1:5000/predict"
data = {"txt": "Experienced Data Scientist with expertise in Python and NLP."}
response = requests.post(url, data=data)
print(response.json())
```

---

## 📈 Roadmap

- [ ] Add support for PDF/DOCX resume parsing.
- [ ] Implement a Frontend interface for easier interaction.
- [ ] Integrate advanced Deep Learning models (BERT/Transformers).
- [ ] Enhance recommendation logic with similarity scoring.
- [ ] Add Docker configuration for easier deployment.

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

---

## ⚖️ License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact & Support

- **Author**: Mahmoud Salama
- **Issues**: [GitHub Issues](https://github.com/MahmouddSalama/Recommendation_CV/issues)
- **Discussions**: [GitHub Discussions](https://github.com/MahmouddSalama/Recommendation_CV/discussions)

---

## 🙏 Acknowledgments

- [Kaggle](https://www.kaggle.com/) for the Resume Dataset.
- [Scikit-learn Contributors](https://scikit-learn.org/) for the ML libraries.
- All the contributors who have helped improve this project!
