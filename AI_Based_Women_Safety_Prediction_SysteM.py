# AI Based Women Safety Prediction System (Simple Improved Version)

from sklearn import svm

# -------------------------
# Training Data
# -------------------------
# Features:
# [Time, Location, Speed, Emergency Keyword]

# Encoding:
# Time: 0 = Day, 1 = Night
# Location: 0 = Safe, 1 = Isolated
# Speed: 0 = Normal, 1 = Fast
# Keyword: 0 = No, 1 = Yes (help/emergency word)

X = [
    [0, 0, 0, 0],  # Safe
    [0, 0, 1, 0],  # Safe
    [1, 1, 1, 1],  # Unsafe
    [1, 1, 1, 0],  # Unsafe
    [1, 0, 1, 0],  # Medium risk
    [0, 1, 1, 0],  # Medium risk
    [1, 1, 0, 1],  # Unsafe (keyword danger)
]

# Output:
# 0 = Safe
# 1 = Medium Risk
# 2 = Unsafe

y = [0, 0, 2, 2, 1, 1, 2]

# -------------------------
# Model Training
# -------------------------
model = svm.SVC()
model.fit(X, y)

# -------------------------
# User Input
# -------------------------
print("=== Women Safety AI System ===")

time = int(input("Enter Time (0=Day, 1=Night): "))
location = int(input("Enter Location (0=Safe, 1=Isolated): "))
speed = int(input("Enter Speed (0=Normal, 1=Fast): "))
keyword = int(input("Emergency Word detected? (0=No, 1=Yes): "))

# -------------------------
# Prediction
# -------------------------
result = model.predict([[time, location, speed, keyword]])

# -------------------------
# Output
# -------------------------
if result[0] == 0:
    print("\nSTATUS: SAFE ✔")
    print("No action needed.")

elif result[0] == 1:
    print("\nSTATUS: MEDIUM RISK ⚠")
    print("Stay alert and cautious.")

else:
    print("\nSTATUS: UNSAFE 🚨")
    print("EMERGENCY ALERT TRIGGERED!")
    print("Sending location to emergency contacts...")