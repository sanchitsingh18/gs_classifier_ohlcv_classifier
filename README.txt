Favourites from Internet
GS Classic — Rule-Based OHLCV Market Movement Classifier

Overview

GS Classic is a basic rule-based classifier built using OHLCV (Open, High, Low, Close, Volume) data.
The goal of this project is to explore how simple features like price movement and volume can be used to classify market behavior.

This is an experimental learning project focused on understanding:

• feature engineering

• rule-based classification

• evaluation using historical data

Features Used

The model uses simple derived features from OHLCV data:

• Return: Percentage change in price between consecutive candles

• Volume Ratio: Current volume compared to rolling average volume

• Moving Average (MA20): 20-period average of closing price

Classification Logic

Each candle is classified into one of three categories:

• No Move → Small price change (below threshold)

• Real Move → Significant price movement with high volume

• Fake Move → Significant price movement without strong volume support

Evaluation Method

The model is evaluated by comparing predicted labels with actual future price movement.

• Future return is calculated using the next candle

• Predictions are compared against actual outcomes

• Accuracy is computed as the percentage of correct predictions

Result

• Baseline Accuracy: ~25% (3-class classification)

This indicates that simple rule-based logic is not sufficient to capture market behavior effectively.

Key Learnings

• Market behavior is noisy and not easily captured by simple rules

• Feature design is more important than adding more conditions

• Evaluation against future data is essential to avoid false confidence

• Rule-based systems have limited predictive power without deeper modeling

Project Structure

• main.py → Core logic (data processing, classification, evaluation)

• dagmag.csv → Sample OHLCV dataset

• requirements.txt → Dependencies

Future Work

• Improve feature engineering

• Test different thresholds and parameters

• Replace rule-based logic with machine learning models

• Explore better evaluation metrics beyond accuracy

Disclaimer

This project is for educational and experimental purposes only.
It is not a trading system and does not provide financial advice.