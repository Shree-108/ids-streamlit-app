import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pickle

# Sample dataset
data = pd.DataFrame({
    "f1":[1,2,3,4,5,6],
    "f2":[2,3,4,5,6,7],
    "label":[0,0,0,1,1,1]
})

X = data[["f1","f2"]]
y = data["label"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestClassifier()
model.fit(X_scaled, y)

pickle.dump(model, open("model.pkl","wb"))
pickle.dump(scaler, open("scaler.pkl","wb"))

print("Model created successfully!")