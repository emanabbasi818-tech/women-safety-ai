# 🛡️ AI-Based Women Safety Prediction System

> SVM-powered real-time safety risk assessment | Python · scikit-learn

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)

---

## 🌟 Overview

An **SVM-based AI system** that predicts a woman's safety risk level in real-time using four contextual signals, and automatically triggers an emergency alert when an unsafe situation is detected.

### Why It Matters
Women's safety is a critical global issue. This system shows how AI can rapidly process environmental context signals to deliver automated, life-saving risk assessments.

---

## 🔍 How It Works

The model takes 4 binary inputs and classifies into 3 risk levels:

| Input Feature | Values |
|---------------|--------|
| Time of day | `0` = Day · `1` = Night |
| Location type | `0` = Safe area · `1` = Isolated area |
| Movement speed | `0` = Normal · `1` = Fast/unusual |
| Emergency keyword | `0` = Not detected · `1` = Detected |

| Output | Status |
|--------|--------|
| `0` | ✅ **SAFE** — No action needed |
| `1` | ⚠️ **MEDIUM RISK** — Stay alert and cautious |
| `2` | 🚨 **UNSAFE** — Emergency alert triggered! |

---

## 🚀 Usage

```bash
pip install scikit-learn

python "AI Based Women Safety Prediction SysteM.py"

# Example:
# Time (0=Day, 1=Night): 1
# Location (0=Safe, 1=Isolated): 1
# Speed (0=Normal, 1=Fast): 1
# Emergency Word? (0=No, 1=Yes): 1
# → STATUS: UNSAFE 🚨 — Sending location to emergency contacts...
```

---

## 🧠 Model Details

- **Algorithm:** Support Vector Machine (`sklearn.svm.SVC`)
- **Training data:** 7 hand-labeled real-world scenarios
- **Input features:** 4 binary contextual signals
- **Output classes:** 3 (Safe / Medium Risk / Unsafe)

---

## 🔮 Future Enhancements

- [ ] Real GPS location tracking integration
- [ ] NLP-based voice keyword detection
- [ ] Automated SMS/WhatsApp emergency alerts
- [ ] Mobile app (Flutter/React Native)
- [ ] Expanded training dataset for higher accuracy
