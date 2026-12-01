import subprocess
import sys


# -----------------------------------
# 1. Run data collection
# -----------------------------------

print("\n===================================")
print("STEP 1: Collecting crypto data")
print("===================================\n")

subprocess.run(
    [sys.executable, "src/coingecko.py"],
    check=True
)


# -----------------------------------
# 2. Run analysis preparation
# -----------------------------------

print("\n===================================")
print("STEP 2: Preparing analysis dataset")
print("===================================\n")

subprocess.run(
    [sys.executable, "src/analysis_prep.py"],
    check=True
)


# -----------------------------------
# 3. Pipeline completed
# -----------------------------------

print("\n===================================")
print("PIPELINE COMPLETED SUCCESSFULLY")
print("===================================\n")