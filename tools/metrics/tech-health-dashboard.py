"""
Dashboard de santé technique pour Tech Leads
Agrège les métriques importantes en un seul endroit
"""

from dataclasses import dataclass
from typing import Dict, List
from enum import Enum

class HealthStatus(Enum):
    HEALTHY = "Sain"
    WARNING = "Attention"
    CRITICAL = "Critique"

@dataclass
class Metric:
    name: str
    value: float
    threshold_warning: float
    threshold_critical: float
    unit: str = ""

    @property
    def status(self) -> HealthStatus:
        if self.value >= self.threshold_critical:
            return HealthStatus.CRITICAL
        elif self.value >= self.threshold_warning:
            return HealthStatus.WARNING
        return HealthStatus.HEALTHY

class TechHealthDashboard:
    """Tableau de bord de santé technique"""

    def __init__(self):
        self.metrics: Dict[str, List[Metric]] = {
            "Code": [],
            "Équipe": [],
            "Delivery": []
        }

    def add_code_metrics(self):
        """Métriques de qualité de code"""
        self.metrics["Code"] = [
            Metric("Dette Technique", 15, 20, 30, "jours"),
            Metric("Couverture Tests", 75, 70, 60, "%"),
            Metric("Complexité Cyclomatique", 8, 10, 15, "avg"),
            Metric("Code Duplication", 3, 5, 10, "%"),
        ]

    def add_team_metrics(self):
        """Métriques d'équipe"""
        self.metrics["Équipe"] = [
            Metric("Turnover", 5, 10, 20, "%/an"),
            Metric("Satisfaction", 7, 6, 5, "/10"),
            Metric("Temps Formation", 4, 3, 2, "h/semaine"),
            Metric("Interruptions/jour", 8, 12, 20, "count"),
        ]

    def add_delivery_metrics(self):
        """Métriques de livraison"""
        self.metrics["Delivery"] = [
            Metric("Lead Time", 5, 10, 15, "jours"),
            Metric("Deployment Frequency", 3, 2, 1, "/semaine"),
            Metric("Change Failure Rate", 10, 15, 25, "%"),
            Metric("MTTR", 2, 4, 8, "heures"),
        ]

    def generate_report(self) -> str:
        """Génère un rapport de santé"""
        lines = ["# Tableau de Bord Santé Technique\n"]

        status_icons = {
            HealthStatus.HEALTHY: "[SAIN]",
            HealthStatus.WARNING: "[ATTENTION]",
            HealthStatus.CRITICAL: "[CRITIQUE]"
        }

        for category, metrics in self.metrics.items():
            lines.append(f"## {category}\n")

            for metric in metrics:
                status_icon = status_icons[metric.status]
                lines.append(
                    f"{status_icon} **{metric.name}**: "
                    f"{metric.value}{metric.unit} "
                    f"(warning: {metric.threshold_warning}, "
                    f"critical: {metric.threshold_critical})"
                )

            lines.append("")

        # Résumé
        all_metrics = [m for metrics in self.metrics.values() for m in metrics]
        critical = sum(1 for m in all_metrics if m.status == HealthStatus.CRITICAL)
        warning = sum(1 for m in all_metrics if m.status == HealthStatus.WARNING)

        lines.append("## Résumé\n")
        lines.append(f"- Métriques critiques: {critical}")
        lines.append(f"- Métriques en alerte: {warning}")
        lines.append(f"- Métriques saines: {len(all_metrics) - critical - warning}")

        return "\n".join(lines)

# Exemple d'utilisation
if __name__ == "__main__":
    dashboard = TechHealthDashboard()
    dashboard.add_code_metrics()
    dashboard.add_team_metrics()
    dashboard.add_delivery_metrics()

    print(dashboard.generate_report())
