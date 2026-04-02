import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Any
from enum import Enum


class RiskType(Enum):
    MARKET = "MARKET"
    CREDIT = "CREDIT"
    OPERATIONAL = "OPERATIONAL"
    LIQUIDITY = "LIQUIDITY"
    REGULATORY = "REGULATORY"
    REPUTATIONAL = "REPUTATIONAL"


@dataclass
class RiskAssessment:
    risk_type: RiskType
    score: float
    level: str
    drivers: List[str]
    impact_estimate: float
    probability: float
    mitigation: str


@dataclass
class RiskReasoningOutput:
    assessments: List[RiskAssessment]
    aggregate_score: float
    risk_matrix: Dict[str, Any]
    scenario_analysis: Dict[str, float]
    recommendations: List[str]


class RiskReasoningAgent:
    def __init__(self):
        self.thresholds = {"LOW": 0.33, "MEDIUM": 0.66, "HIGH": 1.0}
    
    def _score_to_level(self, score: float) -> str:
        if score < 0.33:
            return "LOW"
        elif score < 0.66:
            return "MEDIUM"
        return "HIGH"
    
    def analyze(self, financial_data: Any, compliance_output: Any) -> RiskReasoningOutput:
        assessments = []
        balance = financial_data.balance_sheet
        income = financial_data.income_metrics
        market = financial_data.market_data
        positions = financial_data.positions
        
        vol = market.get("volatility_90d", 25) / 100
        market_score = min(vol * 2.5, 1.0)
        assessments.append(RiskAssessment(
            RiskType.MARKET,
            round(market_score, 3),
            self._score_to_level(market_score),
            ["Volatility spike", "Correlation breakdown", "Tail risk"],
            income.get("var_95", 10e6) * (1 + market_score),
            0.4 + market_score * 0.3,
            "Hedge with options; reduce concentrated positions"
        ))
        
        leverage = balance["total_liabilities"] / (balance["equity"] + 1e-6)
        credit_score = min(leverage / 15, 1.0)
        assessments.append(RiskAssessment(
            RiskType.CREDIT,
            round(credit_score, 3),
            self._score_to_level(credit_score),
            ["Counterparty default", "Leverage", "Spread widening"],
            balance["total_assets"] * 0.02 * credit_score,
            0.2 + credit_score * 0.4,
            "Strengthen collateral agreements; diversify counterparties"
        ))
        
        op_score = 0.35 + np.random.uniform(0, 0.2)
        assessments.append(RiskAssessment(
            RiskType.OPERATIONAL,
            round(op_score, 3),
            self._score_to_level(op_score),
            ["Fraud", "System failure", "Process gaps"],
            income.get("revenue", 1e9) * 0.01,
            0.15 + op_score * 0.3,
            "Enhance controls; implement fraud detection"
        ))
        
        lcr_implied = balance["cash_equivalents"] / (balance["short_term_debt"] + 1e-6)
        liq_score = max(0, 1 - lcr_implied) if lcr_implied < 1.5 else 0.2
        assessments.append(RiskAssessment(
            RiskType.LIQUIDITY,
            round(liq_score, 3),
            self._score_to_level(liq_score),
            ["Funding gap", "Asset illiquidity", "Margin calls"],
            balance["total_assets"] * 0.05 * liq_score,
            0.1 + liq_score * 0.5,
            "Maintain contingency funding; extend maturities"
        ))
        
        reg_viols = compliance_output.summary.get("total_violations", 0)
        reg_score = min(reg_viols / 5 * 0.5 + 0.2, 1.0)
        assessments.append(RiskAssessment(
            RiskType.REGULATORY,
            round(reg_score, 3),
            self._score_to_level(reg_score),
            ["Compliance breaches", "Regulatory fines", "License risk"],
            reg_viols * 5e6,
            0.3 + reg_score * 0.4,
            "Remediate violations; strengthen compliance program"
        ))
        
        rep_score = 0.25 + reg_score * 0.3
        assessments.append(RiskAssessment(
            RiskType.REPUTATIONAL,
            round(rep_score, 3),
            self._score_to_level(rep_score),
            ["Media exposure", "Stakeholder confidence", "ESG"],
            income.get("revenue", 1e9) * 0.02 * rep_score,
            0.2 + rep_score * 0.2,
            "Proactive communication; ESG initiatives"
        ))
        
        agg = np.mean([a.score for a in assessments])
        risk_matrix = {
            rt.value: {"score": a.score, "level": a.level}
            for rt, a in zip([RiskType.MARKET, RiskType.CREDIT, RiskType.OPERATIONAL, 
                             RiskType.LIQUIDITY, RiskType.REGULATORY, RiskType.REPUTATIONAL], assessments)
        }
        
        scenario_analysis = {
            "base_case": 1.0,
            "stress_10pct": 0.85,
            "stress_25pct": 0.72,
            "stress_50pct": 0.55,
            "extreme": 0.35
        }
        
        high_risks = [a for a in assessments if a.level == "HIGH"]
        recommendations = []
        for a in high_risks:
            recommendations.append(f"Priority: Address {a.risk_type.value} risk - {a.mitigation}")
        if not high_risks:
            recommendations.append("Maintain current risk posture; monitor emerging risks")
        recommendations.append("Conduct quarterly stress testing")
        recommendations.append("Update risk appetite framework")
        
        return RiskReasoningOutput(
            assessments=assessments,
            aggregate_score=round(agg, 3),
            risk_matrix=risk_matrix,
            scenario_analysis=scenario_analysis,
            recommendations=recommendations
        )
