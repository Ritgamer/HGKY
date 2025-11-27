import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("tips")

sns.set(style="whitegrid")

sns.scatterplot(
    data=data,
    x="total_bill",
    y="tip",
    hue="sex",
    style="time",
    s=100
)

plt.title("Total Bill vs Tip (Tips Dataset)")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.show()
