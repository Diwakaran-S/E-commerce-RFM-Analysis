import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from utils.rfm import load_and_clean_data, calculate_rfm, assign_rfm_scores, segment_customers

print("\nStarting Superstore RFM Analysis...\n")


df = load_and_clean_data("data/Superstore.csv")


rfm = calculate_rfm(df)
rfm = assign_rfm_scores(rfm)
rfm = segment_customers(rfm)

os.makedirs("outputs", exist_ok=True)
rfm.to_csv("outputs/rfm_segments.csv")

print("RFM Segmentation Completed!")
print("\nSegment Distribution:\n")
print(rfm['Segment'].value_counts())


fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("Superstore RFM Customer Analysis Dashboard", fontsize=18, fontweight="bold")


axes[0, 0].hist(rfm['Recency'], bins=30)
axes[0, 0].set_title("Recency Distribution")
axes[0, 0].set_xlabel("Days Since Last Purchase")
axes[0, 0].set_ylabel("Number of Customers")


axes[0, 1].hist(rfm['Frequency'], bins=30)
axes[0, 1].set_title("Frequency Distribution")
axes[0, 1].set_xlabel("Number of Orders")
axes[0, 1].set_ylabel("Number of Customers")


axes[0, 2].hist(rfm['Monetary'], bins=30)
axes[0, 2].set_title("Monetary Distribution")
axes[0, 2].set_xlabel("Total Sales")
axes[0, 2].set_ylabel("Number of Customers")


rfm['Segment'].value_counts().plot(kind='bar', ax=axes[1, 0])
axes[1, 0].set_title("Customer Segment Distribution")
axes[1, 0].set_xlabel("Segment")
axes[1, 0].set_ylabel("Number of Customers")
axes[1, 0].tick_params(axis='x', rotation=30)


sns.heatmap(
    rfm[['Recency', 'Frequency', 'Monetary']].corr(),
    annot=True,
    ax=axes[1, 1]
)
axes[1, 1].set_title("RFM Correlation Heatmap")


axes[1, 2].scatter(rfm['Frequency'], rfm['Monetary'])
axes[1, 2].set_title("Frequency vs Monetary")
axes[1, 2].set_xlabel("Frequency")
axes[1, 2].set_ylabel("Monetary")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()