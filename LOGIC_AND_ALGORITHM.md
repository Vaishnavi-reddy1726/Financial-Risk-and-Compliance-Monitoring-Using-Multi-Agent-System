# Logic and Algorithm — Financial Risk & Compliance Monitoring (Lab 4)

**In my own words — simple English explanation**

---

## 1. Overall Flow — How the System Works

The system uses four agents that run one after another. An orchestrator starts the process and passes data between them.

**Flow:**  
Raw Data → Financial Data Agent → Compliance Rule Agent → Risk Reasoning Agent → Executive Alert Agent → Final Report

Each agent takes output from the previous one, does its work, and hands data to the next. The goal is to detect regulatory risk and produce a risk and compliance report.

---

## 2. Financial Data Agent — What It Does

**Role:** This agent gathers or generates all financial data needed for the rest of the system.

**Logic:**

1. **Transactions**
   - Creates 500 sample transactions over 90 days.
   - Uses a lognormal distribution so amounts look realistic (small transactions common, large ones rare).
   - Randomly assigns amounts as positive or negative (about 60% positive).
   - Picks from categories: TRADE, TRANSFER, LOAN, FEE, INTEREST, DIVIDEND, FX, DERIVATIVE.
   - Assigns counterparties (e.g., JPMorgan, Goldman Sachs).
   - Marks a transaction as risky if amount > $1M or if it is FX/DERIVATIVE and passes a random check.

2. **Portfolio Positions**
   - Creates around 50 positions in equities (e.g., AAPL, GOOGL).
   - Market value = quantity × random price between 50 and 500.
   - Cost basis = market value × random factor (0.85–1.15).
   - Volatility is a random value between 0.15 and 0.45.

3. **Balance Sheet**
   - Generates random assets and liabilities (roughly billions).
   - Equity = total assets − total liabilities.
   - Keeps cash, investments, receivables, short-term and long-term debt.

4. **Income Metrics**
   - Revenue and expenses in a range (expenses around 60–90% of revenue).
   - Computes net income and operating margin.
   - Generates VaR (95%) and expected shortfall as risk metrics.

5. **Market Data**
   - Simulates 90 days of returns with small mean (0.02%) and standard deviation (2%).
   - Builds a price series from those returns.
   - Volatility (90-day, annualized) = daily std × √252 × 100.
   - Builds a 5×5 correlation matrix for risk factors (EQ, FX, IR, CREDIT, COMMODITY).

**Algorithm in simple terms:** Use random sampling with realistic distributions so the data looks like real financial data. A fixed seed makes results reproducible.

---

## 3. Compliance Rule Agent — What It Does

**Role:** This agent checks the financial data against regulatory rules and flags violations.

**Logic — Rules Applied:**

1. **Capital Adequacy Ratio (Basel III)**
   - CAR = equity ÷ total assets.
   - Must be ≥ 10.5%. If lower → violation.

2. **Leverage Ratio (Basel III)**
   - Leverage = equity ÷ total liabilities.
   - Must be ≥ 3%. If lower → violation.

3. **Liquidity Coverage Ratio (Basel III)**
   - LCR = cash equivalents ÷ short-term debt.
   - Must be ≥ 1.0. If lower → violation.

4. **Net Stable Funding Ratio (Basel III)**
   - NSFR = (equity + long-term debt) ÷ total liabilities.
   - Must be ≥ 1.0. If lower → violation.

5. **Concentration Limit (MiFID II)**
   - Concentration = largest position value ÷ total portfolio value.
   - Must be ≤ 25%. If higher → violation.

6. **AML / Suspicious Activity**
   - Counts transactions above $500,000.
   - If more than 50 such transactions → violation (triggers SAR review).

**Severity:**  
Basel III CAR and Leverage = CRITICAL.  
LCR, NSFR, AML = HIGH.  
MiFID concentration = MEDIUM.

**Algorithm in simple terms:** For each rule, compute the metric, compare to the threshold, and record pass or fail. Count how many violations by severity.

---

## 4. Risk Reasoning Agent — What It Does

**Role:** This agent estimates risk across six categories and produces recommendations.

**Logic — Risk Scoring (0 to 1):**

1. **Market Risk**
   - Score = min(volatility_90d × 2.5, 1.0).
   - Higher volatility → higher score.

