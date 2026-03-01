import pickle
import matplotlib.pyplot as plt
import csv
import os

datasets = ["facebook", "amazon"]
strategies = ["MCTS", "Greedy", "Beam"]

os.makedirs("results", exist_ok=True)
csv_file = "results/summary.csv"
print(f"CSV summary will be saved to: {os.path.abspath(csv_file)}\n")

with open(csv_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Dataset", "Strategy", "Runtime(s)", "Memory(MB)", "Quality", "Diversity"])  # header

    for dataset in datasets:
        runtimes, memories, qualities, diversities = [], [], [], []

        print(f"=== Dataset: {dataset} ===")
        print("Strategy | Runtime(s) | Memory(MB) | Quality | Diversity")

        for strategy in strategies:
            out_file = f"results/{dataset}_{strategy}.pkl"
            if not os.path.exists(out_file):
                print(f"{strategy:7} | {'0.0000':>10} | {'0.0000':>10} | {'0.00':>7} | {'0':>8} (missing file)")
                runtimes.append(0)
                memories.append(0)
                qualities.append(0)
                diversities.append(0)
                continue

            with open(out_file, "rb") as f_pickle:
                data = pickle.load(f_pickle)

            runtime = data.get("runtime", 0)
            memory = data.get("memory_mb", 0)
            quality = data.get("quality", 0)
            diversity = data.get("diversity", 0)

            runtimes.append(runtime)
            memories.append(memory)
            qualities.append(quality)
            diversities.append(diversity)

            # Write CSV row
            writer.writerow([dataset, strategy, runtime, memory, quality, diversity])

            # Print terminal summary
            print(f"{strategy:7} | {runtime:10.4f} | {memory:10.4f} | {quality:7.2f} | {diversity:8}")

        # Plot all 4 metrics
        plt.figure(figsize=(12,6))

        plt.subplot(2,2,1)
        plt.bar(strategies, runtimes, color='skyblue')
        plt.title(f"{dataset} Runtime (s)")
        plt.ylabel("Seconds")

        plt.subplot(2,2,2)
        plt.bar(strategies, memories, color='salmon')
        plt.title(f"{dataset} Peak Memory (MB)")
        plt.ylabel("MB")

        plt.subplot(2,2,3)
        plt.bar(strategies, qualities, color='green')
        plt.title(f"{dataset} Quality")
        plt.ylabel("Average Score")

        plt.subplot(2,2,4)
        plt.bar(strategies, diversities, color='orange')
        plt.title(f"{dataset} Diversity")
        plt.ylabel("Unique Patterns")

        plt.tight_layout()
        plt.show()

        # Recommendation matrix
        best_exploration = strategies[diversities.index(max(diversities))]
        best_speed = strategies[runtimes.index(min(runtimes))]
        best_quality = strategies[qualities.index(max(qualities))]

        print(f"\nRecommendations for {dataset}:")
        print(f"  Best Exploration: {best_exploration}")
        print(f"  Best Speed:       {best_speed}")
        print(f"  Best Quality:     {best_quality}\n")

print(f"CSV summary saved to {os.path.abspath(csv_file)}")