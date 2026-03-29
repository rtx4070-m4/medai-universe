
import subprocess, sys

modules = [
"imaging/train_cnn.py",
"predictive/sepsis_model.py",
"genomics/gene_risk_model.py",
"heor/cost_effectiveness.py"
]

for m in modules:
    print("Running", m)
    subprocess.run([sys.executable, m])
