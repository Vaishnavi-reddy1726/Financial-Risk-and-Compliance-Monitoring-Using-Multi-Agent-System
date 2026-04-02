from dataclasses import dataclass
from typing import Dict, List, Any
from datetime import datetime


@dataclass
class ExecutiveAlert:
    id: str
    severity: str
    title: str
    summary: str
    action_required: str
    deadline: str
    owner: str


@dataclass
class ExecutiveReport:
    report_id: str
    generated_at: datetime
    period: str
    executive_summary: str
    key_metrics: Dict[str, Any]
    alerts: List[ExecutiveAlert]
    risk_highlights: List[str]
    compliance_highlights: List[str]
    recommendations: List[str]
    formatted_report: str


class ExecutiveAlertAgent:
    def __init__(self):
        pass
    
    def generate_alerts(self, compliance_output: Any, risk_output: Any) -> List[ExecutiveAlert]:
        alerts = []
        for v in compliance_output.violations:
            if v.severity.value in ["CRITICAL", "HIGH"]:
                alerts.append(ExecutiveAlert(
                    id=f"ALT_{len(alerts)+1:04d}",
                    severity=v.severity.value,
                    title=f"Compliance: {v.rule_name}",
                    summary=v.description,
                    action_required=f"Remediate {v.regulation} violation within 30 days",
                    deadline=(datetime.now()).strftime("%Y-%m-%d"),
                    owner="Compliance Officer"
                ))
        
        for a in risk_output.assessments:
            if a.level == "HIGH":
                alerts.append(ExecutiveAlert(
                    id=f"ALT_{len(alerts)+1:04d}",
                    severity="HIGH",
                    title=f"Risk: {a.risk_type.value}",
                    summary=f"{a.risk_type.value} risk score {a.score:.2%}",
                    action_required=a.mitigation,
                    deadline=(datetime.now()).strftime("%Y-%m-%d"),
                    owner="CRO"
                ))
        
        if not alerts:
            alerts.append(ExecutiveAlert(
                id="ALT_0001",
                severity="INFO",
                title="No Critical Issues",
                summary="All systems within acceptable parameters",
                action_required="Continue monitoring",
                deadline="N/A",
                owner="Risk Management"
            ))
        
        return alerts
    
    def generate_report(self, financial_data: Any, compliance_output: Any, 
                        risk_output: Any, alerts: List[ExecutiveAlert]) -> ExecutiveReport:
        report_id = f"RPT_{datetime.now().strftime('%Y%m%d%H%M')}"
        period = f"Q{((datetime.now().month - 1) // 3) + 1} {datetime.now().year}"
        
        critical_count = compliance_output.summary.get("critical_count", 0)
        high_count = compliance_output.summary.get("high_count", 0)
        agg_risk = risk_output.aggregate_score
        
        exec_summary = f"""
FINANCIAL RISK & COMPLIANCE MONITORING REPORT
Period: {period}
Report ID: {report_id}

EXECUTIVE SUMMARY:
Aggregate risk score: {agg_risk:.2%}. 
Regulatory violations: {compliance_output.summary['total_violations']} total ({critical_count} critical, {high_count} high).
{'Immediate attention required for critical compliance breaches.' if critical_count > 0 else 'No critical compliance breaches.'}
{'Risk posture elevated - mitigation actions recommended.' if agg_risk > 0.5 else 'Risk posture within appetite.'}
"""
        
        key_metrics = {
            "aggregate_risk_score": agg_risk,
            "total_violations": compliance_output.summary["total_violations"],
            "passed_checks": compliance_output.summary["total_passed"],
            "total_assets": financial_data.balance_sheet["total_assets"],
            "equity": financial_data.balance_sheet["equity"],
            "var_95": financial_data.income_metrics["var_95"],
            "active_alerts": len([a for a in alerts if a.severity != "INFO"])
        }
        
        risk_highlights = [f"{a.risk_type.value}: {a.level} ({a.score:.2%})" for a in risk_output.assessments]
        compliance_highlights = [v.description for v in compliance_output.violations[:5]]
        if not compliance_highlights:
            compliance_highlights = ["All compliance checks passed"]
        
        formatted = self._format_report(
            report_id, period, exec_summary, key_metrics, alerts,
            risk_highlights, compliance_highlights, risk_output.recommendations
        )
        
        return ExecutiveReport(
            report_id=report_id,
            generated_at=datetime.now(),
            period=period,
            executive_summary=exec_summary.strip(),
            key_metrics=key_metrics,
            alerts=alerts,
            risk_highlights=risk_highlights,
            compliance_highlights=compliance_highlights,
            recommendations=risk_output.recommendations,
            formatted_report=formatted
        )
    
    def _format_report(self, rid: str, period: str, summary: str, metrics: Dict, 
                       alerts: List, risk_hl: List, comp_hl: List, recs: List) -> str:
        lines = [
            "=" * 80,
            "RISK AND COMPLIANCE REPORT",
            "=" * 80,
            f"Report ID: {rid} | Period: {period}",
            "",
            summary,
            "",
            "KEY METRICS:",
            *[f"  {k}: {v}" for k, v in metrics.items()],
            "",
            "EXECUTIVE ALERTS:",
        ]
        for a in alerts:
            lines.append(f"  [{a.severity}] {a.title}")
            lines.append(f"    {a.summary}")
            lines.append(f"    Action: {a.action_required}")
        lines.extend([
            "",
            "RISK HIGHLIGHTS:",
            *[f"  - {h}" for h in risk_hl],
            "",
            "COMPLIANCE HIGHLIGHTS:",
            *[f"  - {h}" for h in comp_hl],
            "",
            "RECOMMENDATIONS:",
            *[f"  {i+1}. {r}" for i, r in enumerate(recs)],
            "",
            "=" * 80
        ])
        return "\n".join(lines)
