import subprocess
import sys
import time

start_time = time.time()

steps = [
    "python/load_to_mysql.py",
    "python/build_warehouse.py",
    "python/validation_rules.py",
    "python/data_quality_report.py"
]

for step in steps:

    print(f"\nRunning: {step}")

    result = subprocess.run(
        [sys.executable, step],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.returncode != 0:
        print(result.stderr)
        raise Exception(f"Pipeline failed at {step}")

print("\nPipeline Success")
print(f"Runtime: {round(time.time()-start_time,2)} seconds")