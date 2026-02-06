import matplotlib.pyplot as plt

def plot_similarity(i, j, similarity):
    plt.figure(figsize=(4, 3))
    plt.bar(["Similarity"], [similarity * 100])
    plt.ylim(0, 100)
    plt.title(f"Program {i} vs {j}")
    plt.ylabel("Similarity %")
    plt.show()
