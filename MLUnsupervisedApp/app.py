from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

st.title("Customer Segmentation Explorer")

# Step 1: Load and inspect the data, using the same structure as Bank ML.
st.subheader("1. Load and inspect the data")
uploaded_file = st.file_uploader("Upload a CSV ", type="csv")

if not uploaded_file:
    csv_path = Path(__file__).parent / "data" / "wholesale_customers.csv"
    data = pd.read_csv(csv_path)
    st.markdown("[OpenML Wholesale Customers sample](https://www.openml.org/search?type=data&id=1511)")
else:
    try:
        data = pd.read_csv(uploaded_file)
    except (ValueError, UnicodeError):
        st.error("Could not read the file.")
        st.stop()

st.write(f"The dataset contains {len(data):,} rows.")
st.dataframe(data.head())

# Step 2: Choose numeric features. Unsupervised learning does not need a target y.
st.subheader("2. Choose features")
numeric_columns = data.select_dtypes(include="number").columns.tolist()
if not uploaded_file:
    default_features = ["Fresh", "Milk", "Grocery", "Frozen", "Detergents_Paper", "Delicassen"]
else:
    default_features = numeric_columns
features = st.multiselect("Feature columns", numeric_columns, default=default_features)
st.caption("Choose numeric measurements, not IDs or category codes. Channel and Region are excluded by default.")
if len(features) < 2:
    st.warning("Choose at least two numeric features.")
    st.stop()

X = data[features].replace([np.inf, -np.inf], np.nan).dropna()
st.caption(f"Skipped {len(data) - len(X):,} rows with missing or infinite selected values.")
# Keep distance calculations practical for uploaded files.
if len(X) > 1000:
    X = X.sample(n=1000, random_state=42)
    st.info("Using a reproducible sample of 1,000 rows for all methods.")
if len(X.drop_duplicates()) < 3 or X.nunique().min() < 2:
    st.warning("Use at least three distinct rows and features that vary. Remove constant columns.")
    st.stop()
st.write(f"Rows used: {len(X):,}")

# Step 3: Standardize, as in IDS Weeks 11 and 12.
scaler = StandardScaler()
X_std = scaler.fit_transform(X)
st.caption("Features are standardized: subtract the mean and divide by the standard deviation. "
           "This prevents large-unit features from dominating. Outliers are retained.")

method = st.sidebar.radio("Choose a method", ["K-means", "Hierarchical clustering", "PCA"])
max_k = min(10, len(X) - 1, len(X.drop_duplicates()))

# Step 4A: K-means — IDS Week 12_1.
if method == "K-means":
    st.subheader("3. K-means clustering")
    k = st.slider("Number of clusters", 2, max_k, min(3, max_k))
    kmeans = KMeans(n_clusters=k, random_state=42)
    clusters = kmeans.fit_predict(X_std)
    st.metric("Silhouette score", f"{silhouette_score(X_std, clusters):.3f}")
    st.caption("Silhouette ranges from -1 to 1. Higher scores suggest more separated groups; this is not accuracy.")

    # Try different k values, using the same loop as the course example.
    ks = list(range(2, max_k + 1))
    wcss = []
    silhouette_scores = []
    for candidate_k in ks:
        km = KMeans(n_clusters=candidate_k, random_state=42)
        labels = km.fit_predict(X_std)
        wcss.append(km.inertia_)
        silhouette_scores.append(silhouette_score(X_std, labels))

    plt.figure(figsize=(8, 4))
    plt.plot(ks, wcss, marker="o")
    plt.xlabel("Number of clusters")
    plt.ylabel("Within-cluster sum of squares")
    plt.title("Elbow plot")
    st.pyplot(plt.gcf())
    plt.close()
    st.caption("Look for a bend where adding clusters gives less improvement. Inertia normally decreases as k increases.")

    plt.figure(figsize=(8, 4))
    plt.plot(ks, silhouette_scores, marker="o")
    plt.xlabel("Number of clusters")
    plt.ylabel("Silhouette score")
    st.pyplot(plt.gcf())
    plt.close()
    best_k = ks[np.argmax(silhouette_scores)]
    st.write(f"Highest silhouette among the tested values: k = {best_k}.")
    st.caption("Compare this score with the elbow plot, cluster sizes, and feature averages before choosing k.")

