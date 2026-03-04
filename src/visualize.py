import matplotlib.pyplot as plt

def plot_model_comparison(results):
    names = list(results.keys())
    rmses = list(results.values())
    plt.bar(names, rmses)
    plt.ylabel("RMSE")
    plt.title("Comparaison des modèles")
    plt.show()