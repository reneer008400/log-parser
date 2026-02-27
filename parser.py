import matplotlib.pyplot as plt
import pandas as pd
import sys

def parse_log(filepath):
    data = []

    with open(filepath, "r") as file:
        for line in file:
            parts = line.strip().split(" ", 3)
            if len(parts) < 4:
                continue
            timestamp = parts[0] + " " + parts[1]
            level = parts[2]
            message = parts[3]

            data.append({
                "timestamp": timestamp,
                "level": level,
                "message": message
            })

    return pd.DataFrame(data)


if __name__ == "__main__":
    # Use file from CLI argument, else default to sample.log
    if len(sys.argv) > 1:
        log_file = sys.argv[1]
    else:
        log_file = "sample.log"

    df = parse_log(log_file)
    print(df)

    # Log-level summary
    print("\nLog Level Summary:")
    print(df['level'].value_counts())

    # ERROR analysis
    error_count = df[df['level'] == 'ERROR'].shape[0]
    print("\nTotal Errors:", error_count)
    print("\nError Breakdown:")
    print(df[df['level'] == 'ERROR']['message'].value_counts())
    if error_count > 5:
        print("\n⚠️ ALERT: High number of errors!")
    error_df = df[df['level'] == 'ERROR']

    error_df['timestamp'] = pd.to_datetime(error_df['timestamp'])
    error_df.groupby(error_df['timestamp'].dt.hour).size().plot(kind='bar')
    plt.title("Errors per Hour")
    plt.xlabel("Hour")
    plt.ylabel("Number of Errors")
    plt.show()

# Save CSV
    df.to_csv("log_report.csv", index=False)
    print("\nReport saved as log_report.csv")

