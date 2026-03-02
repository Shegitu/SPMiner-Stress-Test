import pickle
import matplotlib.pyplot as plt
import csv
import os

datasets = ["facebook", "amazon"]
strategies = ["MCTS", "Greedy", "Beam"]

os.makedirs("results", exist_ok=True)
csv_path = "results/summary.csv"

print(f"CSV summary will be saved to: {os.path.abspath(csv_path)}\n")

all_results = []

with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Dataset", "Strategy", "Runtime(s)", "Memory(MB)", "Quality", "Diversity"])

    for dataset in datasets:

        print(f"\n==============================")
        print(f"Dataset: {dataset}")
        print(f"==============================")
        print("Strategy | Runtime(s) | Memory(MB) | Quality | Diversity")

        runtimes = []
        memories = []
        qualities = []
        diversities = []

        for strategy in strategies:
            file_path = f"results/{dataset}_{strategy}.pkl"

            if not os.path.exists(file_path):
                print(f"{strategy:7} | MISSING FILE")
                runtimes.append(None)
                memories.append(None)
                qualities.append(None)
                diversities.append(None)
                continue

            with open(file_path, "rb") as f_in:
                data = pickle.load(f_in)

            runtime = data["runtime"]
            memory = data["memory_mb"]
            quality = data["quality"]
            diversity = data["diversity"]

            runtimes.append(runtime)
            memories.append(memory)
            qualities.append(quality)
            diversities.append(diversity)

            writer.writerow([dataset, strategy, runtime, memory, quality, diversity])
            all_results.append((dataset, strategy, runtime, memory, quality, diversity))

            print(f"{strategy:7} | {runtime:10.4f} | {memory:10.4f} | {quality:7.4f} | {diversity:8}")

        plt.figure(figsize=(14,6))

        plt.subplot(2,2,1)
        plt.bar(strategies, runtimes)
        plt.title(f"{dataset} Runtime")
        plt.ylabel("Seconds")

        plt.subplot(2,2,2)
        plt.bar(strategies, memories)
        plt.title(f"{dataset} Memory")
        plt.ylabel("MB")

        plt.subplot(2,2,3)
        plt.bar(strategies, qualities)
        plt.title(f"{dataset} Quality")
        plt.ylabel("Avg Score")

        plt.subplot(2,2,4)
        plt.bar(strategies, diversities)
        plt.title(f"{dataset} Diversity")
        plt.ylabel("Unique Patterns")

        plt.tight_layout()
        plt.show()

        valid_indices = [i for i in range(len(strategies)) if runtimes[i] is not None]

        if valid_indices:
            best_speed = min(valid_indices, key=lambda i: runtimes[i])
            best_quality = max(valid_indices, key=lambda i: qualities[i])
            best_exploration = max(valid_indices, key=lambda i: diversities[i])
            best_memory = min(valid_indices, key=lambda i: memories[i])

            print("\nRecommended Strategy for this Dataset:")
            print(f"  ✔ Best for Speed:        {strategies[best_speed]}")
            print(f"  ✔ Best for Quality:      {strategies[best_quality]}")
            print(f"  ✔ Best for Exploration:  {strategies[best_exploration]}")
            print(f"  ✔ Best for Low Memory:   {strategies[best_memory]}")

print("\n========================================")
print("GLOBAL COMPARISON SUMMARY")
print("========================================")

for dataset in datasets:
    subset = [r for r in all_results if r[0] == dataset]

    if not subset:
        continue

    best_speed = min(subset, key=lambda x: x[2])
    best_quality = max(subset, key=lambda x: x[4])
    best_exploration = max(subset, key=lambda x: x[5])

    print(f"\nDataset: {dataset}")
    print(f"  Best Speed:       {best_speed[1]}")
    print(f"  Best Quality:     {best_quality[1]}")
    print(f"  Best Exploration: {best_exploration[1]}")

print(f"\nCSV summary saved successfully at:\n{os.path.abspath(csv_path)}")