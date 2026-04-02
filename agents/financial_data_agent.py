import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import Dict, List, Any


@dataclass
class Transaction:
    id: str
    timestamp: datetime
    amount: float
    counterparty: str
    category: str
    currency: str
    risk_flag: bool = False


@dataclass 
class PortfolioPosition:
    asset: str
    quantity: float
    market_value: float
    cost_basis: float
    volatility: float
    sector: str


@dataclass
class FinancialDataOutput:
    transactions: List[Transaction]
    positions: List[PortfolioPosition]
    balance_sheet: Dict[str, float]
    income_metrics: Dict[str, float]
    market_data: Dict[str, Any]
    raw_data: pd.DataFrame


class FinancialDataAgent:
    def __init__(self, seed: int = 42):
        self.seed = seed
        np.random.seed(seed)
        
    def _generate_transactions(self, n: int = 500) -> List[Transaction]:
        categories = ["TRADE", "TRANSFER", "LOAN", "FEE", "INTEREST", "DIVIDEND", "FX", "DERIVATIVE"]
        counterparties = ["JPMorgan", "Goldman Sachs", "Morgan Stanley", "Bank of America", "Citigroup", 
                         "Barclays", "Deutsche Bank", "HSBC", "UBS", "Credit Suisse", "BNP Paribas", "Santander"]
        transactions = []
        base_date = datetime.now() - timedelta(days=90)
        for i in range(n):
            ts = base_date + timedelta(days=np.random.randint(0, 90), hours=np.random.randint(0, 24))
            amt = np.random.lognormal(8, 2) * (1 if np.random.random() > 0.4 else -1)
            cat = np.random.choice(categories)
            cpty = np.random.choice(counterparties)
            risk = abs(amt) > 1000000 or cat in ["DERIVATIVE", "FX"] and np.random.random() > 0.7
            transactions.append(Transaction(
                id=f"TXN_{10000+i}",
                timestamp=ts,
                amount=round(amt, 2),
                counterparty=cpty,
                category=cat,
                currency="USD",
                risk_flag=risk
            ))
        return transactions
    
    def _generate_positions(self, n: int = 50) -> List[PortfolioPosition]:
        assets = ["AAPL", "GOOGL", "MSFT", "AMZN", "META", "JPM", "BAC", "GS", "MS", "C", "XOM", "CVX"]
        sectors = ["Technology", "Financials", "Energy", "Healthcare", "Consumer"]
        positions = []
        for i in range(n):
            asset = f"{np.random.choice(assets)}{i%3}" if i >= 12 else np.random.choice(assets)
            qty = np.random.randint(100, 10000)
            mv = qty * np.random.uniform(50, 500)
            cb = mv * np.random.uniform(0.85, 1.15)
            vol = np.random.uniform(0.15, 0.45)
            positions.append(PortfolioPosition(
                asset=asset,
                quantity=float(qty),
                market_value=round(mv, 2),
                cost_basis=round(cb, 2),
                volatility=round(vol, 4),
                sector=np.random.choice(sectors)
            ))
        return positions
    
    def _generate_balance_sheet(self) -> Dict[str, float]:
        assets = np.random.uniform(1e9, 5e9, 5)
        liabilities = np.random.uniform(0.5e9, 2e9, 5)
        return {
            "total_assets": round(sum(assets), 2),
            "cash_equivalents": round(assets[0], 2),
            "investments": round(assets[1], 2),
            "receivables": round(assets[2], 2),
            "total_liabilities": round(sum(liabilities), 2),
            "short_term_debt": round(liabilities[0], 2),
            "long_term_debt": round(liabilities[1], 2),
            "equity": round(sum(assets) - sum(liabilities), 2)
        }
    
    def _generate_income_metrics(self) -> Dict[str, float]:
        revenue = np.random.uniform(500e6, 2e9)
        expenses = revenue * np.random.uniform(0.6, 0.9)
        return {
            "revenue": round(revenue, 2),
            "expenses": round(expenses, 2),
            "net_income": round(revenue - expenses, 2),
            "operating_margin": round((revenue - expenses) / revenue * 100, 2),
            "var_95": round(np.random.uniform(5e6, 50e6), 2),
            "expected_shortfall": round(np.random.uniform(8e6, 80e6), 2)
        }
    
    def _generate_market_data(self) -> Dict[str, Any]:
        dates = pd.date_range(end=datetime.now(), periods=90, freq="D")
        returns = np.random.normal(0.0002, 0.02, 90)
        prices = 100 * np.cumprod(1 + returns)
        return {
            "price_series": pd.Series(prices, index=dates),
            "volatility_90d": round(np.std(returns) * np.sqrt(252) * 100, 2),
            "correlation_matrix": pd.DataFrame(
                np.random.uniform(0.3, 0.9, (5, 5)),
                index=["EQ", "FX", "IR", "CREDIT", "COMMODITY"],
                columns=["EQ", "FX", "IR", "CREDIT", "COMMODITY"]
            )
        }
    
    def collect(self) -> FinancialDataOutput:
        transactions = self._generate_transactions()
        positions = self._generate_positions()
        balance_sheet = self._generate_balance_sheet()
        income_metrics = self._generate_income_metrics()
        market_data = self._generate_market_data()
        df = pd.DataFrame([
            {"id": t.id, "timestamp": t.timestamp, "amount": t.amount, "counterparty": t.counterparty, 
             "category": t.category, "currency": t.currency, "risk_flag": t.risk_flag}
            for t in transactions
        ])
        return FinancialDataOutput(
            transactions=transactions,
            positions=positions,
            balance_sheet=balance_sheet,
            income_metrics=income_metrics,
            market_data=market_data,
            raw_data=df
        )
