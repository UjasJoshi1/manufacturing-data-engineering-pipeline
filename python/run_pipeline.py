import subprocess
import sys
import os
from datetime import datetime
from audit_logger import log_pipeline_run

os.makedirs("logs", exist_ok=True)
log_file = "logs/pipeline_log.txt"

# Cleaned paths to match standard directory execution
scripts = [
    "python/profile_dataset.py",
    "python/relationship_check.py",
    "python/validation_rules.py",
    "python/load_to_mysql.py"
]

start_time = datetime.now()
status = "SUCCESS"
error_message = None
rows_loaded = 0  # Initialize dynamically

try:
    with open(log_file, "a") as f:
        f.write("\n" + "-" * 50 + "\n\n")
        f.write(f"Pipeline Run Started: {start_time}\n")
        
        for script in scripts:
            f.write(f"\nRunning: {script}\n")
            
            # Safe cross-platform path handling
            script_path = os.path.normpath(script)
            
            result = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True
            )
            
            f.write(result.stdout)
            
            if result.returncode != 0:
                f.write(result.stderr)
                f.write("\nSTAGE FAILED\n")
                status = "FAILED"
                # Capture clean error output instead of a raw object print
                error_message = f"Error in {script}: {result.stderr.strip()}"
                break
            else:
                f.write("\nSTAGE SUCCESS\n")
                
except Exception as main_err:
    status = "CRITICAL_SYSTEM_ERROR"
    error_message = str(main_err)

finally:
    # This block is GUARANTEED to execute no matter what happens above
    end_time = datetime.now()
    
    log_pipeline_run(
        pipeline_name="AdventureWorks ETL",
        start_time=start_time,
        end_time=end_time,
        status=status,
        rows_loaded=rows_loaded,  # Will pass dynamically or default to 0
        error_message=error_message
    )
    print(f"Pipeline Completed with status: {status}")
