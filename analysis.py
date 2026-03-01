# analysis.py
import pickle
import matplotlib.pyplot as plt
import csv
import os

datasets = ["facebook", "amazon"]
strategies = ["MCTS", "Greedy", "Beam"]

# Create results folder if not exists
os.makedirs("results", exist_ok=True)

# Use relative paths in your current folder
csv_file = "results/summary.csv"
print(f"CSV summary will be saved to: {os.path.abspath(csv_file)}")

with open(csv_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Dataset", "Strategy", "Runtime(s)", "Memory(MB)"])  # header

    for dataset in datasets:
        runtimes = []
        memories = []

        for strategy in strategies:
            out_file = f"results/{dataset}_{strategy}.pkl"
            
            # Skip missing files
            if not os.path.exists(out_file):
                print(f"Warning: {out_file} not found, skipping...")
                runtimes.append(0)
                memories.append(0)
                continue

            with open(out_file, "rb") as f_pickle:
                data = pickle.load(f_pickle)
            
            runtime = data.get("runtime", 0)
            memory = data.get("memory_mb", 0)
            runtimes.append(runtime)
            memories.append(memory)

            # Write row to CSV
            writer.writerow([dataset, strategy, runtime, memory])

        # Plot bar charts
        plt.figure(figsize=(10,4))

        plt.subplot(1,2,1)
        plt.bar(strategies, runtimes, color='skyblue')
        plt.title(f"{dataset} Runtime (s)")
        plt.ylabel("Seconds")

        plt.subplot(1,2,2)
        plt.bar(strategies, memories, color='salmon')
        plt.title(f"{dataset} Peak Memory (MB)")
        plt.ylabel("MB")

        plt.tight_layout()
        plt.show()

print(f"CSV summary saved to {os.path.abspath(csv_file)}")