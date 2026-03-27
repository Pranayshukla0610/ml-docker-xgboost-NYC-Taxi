import matplotlib.pyplot as plt

def plot_distribution(df):
    df.hist(figsize=(10,8))
    plt.savefig("outputs/distribution.png")