import matplotlib.pyplot as plt

def plot_score_history(data):
    ids = [row[0] for row in data]
    scores = [row[5] for row in data]

    plt.figure()
    plt.plot(ids, scores)
    plt.xlabel("Record ID")
    plt.ylabel("Score")
    plt.title("Score History")

    return plt