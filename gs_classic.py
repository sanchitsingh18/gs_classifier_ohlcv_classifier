import pandas as pd

df = pd.read_csv("dagmag.csv")

# convert to numeric
df["CLOSE"] = pd.to_numeric(df["CLOSE"])
df["OPEN"] = pd.to_numeric(df["OPEN"])
df["VOLUME"] = pd.to_numeric(df["VOLUME"])

# features
df["MA20"] = df["CLOSE"].rolling(window=20).mean()
df["vol_avg"] = df["VOLUME"].rolling(window=20).mean()

df["return"] = (df["CLOSE"] - df["CLOSE"].shift(1)) / df["CLOSE"].shift(1)

# signal generation
signals = []

for i in range(len(df)):

    r = df["return"].iloc[i]
    v = df["VOLUME"].iloc[i]
    v_avg = df["vol_avg"].iloc[i]

    if pd.isna(r) or pd.isna(v_avg):
        signals.append(None)
        continue

    volume_ratio = v / v_avg

    if abs(r) < 0.002:
        signals.append("no move")

    elif abs(r) >= 0.002 and volume_ratio > 1.2:
        signals.append("real move")

    else:
        signals.append("fake move")

df["signal"] = signals


df["future_return"] = (df["CLOSE"].shift(-1) - df["CLOSE"]) / df["CLOSE"]

actual = []

for i in range(len(df)):

    fr = df["future_return"].iloc[i]

    if pd.isna(fr):
        actual.append(None)
        continue

    if abs(fr) < 0.002:
        actual.append("no move")
    else:
        actual.append("real move")

df["actual"] = actual


valid = df.dropna(subset=["signal", "actual"])

correct = valid["signal"] == valid["actual"]

accuracy = correct.mean()

print("Accuracy:", accuracy)