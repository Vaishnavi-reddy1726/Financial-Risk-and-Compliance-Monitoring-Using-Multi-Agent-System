import sys
sys.path.insert(0, '.')

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from orchestrator import Orchestrator
from visualizations import (
    plot_agent_architecture,
    plot_risk_matrix,
    plot_compliance_status,
    plot_transaction_flow,
    plot_portfolio_heatmap,
    plot_scenario_analysis,
    plot_data_flow_diagram
)

result = Orchestrator(seed=42).run()
plot_agent_architecture()
plt.savefig('fig1_architecture.png', dpi=100, bbox_inches='tight')
plt.close()
plot_data_flow_diagram()
plt.savefig('fig2_data_flow.png', dpi=100, bbox_inches='tight')
plt.close()
plot_risk_matrix(result.risk_output)
plt.savefig('fig3_risk_matrix.png', dpi=100, bbox_inches='tight')
plt.close()
plot_compliance_status(result.compliance_output)
plt.savefig('fig4_compliance.png', dpi=100, bbox_inches='tight')
plt.close()
plot_transaction_flow(result.financial_data)
plt.savefig('fig5_transactions.png', dpi=100, bbox_inches='tight')
plt.close()
plot_portfolio_heatmap(result.financial_data)
plt.savefig('fig6_heatmap.png', dpi=100, bbox_inches='tight')
plt.close()
plot_scenario_analysis(result.risk_output)
plt.savefig('fig7_scenario.png', dpi=100, bbox_inches='tight')
plt.close()
print(result.report.formatted_report)
