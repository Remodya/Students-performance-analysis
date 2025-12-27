import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("StudentsPerformance.csv")


print("Dataset Shape:", df.shape)
print(df.head())

# Distribution of Scores

df[['math score', 'reading score', 'writing score']].hist(
    bins=20,
    figsize=(10, 6)
)
plt.suptitle("Distribution of Student Scores")
plt.show()

# Average Scores by Gender

df.groupby('gender')[['math score', 'reading score', 'writing score']] \
  .mean() \
  .plot(kind='bar', figsize=(8, 5))

plt.title("Average Scores by Gender")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.show()


# Effect of Test Preparation

df.groupby('test preparation course')[['math score', 'reading score', 'writing score']] \
  .mean() \
  .plot(kind='bar', figsize=(8, 5))

plt.title("Effect of Test Preparation on Scores")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.show()


#  Boxplot of Scores

df[['math score', 'reading score', 'writing score']] \
  .boxplot(figsize=(8, 5))

plt.title("Score Distribution Comparison")
plt.ylabel("Score")
plt.show()


# Scatter Plot (Sampling for Big Data)

sample_df = df.sample(n=200, random_state=42)

plt.scatter(sample_df['math score'], sample_df['reading score'], alpha=0.6)
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.title("Math vs Reading Scores")
plt.show()
