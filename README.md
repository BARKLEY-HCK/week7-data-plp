✅ README.md
# Week 7 Assignment – Data-PLP 🐉

## 📌 Overview
This project demonstrates **data analysis and visualization in Python** using multiple libraries, each separated into its own module for clarity and reusability.  
It covers:
- Numerical computing with **NumPy**
- Data loading, cleaning, and analysis with **Pandas**
- Visualization with **Matplotlib**
- Fetching live data using **Requests**

## 📂 Project Structure


assignment/
├── numpy_task.py # NumPy array operations
├── pandas_analysis.py # Load & analyze dataset with Pandas
├── matplotlib_visuals.py # Create visualizations
├── requests_task.py # Fetch data from an API
├── utils.py # Helper functions (optional)
├── main.py # Run all tasks together
└── data.csv # Dataset (auto-generated if missing)


---

## ⚙️ Setup & Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/BARKLEY-HCK/week7-data-plp.git
   cd week7-data-PLP/assignment


Install required dependencies:

pip install pandas matplotlib requests scikit-learn

▶️ Running the Project

Simply run the main.py script:

python3 main.py

What Happens:

NumPy Task: Creates and manipulates arrays.

Pandas Task: Loads and analyzes the dataset (data.csv).

If data.csv does not exist, the Iris dataset will be auto-generated and saved.

Matplotlib Task: Shows multiple plots (line, bar, histogram, scatter).

Requests Task: Fetches a random joke from a public API.

📊 Example Outputs

Line chart of dataset values

Bar chart comparing group means

Histogram of distributions

Scatter plot showing relationships

✨ Notes

Each library runs independently in its own file.

main.py ties everything together in beast mode ⚡.

Handles errors like missing dataset or API issues gracefully.

🏆 Author

Assignment project for Week 7 – Repo name: week7-data-beast
Built with 🐍 Python, 💪 beast mode activated.
