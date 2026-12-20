KNOWN_ERRORS = {
    "S0C7": {
        "meaning": "data exception: the program attempted to perform an operation on a field that is an invalid packed decimal data",
        "common_causes": [
                         "Invalid data in a field or variable",
                         "A field that was never initialized, a field that was initialized with invalid data, or a field that was corrupted during processing",
                         "A record layout file mismatch",
        ],
        "operator_action": [
                           "Find the bad record (dump or SYSOUT)",
                           "Don't rerun the job until the cause of the S0C7 is found and fixed",
                           "Escalate to the application owner or developer for further investigation",
        ],
    },
    "S806": {
        "meaning": "module not found: the program attempted to load a module that is not available during execution",
        "common_causes": [
            "Load library missing from STEPLIB/JOBLIB, or the wrong library specified",
            "Load module member name mismatch",
            "Program not compiled and link-edited into the load library",
        ],
        "operator_action": [
            "Verify the spelling of the load module name the program is trying to load",
            "Check the target load library and ensure it contains the required load module",
            "Ensure that the module has been deployed and linked correctly",
        ],
    },
    "SB37": {
        "meaning": "out of space: during program execution, the volume ran out of space with nowhere to extend the dataset",
        "common_causes": [
            "The volume is full, so no secondary extent could be allocated",
            "Loop in the program that keeps writing to the dataset without checking for space",
            "The dataset reached the maximum of 16 extents on the volume",
        ],
        "operator_action": [
            "Check to see the exact DDNAME and DSN that ran out of space",
            "If the output volume looks abnormal (possible loop), escalate to the application team before rerunning",
            "Increase the SPACE parameter in the JCL (or allow more volumes), then restart from the failed step",
        ],
    },
    "S322": {
        "meaning": "cpu time limit exceeded: during program execution, the job step ran past its cpu time limit parameter",
        "common_causes": [
            "A PERFORM loop in the program that keeps executing without an exit condition",
            "TIME= parameter in the JCL is set too low for the job step",
            "Job class or system settings running heavy batch jobs on a strict cpu time limit",
        ],
        "operator_action": [
            "Check whether the step was looping (repeated messages, unusual output volume, CPU far above normal)",
            "If it's a genuine longer run (e.g. more data than usual), increase TIME= on the JOB or EXEC statement with approval, then rerun",
            "If a loop is suspected, don't rerun; escalate to the application team with the PSW/dump",
        ],
    },
    "S222": {
        "meaning": "operator cancel: during program execution, the operator cancelled the job",
        "common_causes": [
            "A CANCEL command was issued by the operator against the job",
            "The program is stuck or looping, and the operator cancelled it to prevent further issues",
            "A Control-M job was cancelled by the operator because it missed its SLA or was taking too long to complete",
        ],
        "operator_action": [
            "Check JESMSGLG and SYSOUT for the reason of cancellation",
            "Check start time, end time, and elapsed time to see if was stuck or looping",
            "If you didn't cancel the job, check with the operator to see why it was cancelled",
            "Once the reason is confirmed, rerun or restart the job only if the cancel wasn't intentional (e.g. not a deliberate stop for a bad run)",
        ],
    },
    "RC":   {  
        "meaning": "A non-zero step return code (not an abend). 0 = success, 4 = warning, 8 = error, 12 = severe error, 16 = terminal error. The return code itself does not stop the job: COND= or IF/THEN logic in the JCL decides whether later steps run.",             
        "common_causes": [
            "The program's validation found missing or invalid input records",
            "The expected input data was not available, or the program could not access it",
            "A utility (sort, copy, delete, etc.) failed to complete successfully",
            "A sort step ran out of work space or capacity (ICE046A): check the SORTWK allocations",
        ],
        "operator_action": [
            "Check SYSOUT for the step's own error messages",
            "Check whether this RC is normal for this job (some jobs routinely end with RC=04)",
            "Don't rerun until the cause is known and fixed",
            "Check the Control-M job definition to see which return codes are treated as OK",
            "Escalate to the application team",
        ],
    },
        "SD37": {
        "meaning": "Out of space: the dataset's primary space allocation is full and no secondary space was specified, so it cannot extend.",
        "common_causes": [
            "SPACE= in the JCL has a primary amount but no secondary amount",
            "More input data than usual, so the output outgrew the primary allocation",
            "A loop in the program writing more records than expected",
        ],
        "operator_action": [
            "Find the DDNAME and DSN that ran out of space (IEC031I message)",
            "Check whether the output volume looks abnormal (possible loop); if so, escalate before rerunning",
            "Add a secondary amount to SPACE= (or increase the primary) with approval, then restart from the failed step",
        ],
    },
    "JCL ERROR": {
        "meaning": "JCL error: the job was rejected or a step failed before the program ran, because the JCL itself was invalid or referenced something that doesn't exist. No program code was executed.",
        "common_causes": [
            "A dataset named on a DD statement does not exist or is not cataloged (IEF212I)",
            "A syntax error or misspelled keyword in the JCL",
            "A referenced program, procedure or library is missing",
        ],
        "operator_action": [
            "Read the IEF messages in JESMSGLG/JESYSMSG to find the exact DD statement or line at fault",
            "Check whether the missing dataset should have been created by an earlier job (a scheduling dependency in Control-M)",
            "Don't rerun until the JCL or the missing dataset is fixed",
            "Escalate to the application or scheduling team if the JCL needs changing",
        ],
    },
    'S0C4': {
            "meaning": "Protection exception: the program attempted to access storage that it is not authorized to access",
            "common_causes": [
                "Uninitialized pointer or variable",
                "Subscript index out of range for an array or table",
                "Wrong record layout or data structure mismatch",
            ],
            "operator_action": [
                "Find the failing program and offset in the dump or SYSOUT",
                "Don't rerun blindly until the cause is found and fixed",
                "Escalate to the application owner or developer for further investigation",
            ],
        },
        "S013": {
            "meaning": "Open error: the file's attributes conflict with the program's (-20 = block size not a multiple of LRECL, -18 = PDS member not found)",
            "common_causes": [
                "LRECL/RECFM/BLKSIZE mismatch between the program and the dataset",
                "Wrong dataset named on the DD statement",
                "Missing member from a PDS or PDSE (013-18)",
            ],
            "operator_action": [
                "Read the IEC141I code and DD name to find the exact dataset and member at fault",
                "Compare the dataset's attributes with what the program expects",
                "Fix the JCL or file, then rerun",
            ],
        },
        "S913": {
            "meaning": "Security violation: RACF denied access to a dataset or resource",
            "common_causes": [
                "The job's user ID or group ID does not have permission to access the dataset",
                "A new dataset not yet covered by a profile",
            ],
            "operator_action": [
                "Read ICH408I (user, dataset, access wanted vs allowed)",
                "Request access from the security administrator; operators do not grant RACF access themselves",
                "Never use another user's ID to get around it",
            ],
        },
        "S878": {
            "meaning": "Not enough virtual storage: the program attempted to allocate more storage than is available in the address space",
            "common_causes": [
                "REGION too small in the JCL for the program's requirements",
                "Program needs more memory than usual (bigger input)",
            ],
            "operator_action": [
                "Increase REGION= on the JOB/EXEC with approval and rerun",
                "Escalate if it keeps growing (possible leak)",
            ],
        },
        "U4038": {
            "meaning": "Language Environment ended a COBOL program after a severe runtime error",
            "common_causes": [
                "An underlying program check that Language Environment intercepted, e.g. S0C7 (data), S0C4 (protection), S0C9/S0CB (divide by zero)",
                "Often a data exception or protection exception (look at the CEE message for the underlying abend)",
            ],
            "operator_action": [
                "Read the CEE message to find the real cause (e.g. CEE3207S = data exception, so handle it like S0C7)",
                "Escalate to the application owner or developer for further investigation",
            ],
        },
}