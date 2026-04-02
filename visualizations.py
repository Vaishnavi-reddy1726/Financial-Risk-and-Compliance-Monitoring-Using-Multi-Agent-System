import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from typing import Any


def plot_agent_architecture():
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    boxes = [
        (5, 8.5, 2, 0.8, "ORCHESTRATOR", "#1a237e"),
        (2, 5.5, 2, 1, "Financial Data", "#283593"),
        (4, 5.5, 2, 1, "Compliance Rule", "#3949ab"),
        (6, 5.5, 2, 1, "Risk Reasoning", "#5c6bc0"),
        (8, 5.5, 2, 1, "Executive Alert", "#7986cb"),
        (5, 2.5, 4, 1, "Risk & Compliance Report", "#2e7d32")
    ]
    for x, y, w, h, label, color in boxes:
        rect = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.02", 
                                       facecolor=color, edgecolor='white', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, label, ha='center', va='center', fontsize=10, color='white', weight='bold')
    arrows = [
        (5, 8.1, 2, 6), (5, 8.1, 4, 6), (5, 8.1, 6, 6), (5, 8.1, 8, 6),
        (2, 5, 5, 3), (4, 5, 5, 3), (6, 5, 5, 3), (8, 5, 5, 3)
    ]
    for x1, y1, x2, y2 in arrows:
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    ax.set_title("Multi-Agent System Architecture\nFinancial Risk & Compliance Monitoring", fontsize=14, weight='bold')
    plt.tight_layout()
    return fig


def plot_risk_matrix(risk_output: Any):
    fig, ax = plt.subplots(figsize=(10, 6))
    risk_types = [a.risk_type.value for a in risk_output.assessments]
    scores = [a.score for a in risk_output.assessments]
    colors = ['#2e7d32' if s < 0.33 else '#ff9800' if s < 0.66 else '#c62828' for s in scores]
    bars = ax.barh(risk_types, scores, color=colors)
    ax.set_xlim(0, 1)
    ax.set_xlabel('Risk Score')
    ax.set_title('Risk Assessment by Category')
    ax.axvline(x=0.33, color='gray', linestyle='--', alpha=0.5)
    ax.axvline(x=0.66, color='gray', linestyle='--', alpha=0.5)
    ax.legend(handles=[mpatches.Patch(color='#2e7d32', label='LOW'), 
               mpatches.Patch(color='#ff9800', label='MEDIUM'),
               mpatches.Patch(color='#c62828', label='HIGH')], loc='lower right')
    plt.tight_layout()
    return fig


def plot_compliance_status(compliance_output: Any):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    passed = compliance_output.summary['total_passed']
    violations = compliance_output.summary['total_violations']
    ax1.pie([passed, violations], labels=['Passed', 'Violations'], autopct='%1.1f%%', 
            colors=['#2e7d32', '#c62828'], explode=(0, 0.05), startangle=90)
    ax1.set_title('Compliance Check Results')
    if compliance_output.summary.get('severity_breakdown'):
        sev = compliance_output.summary['severity_breakdown']
        ax2.bar(sev.keys(), sev.values(), color=['#c62828', '#ff9800', '#ffc107', '#8bc34a', '#9e9e9e'][:len(sev)])
        ax2.set_title('Violations by Severity')
    plt.tight_layout()
    return fig


def plot_transaction_flow(financial_data: Any):
    df = financial_data.raw_data
    df['date'] = pd.to_datetime(df['timestamp']).dt.date
    daily = df.groupby('date').agg({'amount': ['sum', 'count']}).reset_index()
    daily.columns = ['date', 'volume', 'count']
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    ax1.plot(range(len(daily)), daily['volume'].values, color='#1565c0', linewidth=2)
    ax1.fill_between(range(len(daily)), daily['volume'].values, alpha=0.3)
    ax1.set_title('Daily Transaction Volume')
    ax1.set_ylabel('Volume (USD)')
    cats = df.groupby('category')['amount'].sum()
    ax2.bar(cats.index, cats.values, color=plt.cm.Blues(np.linspace(0.4, 1, len(cats))))
    ax2.set_title('Transaction Volume by Category')
    plt.tight_layout()
    return fig


def plot_portfolio_heatmap(financial_data: Any):
    corr = financial_data.market_data.get('correlation_matrix', pd.DataFrame())
    if corr.empty:
        return plt.figure(figsize=(6, 5))
    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(corr.values, cmap='RdYlGn_r', vmin=0, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.index)))
    ax.set_xticklabels(corr.columns)
    ax.set_yticklabels(corr.index)
    for i in range(len(corr.index)):
        for j in range(len(corr.columns)):
            ax.text(j, i, f'{corr.values[i, j]:.2f}', ha='center', va='center', color='black', fontsize=10)
    plt.colorbar(im, ax=ax, label='Correlation')
    ax.set_title('Risk Factor Correlation Matrix')
    plt.tight_layout()
    return fig


def plot_scenario_analysis(risk_output: Any):
    fig, ax = plt.subplots(figsize=(10, 5))
    scenarios = list(risk_output.scenario_analysis.keys())
    values = list(risk_output.scenario_analysis.values())
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(scenarios)))[::-1]
    bars = ax.bar(scenarios, values, color=colors)
    ax.set_ylabel('Portfolio Value Multiplier')
    ax.set_title('Stress Test Scenario Analysis')
    ax.set_ylim(0, 1.2)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    return fig


def plot_data_flow_diagram():
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6)
    ax.axis('off')
    flow = [
        (1, 3, "Raw Data", "#e3f2fd"),
        (4, 3, "Financial\nData Agent", "#1565c0"),
        (7, 3, "Compliance\nRule Agent", "#0d47a1"),
        (10, 3, "Risk\nReasoning Agent", "#01579b"),
        (13, 3, "Executive\nAlert Agent", "#004d40")
    ]
    for x, y, label, color in flow:
        rect = mpatches.FancyBboxPatch((x-0.8, y-0.5), 1.6, 1, boxstyle="round,pad=0.05",
                                       facecolor=color, edgecolor='black', linewidth=1)
        ax.add_patch(rect)
        ax.text(x, y, label, ha='center', va='center', fontsize=8, weight='bold')
    for i in range(4):
        ax.annotate('', xy=(flow[i+1][0]-0.9, 3), xytext=(flow[i][0]+0.9, 3),
                    arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    ax.text(7, 0.5, "Regulatory Risk Detection Pipeline", ha='center', fontsize=12, weight='bold')
    plt.tight_layout()
    return fig
