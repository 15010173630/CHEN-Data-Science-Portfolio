# CHEN Data Science Portfolio


*Questions, small experiments, and projects from my Introduction to Data Science course.*


## Purpose


I am studying Economics, and this is where I keep the work I do while learning data science. I am using this portfolio to build practical skills in data analysis, visualization, and computational thinking. My first file was a simple check that Python and its libraries ran on my machine. After that I made a small Streamlit page and began working with a larger game sales dataset. Those steps are different in size, but they all belong here: this repository is meant to show how my thinking and my work change during the course.


I am especially interested in what a dataset can and cannot tell me. A filter or a chart can make a pattern easier to notice, but it does not answer every question by itself. I want future projects to include more of that reasoning: why I chose a question, what I tried, and where I still have doubts.


## At a Glance


- [Week 2](Week_2/) — Python setup check
- [Week 3](week_3/) — first Streamlit exercise
- [Portfolio Update 1 — Video Game Sales Explorer](basic_streamlit_app/) — sales by platform, year, and region
- [Portfolio Update 2 — 2008 Olympic Medalists: Tidy Data Project](TidyData-Project/) — reshape medalist data into a tidy table, then compare records with pivot tables and heatmaps


- [Portfolio Update 3 — Bank Marketing ML Lab](MLStreamlitApp/) — decision tree training with CSV upload and adjustable settings. [Open the deployed app](https://chen-data-science-portfolio-jdkjhvsweo26n6ykrpu3zk.streamlit.app/)

- [Final Project — Customer Segmentation Explorer](MLUnsupervisedApp/) — explore customer spending with k-means, hierarchical clustering, and PCA. [Open the deployed app](https://yujun-customer-segmentation.streamlit.app/)

## Tools and Skills


- Python, pandas, NumPy
- Streamlit
- Jupyter, Google Colab
- Git, GitHub, Markdown
- Exploratory analysis and visualization
- Decision trees, train/test evaluation, and model deployment


## Portfolio Status

Bank Marketing ML Lab is an extension of what we did in class building a decision tree. It runs as an application in Streamlit. You can upload your own CSV, or use the bank marketing dataset, pick your target, and adjust two hyperparameters. The results on the test set include accuracy, recall for each class, and a confusion matrix.

This project adds supervised learning and model deployment to my portfolio. The video game app used Python to filter data and create graphs and charts. The tidy data project was about preparing data for analysis. Here I have taken the decision tree steps from class through training and testing, then put them on Streamlit Community Cloud. The public app can be used without setting up Python on a local machine.

The final project builds on the Bank Marketing app by reusing CSV uploads and interactive controls. Instead of predicting a target, it standardizes selected features to explore clusters and uses PCA to reduce dimensions, extending my work from supervised to unsupervised learning.
