# Customer Segmentation Explorer

## Overview

In this project k-means clustering and hierarchical clustering are used to uncover segments in the wholesale customer dataset. In the main page of the application you can either load an arbitrary CSV-file or use the wholesale customers data set from OpenML (in the data folder you can find the corresponding CSV-file). By uploading another CSV-file you can use other types of data too! In the OpenML data set there are 440 wholesale customers and in addition to the six features (which are related to spending in different categories) there are two more variables Channel and Region. By default Channel and Region are not included in the analysis. By changing the selected features and the component and cluster sliders you can do exploratory analyses on different subsets of the data.

The app has an interface to allow uploading of a CSV file. Alternatively, users can leave the upload box empty to use the bundled OpenML sample. Before running any of the clustering algorithms, the app shows the first five rows of the data uploaded so as to allow users to check if the correct file has been uploaded. I reused the upload code from my Bank Marketing project.

[Open the deployed app](https://yujun-customer-segmentation.streamlit.app/)

## Try the app

1. Leave the upload box empty to use the OpenML sample, just as in Bank ML. To use another dataset, upload a UTF-8, comma-separated CSV with a header.
2. Choose at least two varying numeric features. Avoid IDs and category codes.
3. The app standardizes the selected features automatically.
4. Choose **K-means**, **Hierarchical clustering**, or **PCA** in the sidebar.
5. Adjust the controls, then read the explanations below the plots. Streamlit reruns the script when a control changes.
6. In clustering pages, compare cluster sizes and original-unit averages before naming the groups.

## Data source

The bundled `data/wholesale_customers.csv` comes from [OpenML Wholesale Customers #1511, version 1](https://www.openml.org/search?type=data&id=1511), originally provided through the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/292/wholesale+customers). OpenML was also used in the earlier Bank Marketing project.

The sample contains 440 rows and eight columns. The six default model features are annual spending in monetary units, with no specific currency assumed:

| Column | Meaning |
| --- | --- |
| Fresh | Fresh products |
| Milk | Milk products |
| Grocery | Grocery products |
| Frozen | Frozen products |
| Detergents_Paper | Detergents and paper products |
| Delicassen | Delicatessen products; spelling retained from the original CSV |
| Channel | Category code: hotel/restaurant/cafe or retail; excluded by default |
| Region | Category code: Lisbon, Porto, or other; excluded by default |

The OpenML ARFF was converted to CSV locally. Its generic V2–V7 names were restored to the original spending column names, and its duplicate Region column was removed. All 440 rows and all eight retained column values were verified against the original UCI CSV. Details and download links are in `data/SOURCE.md`. Runtime uses the bundled file and does not require network access.

## Data preparation and evaluation

| Step | Behavior |
| --- | --- |
| Feature selection | User chooses numeric columns; text columns are previewed but not modeled |
| Missing or infinite values | Drop affected rows only in the selected features and report the count |
| Large files | More than 1,000 complete rows are reproducibly sampled to 1,000 using random_state=42 |
| Constant features | Stops with a message asking the user to remove constant columns |
| Minimum data | At least three usable, distinct rows |
| Scaling | Always uses StandardScaler before modeling |
| Outliers | Retained; can strongly influence distances and PCA |
| Shared input | Every method uses the same cleaned rows, selected features, sample, and standardization |
| Evaluation | Silhouette evaluates cluster geometry; there is no supervised accuracy or train/test split |

All clustering methods use the same data. Rows with missing (or infinite) selected values are removed before fitting. If there are more than 1,000 non-missing rows, a reproducible random sample of 1,000 rows is taken. Data is standardized before passing it through the clustering algorithm. I’d take a closer look at outliers.

## Models and controls

| Method | Widget / parameter | Default | Effect |
| --- | --- | --- | --- |
| All | StandardScaler | Always on | Center and scale before modeling |
| K-means | n_clusters | 3 | Number of learned clusters; range 2–10 where data permits |
| K-means | random_state | 42 (fixed) | Same reproducible initialization as the classroom example |
| Hierarchical | n_clusters | 3 | Number of groups in the final partition |
| Hierarchical | linkage | ward (fixed) | Same method as IDS Week 12_2 |
| PCA | n_components | 2 | Number retained, from 1 to min(rows, features) |

choose the number of clusters: when increasing the number of clusters, the inertia (sum of squared distances of data points to their centroid) generally decreases; however, having a small inertia does not necessarily mean that this is the best number of clusters (study behaviour of the inertia when increasing the number of clusters, as well as examine the silhouette coefficients, sizes of the clusters, means of features… having clusters with high silhouette does not mean that customers within that cluster will respond equally to certain marketing campaigns)

Hierarchical clustering uses the Ward’s linkage method and the number of clusters is determined by a slider. Although we are only showing the final 25 leaves in the dendrogram all observations are used. Again the colours on the branches do not correspond to k. For completeness I also show a PCA with 2 components, cluster sizes and means of original values for each cluster.

After deciding on the number of PCs I wanted to keep, I was shown a table with the coefficients of the individual features, and a cumulative explained variance plot, which I used to help decide on the number of PCs to keep. The coefficients (stored in pca.components_) give the contribution of each of the original features to the corresponding principal component (note: not a correlation matrix!).

## Run locally

Test environment: Python 3.11. Commands below start from the existing portfolio repository; no cloning or publishing is needed.

```bash
cd /Users/chenyujun/Documents/GitHub/CHEN-Data-Science-Portfolio
python3.11 -m venv MLUnsupervisedApp/.venv
source MLUnsupervisedApp/.venv/bin/activate
python -m pip install -r MLUnsupervisedApp/requirements.txt
python -m streamlit run MLUnsupervisedApp/app.py
```

Open the local URL printed in the terminal. To run from the project folder instead, use `python -m streamlit run app.py`. The CSV path is resolved relative to `app.py`, so both approaches work. Stop the server with Ctrl+C. On Windows, use your local repository path and activate with `MLUnsupervisedApp\.venv\Scripts\activate`.

## Libraries

| Library | Version | Purpose |
| --- | --- | --- |
| Streamlit | 1.52.2 | Upload, controls, navigation, results |
| pandas | 2.3.3 | CSV, cleaning, groupby, tables |
| NumPy | 2.3.5 | Arrays, cumulative sums, indexing |
| scikit-learn | 1.7.2 | Scaling, k-means, agglomerative clustering, PCA, silhouette |
| SciPy | 1.16.3 | Linkage and dendrogram |
| Matplotlib | 3.10.8 | Figures and axes |

## Course-code connections

Some good things to explore further after running the two clustering jobs: variability in the size of the resulting groups and possibly validation of how representative the discovered segments were by trying clustering on another dataset. Overall, fun project! Learned a lot about scikit-learn and Matplotlib… passing all 16 checks!

| Familiar material | Where it appears here |
| --- | --- |
| Earlier Bank Marketing app | Path-based CSV loading, uploader, feature selection, guards, widgets, st.pyplot |
| Video Game Sales Explorer | Sidebar navigation, data preview, groupby summaries |
| IDS Week 11_2 FINAL | StandardScaler, PCA.fit_transform, explained_variance_ratio_, np.cumsum, components_ |
| IDS Week 12_1 in-class and final-review templates | KMeans.fit_predict, inertia_, silhouette_score, for-loop over k, PCA display |
| IDS Week 12_2 in-class and final-review templates | scipy linkage/dendrogram and AgglomerativeClustering.fit_predict |

## Project status

The app is deployed on [Streamlit Community Cloud](https://yujun-customer-segmentation.streamlit.app/) from this repository's main branch, using `MLUnsupervisedApp/app.py` and Python 3.11. The sample loaded successfully, and the three methods and PCA component control were checked in the browser on December 16, 2026.

The wider portfolio and GitHub profile updates remain separate parts of the assignment. The optional extras require spoken videos.

## Local validation

The simplified app passed 16 Streamlit AppTest checks. These covered the sample data, both clustering methods, changes to the PCA component count, feature selection, and uploaded CSVs. The checks also included missing or infinite values, constant columns, too few rows, an empty file, and the 1,000-row sampling path. The tested library versions are listed above and pinned in requirements.txt.

Before using these groups for decisions, I would look more closely at variation within each group and whether the patterns hold on another sample. The plots are a starting point for questions about customer spending, rather than evidence that a particular marketing strategy will work.

## References

- [OpenML Wholesale Customers dataset #1511](https://www.openml.org/search?type=data&id=1511)
- [UCI Wholesale Customers and original data citation](https://archive.ics.uci.edu/dataset/292/wholesale+customers)
- [scikit-learn KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html)
- [scikit-learn PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
- [scikit-learn silhouette_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.silhouette_score.html)
- [SciPy linkage](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html)
- [Streamlit file uploader](https://docs.streamlit.io/develop/api-reference/widgets/st.file_uploader)
