# Customer Segmentation Explorer

## Overview

In this project k-means clustering and hierarchical clustering are used to uncover segments in the wholesale customer dataset. In the main page of the application you can either load an arbitrary CSV-file or use the wholesale customers data set from OpenML (in the data folder you can find the corresponding CSV-file). By uploading another CSV-file you can use other types of data too! In the OpenML data set there are 440 wholesale customers and in addition to the six features (which are related to spending in different categories) there are two more variables Channel and Region. By default Channel and Region are not included in the analysis. By changing the selected features and the component and cluster sliders you can do exploratory analyses on different subsets of the data.

The app has an interface to allow uploading of a CSV file. Alternatively, users can leave the upload box empty to use the bundled OpenML sample. Before running any of the clustering algorithms, the app shows the first five rows of the data uploaded so as to allow users to check if the correct file has been uploaded. I reused the upload code from my Bank Marketing project.

PCA is also included to explore the data in fewer dimensions and inspect explained variance and component weights.

## Deployed app

[Open the deployed app](https://yujun-customer-segmentation.streamlit.app/)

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

## References

- [OpenML Wholesale Customers dataset #1511](https://www.openml.org/search?type=data&id=1511)
- [UCI Wholesale Customers and original data citation](https://archive.ics.uci.edu/dataset/292/wholesale+customers)
- [scikit-learn KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html)
- [scikit-learn PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
- [scikit-learn silhouette_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.silhouette_score.html)
- [SciPy linkage](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html)
- [Streamlit file uploader](https://docs.streamlit.io/develop/api-reference/widgets/st.file_uploader)
