import matplotlib.pyplot as plt

def plot_model_comparison(results, reference_results=None):
    """
    Affiche une comparaison graphique des modèles avec un modèle de référence.
    
    results: dict
        Résultats des modèles {'RandomForest': {'rmse': ..., 'r2': ...}, ...}
    reference_results: dict, optionnel
        Résultats du modèle de référence {'rmse': ..., 'r2': ...}
    """
    names = list(results.keys())
    rmses = [results[name]['rmse'] for name in names]
    
    plt.figure(figsize=(8, 5))
    plt.bar(names, rmses, color='skyblue', label='Nos modèles')
    
    if reference_results:
        plt.axhline(y=reference_results['rmse'], color='red', linestyle='--', label='Référence RMSE')
    
    plt.ylabel("RMSE")
    plt.title("Comparaison des modèles avec modèle de référence")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    # Exemple de résultats
    results = {
        'RandomForest': {'rmse': 162.3, 'r2': 0.00006},
        'LinearRegression': {'rmse': 162.3, 'r2': 0.00007}
    }
    reference_results = {'rmse': 165.0, 'r2': 0.0}
    
    plot_model_comparison(results, reference_results)