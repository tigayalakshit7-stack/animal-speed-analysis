import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# 1. Load the data
# ----------------------------
df = pd.read_csv("data/animals.csv")

print("Dataset loaded successfully\n")
print(df)

# ----------------------------
# 2. Basic inspection
# ----------------------------
print("\nData Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# ----------------------------
# 3. Simple analysis
# ----------------------------
fastest_animal = df.loc[df["speed_kmph"].idxmax()]
print("\nFastest animal:")
print(fastest_animal)

# ----------------------------
# 4. Visualization
# ----------------------------
plt.figure()
sns.barplot(x="animal", y="speed_kmph", data=df)
plt.title("Speed of Animals (km/h)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