# Step 4B: Hierarchical clustering — IDS Week 12_2.
elif method == "Hierarchical clustering":
    st.subheader("3. Hierarchical clustering")
    k = st.slider("Number of clusters", 2, max_k, min(3, max_k))
    agg = AgglomerativeClustering(n_clusters=k, linkage="ward")
    clusters = agg.fit_predict(X_std)
    st.metric("Silhouette score", f"{silhouette_score(X_std, clusters):.3f}")
    st.caption("Higher silhouette suggests better separation in the standardized features.")

    Z = linkage(X_std, method="ward")
    plt.figure(figsize=(10, 5))
    dendrogram(Z, truncate_mode="lastp", p=min(25, len(X)))
    plt.xlabel("Rows or merged groups (counts in parentheses)")
    plt.ylabel("Ward linkage distance")
    plt.title("Hierarchical clustering dendrogram")
    st.pyplot(plt.gcf())
    plt.close()
    st.caption("Branches show groups merging. Higher merges indicate greater distance. "
               "Ward merges groups to minimize the increase in within-group variation. "
               "Only the final 25 leaves are displayed; the tree uses all analyzed rows. "
               "Branch colors do not represent your selected k.")

# Step 4C: PCA — IDS Week 11_2.
else:
    st.subheader("3. Principal component analysis")
    n_components = st.slider("Number of components", 1, min(X_std.shape), 2)
    pca = PCA(n_components=n_components)
    X_pca = pca.fit_transform(X_std)
    explained_variance = pca.explained_variance_ratio_
    cumulative_variance = np.cumsum(explained_variance)
    st.metric("Variance retained", f"{cumulative_variance[-1]:.1%}")

    plt.figure(figsize=(8, 4))
    plt.plot(range(1, n_components + 1), cumulative_variance, marker="o")
    plt.xlabel("Number of components")
    plt.ylabel("Cumulative explained variance")
    plt.ylim(0, 1.05)
    st.pyplot(plt.gcf())
    plt.close()
    st.caption("This line shows the share of input variance retained by the selected components. "
               "PCA reduces dimensions; it does not assign clusters or measure prediction accuracy.")

    loadings_df = pd.DataFrame(pca.components_, columns=X.columns,
                              index=[f"PC{i + 1}" for i in range(n_components)])
    st.write("Component weights")
    st.dataframe(loadings_df)
    st.caption("Larger absolute weights contribute more to that direction. Opposite signs indicate a contrast. "
               "These are component coefficients, not correlations. A whole component's sign can flip without changing its meaning.")

# Step 5: Both clustering methods use the same PCA display and group summaries.
if method != "PCA":
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_std)
    st.subheader("4. View and interpret the groups")
    plt.figure(figsize=(8, 5))
    for cluster in np.unique(clusters):
        mask = clusters == cluster
        plt.scatter(X_pca[mask, 0], X_pca[mask, 1], alpha=0.7, label=f"Cluster {cluster}")
    plt.xlabel("Principal component 1")
    plt.ylabel("Principal component 2")
    plt.legend()
    st.pyplot(plt.gcf())
    plt.close()
    st.caption(f"The 2D view retains {pca.explained_variance_ratio_.sum():.1%} of input variance. "
               "Colors show clusters fitted using all selected standardized features. The projection may hide differences.")

    st.write("Cluster sizes")
    st.dataframe(pd.Series(clusters, name="Cluster").value_counts().sort_index())
    st.write("Feature averages in the original units")
    st.dataframe(X.groupby(clusters).mean())
    st.caption("Cluster numbers are arbitrary labels. Compare averages and sizes before naming the groups; "
               "a very small group may reflect extreme observations.")
