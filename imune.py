import numpy as np

# -------------------------------
# Data
# -------------------------------
X = np.array([
    [0.1, 0.2],
    [0.15, 0.25],
    [0.2, 0.3],
    [0.8, 0.9],
    [0.75, 0.85],
    [0.9, 0.95]
])

y = np.array([0, 0, 0, 1, 1, 1])

# -------------------------------
# Distance Function
# -------------------------------
def distance(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

# -------------------------------
# Step 1: Generate Detectors
# -------------------------------
num_detectors = 50
detectors = np.random.rand(num_detectors, 2)

# -------------------------------
# Step 2: Negative Selection
# Remove detectors close to NORMAL data
# -------------------------------
threshold = 0.2
valid_detectors = []

for d in detectors:
    match = False
    for i in range(len(X)):
        if y[i] == 0:  # only normal data
            if distance(d, X[i]) < threshold:
                match = True
                break
    if not match:
        valid_detectors.append(d)

valid_detectors = np.array(valid_detectors)

print("Valid Detectors:\n", valid_detectors)

# -------------------------------
# Step 3: Prediction Function
# -------------------------------
def predict(sample):
    for d in valid_detectors:
        if distance(sample, d) < threshold:
            return 1  # Damage
    return 0  # No Damage

# -------------------------------
# Step 4: Test
# -------------------------------
print("\nClassification Results:")

for i in range(len(X)):
    pred = predict(X[i])
    print("Input:", X[i], "Predicted:", pred, "Actual:", y[i])