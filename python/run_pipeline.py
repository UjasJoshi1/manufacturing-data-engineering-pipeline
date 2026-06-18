import subprocess
import sys
import os
from datetime import datetime

os.makedirs("logs", exist_ok=True)

log_file = "logs/pipeline_log.txt"

scripts = [
    "python/profile_dataset.py",
    "python/relationship_check.py",
    "python/validation_rules.py",
    "python/load_to_mysql.py"
]

with open(log_file, "a") as f:

    f.write("\n")
    f.write("=" * 50)
    f.write("\n")

    f.write(
        f"Pipeline Run: {datetime.now()}\n"
    )

    for script in scripts:

        f.write(
            f"\nRunning {script}\n"
        )

        result = subprocess.run(
            [sys.executable, script],
            capture_output=True,
            text=True
        )

        f.write(result.stdout)

        if result.returncode != 0:
            f.write(result.stderr)
            f.write("\nFAILED\n")
            break

    else:
        f.write("\nSUCCESS\n")

print("Pipeline Completed")