from pathlib import Path
from pickle import NONE
import re   # put this line at the very TOP of the file

def parse_log(path):
    result = {"job_name": None, "status": None, "abend": None,
                "return_code": None, "failed_step": None}

    with open(path) as f:
        for line in f:
            if line.startswith("JOB NAME"):
                result["job_name"] = line.split(":")[1].strip()
            if line.startswith("STATUS"):
                result["status"] = line.split(":")[1].strip()
            if "ABEND=" in line:
                if result["abend"] is None:
                    result["abend"] = line.split("ABEND=")[1].split()[0]
                

            rc = None
            if "RC=" in line:
                rc = line.split("RC=")[1].split()[0]
                if rc not in ("0000", "00"):
                    result["return_code"] = rc

            if line.startswith("STEP") and ("ABEND=" in line or "JCL ERROR" in line or (rc is not None and rc not in ("0000", "00"))):
                result["failed_step"] = line.split()[0]   

    return result

if __name__ == "__main__":
    for log_file in sorted(Path("sample_logs").glob("*.txt")):
        data = parse_log(log_file)
        print(f"File: {log_file.name}")
        for key, value in data.items():
            print(f"  {key}: {value}")
        print()
