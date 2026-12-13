
from sklearn.tree import DecisionTreeClassifier

# 1. Past labelled data
x = [
    [812, 120, 6.4],
    [545, 0, 0.38],
    [760, 85, 4.8],
    [698, 40, 2.1],
    [512, 12, 0.22],
    [790, 200, 9.5],
    [601, 0, 0.65],
]

# 1 = Approved, 0 = Rejected
y = [1, 0, 1, 1, 0, 1, 0]

# 2. Training
model = DecisionTreeClassifier(random_state=42)
model.fit(x, y)

# 3. Prediction
rohan = [[780, 85, 4.8]]
risky = [[520, 0, 0.25]]

print("Rohan Loan Status:",
      "Approved" if model.predict(rohan)[0] == 1 else "Rejected")

print("Risky Loan Status:",
      "Approved" if model.predict(risky)[0] == 1 else "Rejected")
