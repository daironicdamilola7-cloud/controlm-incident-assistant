def parse_log(path):
    result = {"job_name": None, "status": None}

    with open(path) as f:
        for line in f:
            if line.startswith("JOB NAME"):
                result["job_name"] = line.split(":")[1].strip()
            if line.startswith("STATUS"):
                result["status"] = line.split(":")[1].strip()

    return result

print(parse_log("sample_logs/logs 01 s0c7 data exception.txt"))