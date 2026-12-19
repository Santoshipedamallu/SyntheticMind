# 🧠 SyntheticMind
### Intelligent Synthetic Data Generator

SyntheticMind is an AI-powered synthetic data generation and analysis platform built using Python, Streamlit, and Google Gemini AI.

It helps users generate artificial datasets, visualize data, evaluate data quality, generate AI-based insights, and clean datasets through a simple and interactive web application.

## 🚀 Key Features

- **Normal Dataset Generation:** Generate Student, Customer, Hospital, and Banking datasets.
- **AI Dataset Generation:** Use Google Gemini AI to understand natural-language prompts and generate dataset schemas.
- **Custom CSV Upload:** Upload your own CSV files for analysis.
- **Data Visualization:** Visualize numerical and categorical data using charts.
- **Data Quality Evaluation:** Calculate completeness, uniqueness, missing values, duplicates, and quality score.
- **Column-wise Validation:** Perform basic rule-based data validation.
- **AI Dataset Insights:** Generate AI-based observations using dataset summary statistics.
- **Automatic Data Cleaning:** Remove duplicate records and handle missing or recognized invalid values.
- **Download Reports:** Export datasets, cleaned datasets, and quality reports as CSV files. Download AI insights as a TXT report.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv
- Matplotlib
- Scikit-learn

## 📁 Project Structure

```text
SyntheticMind/
│
├── app.py
├── generator.py
├── evaluator.py
├── cleaner.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd SyntheticMind
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own API key.

**Security:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## 🔄 How It Works

1. Select Normal Generation or AI Generation.
2. Choose a dataset type or enter a natural-language prompt.
3. Generate synthetic records.
4. Explore the dataset using visualization charts.
5. Evaluate dataset quality.
6. Generate AI-based dataset insights.
7. Clean the dataset if required.
8. Download datasets and reports.

## 🔐 Privacy and Security

- API keys are stored using environment variables.
- `.env` is excluded from Git using `.gitignore`.
- AI insights use aggregate dataset statistics instead of sending complete dataset records.

## ⚠️ Current Limitations

- Gemini AI interprets the requested dataset structure and generates a schema.
- Python-based logic generates the synthetic records.
- Data quality checks use basic rule-based validation.
- Quality Score is calculated using completeness and uniqueness.

## 🔮 Future Enhancements

- Advanced statistical data validation.
- More synthetic dataset categories.
- Improved synthetic data generation techniques.
- Interactive dashboards and advanced visualizations.
- Additional export formats.
- Enhanced AI-powered analytics.

## 👩‍💻 Project Information

**Project Name:** SyntheticMind  
**Domain:** Artificial Intelligence & Generative AI  
**Project Type:** Web-based Application  
**Framework:** Streamlit

---

### SyntheticMind
*Making synthetic data generation and analysis easier.*
