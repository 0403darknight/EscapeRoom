import pandas as pd
log_df = pd.read_csv("challenge1.txt")
suspicious_pd = log_df[log_df["status code"]==403]
print(suspicious_pd)