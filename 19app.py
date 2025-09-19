# CORD-19 Streamlit App
# Creator: Kariuki Kimotho(Fanta Lite Brev)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Title + Description
# -----------------------------
st.title("CORD-19 Data Explorer (Kariuki Kimotho)")
st.write("Simple exploration of COVID-19 research papers dataset.")

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    df["year"] = pd.to_datetime(df["publish_time"], errors="coerce").dt.year
    return df.dropna(subset=["year", "journal"])

df = load_data()

# -----------------------------
# Sidebar
# -----------------------------
year_range = st.slider("Select Year Range", 2015, 2023, (2019, 2021))

# Filter data
df_filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# -----------------------------
# Plot 1: Publications by Year
# -----------------------------
st.subheader("Publications by Year")
year_counts = df_filtered["year"].value_counts().sort_index()

fig1, ax1 = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax1, color="skyblue")
ax1.set_title("Publications Over Time (Kariuki Kimotho,Fanta lite brev!)")
ax1.set_xlabel("Year")
ax1.set_ylabel("Count")
st.pyplot(fig1)

# -----------------------------
# Plot 2: Top Journals
# -----------------------------
st.subheader("Top Journals")
top_journals = df_filtered["journal"].value_counts().head(10)

fig2, ax2 = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax2, color="salmon")
ax2.set_title("Top Journals Publishing COVID-19 Research")
ax2.set_xlabel("Publications Count")
ax2.set_ylabel("Journal")
st.pyplot(fig2)

# Word Cloud of Titles
# --------------------------
st.subheader("Word Cloud of Frequent Words in Titles (Kariuki Kimotho,)")

from wordcloud import WordCloud, STOPWORDS

# Drop missing titles
titles = df_filtered['title'].dropna().astype(str)

# Join all titles into one string
text = " ".join(titles)

# Define stopwords to remove common words like 'the', 'and'
stopwords = set(STOPWORDS)
stopwords.update(["COVID-19", "SARS-CoV-2", "using", "study", "analysis"])

# Generate word cloud
wc = WordCloud(width=800, height=400, background_color="white",
               stopwords=stopwords, colormap="plasma").generate(text)

# Display in Streamlit
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# -----------------------------
# Data Preview
# -----------------------------
st.subheader("Sample Data Preview")
st.dataframe(df_filtered.head(20))
