from agents.financial_data_agent import FinancialDataAgent, FinancialDataOutput
from agents.compliance_rule_agent import ComplianceRuleAgent, ComplianceOutput
from agents.risk_reasoning_agent import RiskReasoningAgent, RiskReasoningOutput
from agents.executive_alert_agent import ExecutiveAlertAgent, ExecutiveReport, ExecutiveAlert
from dataclasses import dataclass
from typing import Any


@dataclass
class OrchestrationResult:
    financial_data: FinancialDataOutput
    compliance_output: ComplianceOutput
    risk_output: RiskReasoningOutput
    report: ExecutiveReport
    alerts: list


class Orchestrator:
    def __init__(self, seed: int = 42):
        self.financial_agent = FinancialDataAgent(seed=seed)
        self.compliance_agent = ComplianceRuleAgent()
        self.risk_agent = RiskReasoningAgent()
        self.alert_agent = ExecutiveAlertAgent()
    
    def run(self) -> OrchestrationResult:
        financial_data = self.financial_agent.collect()
        compliance_output = self.compliance_agent.evaluate(financial_data)
        risk_output = self.risk_agent.analyze(financial_data, compliance_output)
        alerts = self.alert_agent.generate_alerts(compliance_output, risk_output)
        report = self.alert_agent.generate_report(financial_data, compliance_output, risk_output, alerts)
        return OrchestrationResult(
            financial_data=financial_data,
            compliance_output=compliance_output,
            risk_output=risk_output,
            report=report,
            alerts=alerts
        )
