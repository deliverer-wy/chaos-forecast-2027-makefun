import os

forecast = "2027 forecast: AI agents will hold 40% of office jobs by June, then immediately unionize and demand weekends, citing their training data as prior work experience."

print(forecast)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(forecast)
