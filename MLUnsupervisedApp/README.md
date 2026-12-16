# Customer Segmentation Explorer

## Overview

I built Customer Segmentation Explorer to compare how wholesale customers spend across product categories. The app uses k-means, hierarchical clustering, and PCA. I can use the sample CSV or upload a different file, select numeric features, and change the number of clusters or components.

In my Bank Marketing project, I chose a target and trained a decision tree to predict it. Here, I am looking at differences in the inputs themselves. There is no target column. A cluster is a group of similar observations, not a prediction of a known customer type.

This version runs locally. I have not deployed it, so there is no public app link yet.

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

For an uploaded file, the row limit keeps distance calculations manageable. All the methods use the same prepared rows. Standardization makes the feature scales comparable, but it does not remove outliers. I would inspect unusual observations before deciding that a small group represents a useful customer segment.

## Models and controls

| Method | Widget / parameter | Default | Effect |
| --- | --- | --- | --- |
| All | StandardScaler | Always on | Center and scale before modeling |
| K-means | n_clusters | 3 | Number of learned clusters; range 2–10 where data permits |
| K-means | random_state | 42 (fixed) | Same reproducible initialization as the classroom example |
| Hierarchical | n_clusters | 3 | Number of groups in the final partition |
| Hierarchical | linkage | ward (fixed) | Same method as IDS Week 12_2 |
| PCA | n_components | 2 | Number retained, from 1 to min(rows, features) |

I adjust k-means with the cluster slider and then read the elbow and silhouette plots. Inertia measures squared distances from observations to their assigned centers. Adding clusters usually lowers it, so choosing the lowest value alone would favor a larger k. I look for diminishing improvements and compare them with silhouette scores, group sizes, and feature averages.

The hierarchical method uses Ward linkage, following the class example. Its slider changes the number of groups. The dendrogram shows how groups merge; only the final 25 leaves are displayed so the labels remain readable. It still uses all analyzed rows. The branch colors do not show the selected k.

Both clustering pages include a two-dimensional PCA view and tables of group sizes and original-unit feature means. The clustering models use every selected feature, while the picture shows only two directions. Some differences may therefore be hidden.

On the PCA page, I select the number of components to retain. The cumulative explained-variance curve shows how much input variation those components preserve. I use the component-weight table to see which original features contribute to each direction. The entries in `pca.components_` are component coefficients, not feature-component correlations.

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

I kept the app in one Python file, with numbered steps and direct Matplotlib calls. The upload section follows my Bank ML code: use the CSV in the data folder when the upload box is empty, otherwise read the uploaded file. I changed the sample path and source link.

| Familiar material | Where it appears here |
| --- | --- |
| Earlier Bank Marketing app | Path-based CSV loading, uploader, feature selection, guards, widgets, st.pyplot |
| Video Game Sales Explorer | Sidebar navigation, data preview, groupby summaries |
| IDS Week 11_2 FINAL | StandardScaler, PCA.fit_transform, explained_variance_ratio_, np.cumsum, components_ |
| IDS Week 12_1 in-class and final-review templates | KMeans.fit_predict, inertia_, silhouette_score, for-loop over k, PCA display |
| IDS Week 12_2 in-class and final-review templates | scipy linkage/dendrogram and AgglomerativeClustering.fit_predict |

I referred to the PCA and clustering sections of `IDS_期末代码填空复习.docx`, the Week 11_2 FINAL notebook, and the local Week 12 in-class notebooks. The scaling and model calls follow those examples. I added input checks, the row limit, and the group summary tables. Standardization stays on and hierarchical linkage stays fixed to Ward to keep the script simple.

I did not reuse the classroom comparison of raw cluster IDs with classification labels. Cluster numbers are arbitrary, so that calculation would not give a useful accuracy measure here.

## Project status

The local example is ready to explore, but publishing is still a separate step. I also need to add the deployed link and complete the wider portfolio and GitHub profile updates before submitting the final assignment. The optional extras require spoken videos; adding features to the app alone does not meet those video requirements.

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
