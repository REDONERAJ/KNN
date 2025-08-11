import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import joblib

url = "https://archive.ics.uci.edu/ml/machine-learning-databases/ionosphere/ionosphere.data"
feature_names = [f"feature_{i+1}" for i in range(34)] + ["target"]
df = pd.read_csv(url, header=None, names=feature_names)

X = df.iloc[:, :-1]
y = df.iloc[:, -1]
y = (y == 'g').astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

joblib.dump(model, 'ionosphere_knn_model.pkl')