2. **Credit Risk**
   - Leverage = total liabilities ÷ equity.
   - Score = min(leverage ÷ 15, 1.0).

3. **Operational Risk**
   - Base score 0.35 plus random 0–0.20.

4. **Liquidity Risk**
   - Liquidity score = 1 − LCR if LCR < 1.5, else 0.2.
   - Lower LCR → higher liquidity risk.

5. **Regulatory Risk**
   - Score = min((number of compliance violations ÷ 5) × 0.5 + 0.2, 1.0).
   - More violations → higher regulatory risk.

6. **Reputational Risk**
   - Score = 0.25 + (regulatory risk score × 0.3).

**Risk Levels (from score):**
- 0–0.33: LOW  
- 0.33–0.66: MEDIUM  
- 0.66–1.0: HIGH  

**Aggregate Risk:** Average of all six scores.

**Stress Test Scenarios:**  
Predefined multipliers for portfolio value:
- Base case: 1.0  
- 10% stress: 0.85  
- 25% stress: 0.72  
- 50% stress: 0.55  
- Extreme: 0.35  

**Recommendations:**
- For each HIGH risk → add a priority action with mitigation.
- Always add: quarterly stress testing and updating risk appetite.

**Algorithm in simple terms:** Turn balance sheet, market, and compliance data into six risk scores, then map scores to levels and derive aggregate risk and recommendations.

---

## 5. Executive Alert Agent — What It Does

**Role:** This agent raises alerts and builds the final report for management.

**Logic — Alerts:**
- For each CRITICAL or HIGH compliance violation → create an alert.
- For each HIGH risk category → create an alert.
- If no alerts → create a single “No Critical Issues” info alert.

**Report Contents:**
- Report ID and period.
- Executive summary: aggregate risk, violation counts, critical/high counts.
- Key metrics: risk score, violations, passed checks, assets, equity, VaR, active alerts.
- All alerts with title, summary, and required action.
- Risk highlights (each risk type and level).
- Compliance highlights (violations or “all passed”).
- Recommendations from the Risk Reasoning Agent.

**Algorithm in simple terms:** Turn compliance and risk outputs into structured alerts and a text report.

---

## 6. Orchestrator — What It Does

**Role:** Runs the whole pipeline in the correct order and passes data between agents.

**Flow:**
1. Call Financial Data Agent → collect data.  
2. Pass data to Compliance Rule Agent → evaluate.  
3. Pass financial data + compliance output to Risk Reasoning Agent → analyze.  
4. Pass compliance + risk output to Executive Alert Agent → generate alerts and report.

**Algorithm in simple terms:** Sequential pipeline. Each step uses the outputs of earlier steps.

---

## 7. Visualization Logic — How Charts Are Built

1. **Architecture Diagram**  
   Draw boxes for Orchestrator and each agent. Draw arrows from Orchestrator to agents and from agents to the report box.

2. **Data Flow Diagram**  
   Draw boxes for Raw Data → Financial Data Agent → Compliance Rule Agent → Risk Reasoning Agent → Executive Alert Agent. Arrows show direction of data flow.

3. **Risk Matrix**  
   Horizontal bar chart of risk scores by category. Color by level: green (LOW), orange (MEDIUM), red (HIGH). Dashed vertical lines at 0.33 and 0.66.

4. **Compliance Chart**  
   Pie chart: passed vs violations. Bar chart: violations by severity (CRITICAL, HIGH, MEDIUM, etc.).

5. **Transaction Flow**  
   Line chart: daily transaction volume. Bar chart: volume by category (TRADE, LOAN, FX, etc.).

6. **Correlation Heatmap**  
   Heatmap of correlations between EQ, FX, IR, CREDIT, COMMODITY. Higher values = more correlated.

7. **Scenario Analysis**  
   Bar chart of stress scenarios (base, 10%, 25%, 50%, extreme) and their portfolio value multipliers.

---

## 8. Summary — In One Paragraph

We first generate or collect financial data (transactions, positions, balance sheet, market data). Then we check it against regulatory rules (Basel III, MiFID II, AML, etc.) and record violations. Next we score six risk types and derive an overall risk level and recommendations. Finally we turn compliance and risk results into executive alerts and a report, plus charts. The orchestrator runs these steps in sequence so we can detect regulatory risk and produce a clear risk and compliance report.
