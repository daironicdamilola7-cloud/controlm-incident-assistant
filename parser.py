def parse_log(path):
    result = {"job_name": None, "status": None, "abend": None}

    with open(path) as f:
        for line in f:
            if line.startswith("JOB NAME"):
                result["job_name"] = line.split(":")[1].strip()
            if line.startswith("STATUS"):
                result["status"] = line.split(":")[1].strip()
            if "ABEND=" in line:
                result["abend"] = line.split("ABEND=")[1].split()[0]     

    return result

print(parse_log("sample_logs/logs 01 s0c7 data exception.txt"))
print(parse_log("sample_logs/logs 02 s806 unfound module.txt"))
print(parse_log("sample_logs/logs 03 sb37 vol space exhausted.txt"))
print(parse_log("sample_logs/logs 09 job successful.txt"))