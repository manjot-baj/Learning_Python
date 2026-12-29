# Normal function: builds the whole list in memory first
def get_numbers_list(n):
    result = []
    for i in range(n):
        result.append(i)
    return result  # Function finishes and destroys local variables


# Generator function: produces one number at a time
def get_numbers_gen(n):
    for i in range(n):
        yield i  # Pauses here, hands back 'i', resumes next time


# --------------------------------------------------------------------------------------


def stream_error_logs(file_path, keyword="ERROR"):
    """Lazily yields log lines containing the keyword."""
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:  # Iterates line-by-line (does NOT load the whole file)
            if keyword in line:
                yield line.strip()


# Usage: only 1 matching line is in memory at any moment
# for error_line in stream_error_logs("app_5gb.log", keyword="ERROR"):
#     print(error_line)


# -----------------------------------------------------------------------------------------
import json


def stream_filtered_json(file_path, target_status=500):
    """Lazily parses and yields matching JSON records line by line."""
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue  # Skip blank lines

            record = json.loads(line)
            if record.get("status") == target_status:
                yield record


# Usage: process or write each matching record immediately
# for entry in stream_filtered_json("events_5gb.jsonl", target_status=500):
#     print(entry["request_id"], entry["message"])

# ---------------------------------------------------------------------------------------------

print(get_numbers_list(10))

for each in get_numbers_gen(10):
    print(each)

