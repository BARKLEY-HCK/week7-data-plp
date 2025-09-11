import pandas as pd
import matplotlib.pyplot as plt

def create_visualizations(file_path: str):
    try:
        df = pd.read_csv(file_path)

        # 1. Line chart
        plt.plot(df.index, df[df.columns[0]], label=df.columns[0])
        plt.title("Line Chart Example")
        plt.xlabel("Index")
        plt.ylabel(df.columns[0])
        plt.legend()
        plt.savefig("line_chart.png")   # save as PNG
        plt.close()

         # 5. Heatmap (correlation matrix)
        corr = df.corr(numeric_only=True)
        plt.imshow(corr, cmap="coolwarm", interpolation="nearest")
        plt.colorbar()
        plt.xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
        plt.yticks(range(len(corr.columns)), corr.columns)
        plt.title("Heatmap of Correlations")
        plt.tight_layout()
        plt.savefig("heatmap.png")
        plt.close()

        # 2. Bar chart
        if "species" in df.columns:
            grouped = df.groupby("species").mean(numeric_only=True)
            grouped[df.columns[0]].plot(kind="bar", color="skyblue")
            plt.title(f"Average {df.columns[0]} per Species")
            plt.xlabel("Species")
            plt.ylabel(df.columns[0])
            plt.savefig("bar_chart.png")   # save as PNG
            plt.close()

        # 3. Histogram
        df[df.columns[0]].plot(kind="hist", bins=10, color="orange", edgecolor="black")
        plt.title(f"Histogram of {df.columns[0]}")
        plt.xlabel(df.columns[0])
        plt.savefig("histogram_chart.png")   # save as PNG
        plt.close()

        # 4. Scatter plot
        if len(df.columns) >= 2:
            plt.scatter(df[df.columns[0]], df[df.columns[1]], alpha=0.7)
            plt.title(f"Scatter Plot: {df.columns[0]} vs {df.columns[1]}")
            plt.xlabel(df.columns[0])
            plt.ylabel(df.columns[1])
            plt.savefig("scatter_chart.png")   # save as PNG

    except FileNotFoundError:
        print("Error 404: Dataset file not found.")

if __name__ == "__main__":
    dataset_path = "data.csv"
    create_visualizations(dataset_path)
