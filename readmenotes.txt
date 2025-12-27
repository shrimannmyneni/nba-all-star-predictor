MVP Prediction Model - Data Strategy
Goal: Predict betting odds for top 20 MVP candidates based on current season performance and historical trends.
Data Sources

Primary: Basketball Reference (pro-basketball-reference.com)
Method: Python + BeautifulSoup, scrape on-demand when running model
Historical Training Data: Past 10-20 NBA seasons

Tables to Scrape
1. Advanced Stats (Priority 1)

Includes: PER, Win Shares, WS/48, BPM, VORP, TS%, Usage Rate
Why: Strongest historical correlation with MVP voting; captures player value beyond box score

2. Per Game Stats (Priority 2)

Includes: PTS, REB, AST, FG%, 3P%, FT%, STL, BLK, TOV, PF
Why: Traditional metrics that heavily influence voter perception; narrative importance (e.g., 30 PPG club)

3. Team Records (Priority 1)

Includes: Wins, losses, playoff seeding
Why: MVP almost always goes to top-4 seed; team success is critical filter

4. Historical MVP Voting Results (Priority 1)

Why: Training labels for model; shows voting patterns and biases

5. Totals (Optional)

Why: Games played eligibility filter (typically 60+ games minimum)

Why This Approach
Combines advanced analytics (predictive power) with traditional stats (voter psychology) to model both player performance and MVP selection patterns.