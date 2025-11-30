import os
import matplotlib.pyplot as plt


def generate_price_chart(hist, ticker):
    # Create a stable output directory
    output_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "..",
        "generated_charts"
    )
    os.makedirs(output_dir, exist_ok=True)

    # File path
    file_name = f"{ticker}_chart.png"
    file_path = os.path.abspath(os.path.join(output_dir, file_name))

    try:
        plt.figure(figsize=(8, 4))
        plt.plot(hist["Close"], label=f"{ticker} Close Price")
        plt.title(f"{ticker} Price History")
        plt.xlabel("Time")
        plt.ylabel("Price")
        plt.legend()
        plt.tight_layout()
        plt.savefig(file_path)
        plt.close()
    except Exception as e:
        print("Chart generation error:", e)
        return None

    return file_path
