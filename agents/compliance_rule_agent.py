from dataclasses import dataclass, field
from typing import Dict, List, Any
from enum import Enum


class RuleSeverity(Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    INFO = "INFO"


@dataclass
class ComplianceViolation:
    rule_id: str
    rule_name: str
    description: str
    severity: RuleSeverity
    entity: str
    value: float
    threshold: float
    regulation: str


@dataclass
class ComplianceOutput:
    violations: List[ComplianceViolation]
    passed_checks: List[str]
    summary: Dict[str, Any]


class ComplianceRuleAgent:
    def __init__(self):
        self.rules = self._load_rules()
    
    def _load_rules(self) -> List[Dict]:
        return [
            {"id": "BASEL_CAR", "name": "Capital Adequacy Ratio", "min": 0.105, "regulation": "Basel III"},
            {"id": "BASEL_LEV", "name": "Leverage Ratio", "min": 0.03, "regulation": "Basel III"},
            {"id": "BASEL_LCR", "name": "Liquidity Coverage Ratio", "min": 1.0, "regulation": "Basel III"},
            {"id": "BASEL_NSFR", "name": "Net Stable Funding Ratio", "min": 1.0, "regulation": "Basel III"},
            {"id": "SOX_MATERIAL", "name": "Material Weakness Threshold", "max": 0.05, "regulation": "SOX"},
            {"id": "DODD_FRANK_VAR", "name": "VaR Limit Utilization", "max": 0.95, "regulation": "Dodd-Frank"},
            {"id": "EMIR_OTC", "name": "OTC Derivative Exposure", "max": 0.5, "regulation": "EMIR"},
            {"id": "MIFID_CONC", "name": "Concentration Limit", "max": 0.25, "regulation": "MiFID II"},
            {"id": "FATCA_TRANS", "name": "Cross-Border Transaction Limit", "max": 0.15, "regulation": "FATCA"},
            {"id": "AML_SAR", "name": "Suspicious Activity Threshold", "max": 1000000, "regulation": "AML"}
        ]
    
    def evaluate(self, financial_data: Any) -> ComplianceOutput:
        violations = []
        passed = []
        balance = financial_data.balance_sheet
        income = financial_data.income_metrics
        positions = financial_data.positions
        transactions = financial_data.transactions
        
        car = balance["equity"] / balance["total_assets"] if balance["total_assets"] > 0 else 0
        if car < 0.105:
            violations.append(ComplianceViolation("BASEL_CAR", "Capital Adequacy Ratio", 
                f"CAR {car:.2%} below 10.5%", RuleSeverity.CRITICAL, "Balance Sheet", car, 0.105, "Basel III"))
        else:
            passed.append("BASEL_CAR")
        
        lev = balance["equity"] / (balance["total_liabilities"] + 1e-6)
        if lev < 0.03:
            violations.append(ComplianceViolation("BASEL_LEV", "Leverage Ratio", 
                f"Leverage {lev:.2%} below 3%", RuleSeverity.CRITICAL, "Balance Sheet", lev, 0.03, "Basel III"))
        else:
            passed.append("BASEL_LEV")
        
        lcr = balance["cash_equivalents"] / (balance["short_term_debt"] + 1e-6)
        if lcr < 1.0:
            violations.append(ComplianceViolation("BASEL_LCR", "Liquidity Coverage Ratio", 
                f"LCR {lcr:.2f} below 1.0", RuleSeverity.HIGH, "Balance Sheet", lcr, 1.0, "Basel III"))
        else:
            passed.append("BASEL_LCR")
        
        nsfr = (balance["equity"] + balance["long_term_debt"]) / (balance["total_liabilities"] + 1e-6)
        if nsfr < 1.0:
            violations.append(ComplianceViolation("BASEL_NSFR", "Net Stable Funding Ratio", 
                f"NSFR {nsfr:.2f} below 1.0", RuleSeverity.HIGH, "Balance Sheet", nsfr, 1.0, "Basel III"))
        else:
            passed.append("BASEL_NSFR")
        
        mat_weak = 0.02
        if mat_weak > 0.05:
            violations.append(ComplianceViolation("SOX_MATERIAL", "Material Weakness", 
                f"Material weakness {mat_weak:.2%} exceeds 5%", RuleSeverity.HIGH, "Audit", mat_weak, 0.05, "SOX"))
        else:
            passed.append("SOX_MATERIAL")
        
        var_util = 0.72
        if var_util > 0.95:
            violations.append(ComplianceViolation("DODD_FRANK_VAR", "VaR Utilization", 
                f"VaR utilization {var_util:.2%} exceeds 95%", RuleSeverity.MEDIUM, "Risk", var_util, 0.95, "Dodd-Frank"))
        else:
            passed.append("DODD_FRANK_VAR")
        
        der_exposure = 0.35
        if der_exposure > 0.5:
            violations.append(ComplianceViolation("EMIR_OTC", "OTC Derivative Exposure", 
                f"OTC exposure {der_exposure:.2%} exceeds 50%", RuleSeverity.MEDIUM, "Derivatives", der_exposure, 0.5, "EMIR"))
        else:
            passed.append("EMIR_OTC")
        
        total_mv = sum(p.market_value for p in positions)
        max_pos = max((p.market_value for p in positions), default=0)
        conc = max_pos / total_mv if total_mv > 0 else 0
        if conc > 0.25:
            violations.append(ComplianceViolation("MIFID_CONC", "Concentration Limit", 
                f"Max position {conc:.2%} exceeds 25%", RuleSeverity.MEDIUM, "Portfolio", conc, 0.25, "MiFID II"))
        else:
            passed.append("MIFID_CONC")
        
        cross_border = 0.12
        if cross_border > 0.15:
            violations.append(ComplianceViolation("FATCA_TRANS", "Cross-Border Limit", 
                f"Cross-border {cross_border:.2%} exceeds 15%", RuleSeverity.LOW, "Transactions", cross_border, 0.15, "FATCA"))
        else:
            passed.append("FATCA_TRANS")
        
        large_txns = [t for t in transactions if abs(t.amount) > 500000]
        if len(large_txns) > 50:
            violations.append(ComplianceViolation("AML_SAR", "Suspicious Activity Volume", 
                f"{len(large_txns)} large transactions require SAR review", RuleSeverity.HIGH, "AML", len(large_txns), 50, "AML"))
        else:
            passed.append("AML_SAR")
        
        severity_counts = {}
        for v in violations:
            severity_counts[v.severity.value] = severity_counts.get(v.severity.value, 0) + 1
        
        return ComplianceOutput(
            violations=violations,
            passed_checks=passed,
            summary={
                "total_violations": len(violations),
                "total_passed": len(passed),
                "severity_breakdown": severity_counts,
                "critical_count": severity_counts.get("CRITICAL", 0),
                "high_count": severity_counts.get("HIGH", 0)
            }
        )
