# Fixed time-series dimension vector
YEARS = [2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]

# Hardcoded local curriculum database mapping
STREAMS = {
    "Computer Science & Engineering": {
        "Data Scientist": {
            "Skills": ["Python", "SQL", "Pandas", "NumPy", "Machine Learning", "Matplotlib", "Seaborn", "Data Visualization"],
            "Resources": {
                "Python": "https://docs.python.org/3/tutorial/",
                "SQL": "https://www.w3schools.com/sql/",
                "Pandas": "https://pandas.pydata.org/docs/",
                "NumPy": "https://numpy.org/doc/",
                "Machine Learning": "https://scikit-learn.org/stable/",
                "Matplotlib": "https://matplotlib.org/",
                "Seaborn": "https://seaborn.pydata.org/",
                "Data Visualization": "https://plotly.com/python/"
            },
            "Historical_Demand": [25, 32, 40, 52, 65, 78, 84, 89, 93, 100],
            "Salary_Trend": [6.0, 7.2, 8.5, 10.2, 12.0, 14.5, 17.0, 19.5, 22.0, 25.0] # In Lakhs Per Annum (LPA)
        },
        "DevOps Engineer": {
            "Skills": ["Linux", "Git", "Docker", "Kubernetes", "AWS"],
            "Resources": {
                "Linux": "https://ubuntu.com/tutorials",
                "Git": "https://git-scm.com/doc",
                "Docker": "https://docs.docker.com/get-started/",
                "Kubernetes": "https://kubernetes.io/docs/home/",
                "AWS": "https://aws.amazon.com/getting-started/"
            },
            "Historical_Demand": [15, 22, 31, 44, 58, 72, 81, 88, 92, 99],
            "Salary_Trend": [5.0, 6.2, 7.5, 9.0, 10.8, 12.5, 14.2, 16.5, 18.8, 21.0] # In Lakhs Per Annum (LPA)
        }
    },
    
    "Management & Finance": {
        "Investment Banking Analyst": {
            "Skills": ["Financial Modeling", "Excel", "Corporate Finance", "Valuation", "Accounting"],
            "Resources": {
                "Financial Modeling": "https://www.investopedia.com/terms/f/financialmodeling.asp",
                "Excel": "https://support.microsoft.com/excel",
                "Corporate Finance": "https://corporatefinanceinstitute.com/resources/knowledge/finance/",
                "Valuation": "https://www.stern.nyu.edu/~adamodar/New_Home_Page/home.htm",
                "Accounting": "https://www.accountingcoach.com/"
            },
            "Historical_Demand": [65, 68, 70, 72, 76, 80, 83, 85, 89, 93],
            "Salary_Trend": [8.0, 9.5, 11.2, 13.0, 15.5, 18.2, 21.0, 24.0, 27.2, 30.0] # In Lakhs Per Annum (LPA)
        }
    }
}