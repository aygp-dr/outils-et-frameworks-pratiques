"""
Architecture Decision Record (ADR) Generator
Aide à documenter les décisions architecturales importantes
"""

from dataclasses import dataclass, field
from typing import List, Optional
from datetime import date
from enum import Enum

class ADRStatus(Enum):
    PROPOSED = "Proposé"
    ACCEPTED = "Accepté"
    DEPRECATED = "Déprécié"
    SUPERSEDED = "Remplacé"

@dataclass
class Alternative:
    name: str
    pros: List[str]
    cons: List[str]

@dataclass
class ADR:
    title: str
    context: str
    decision: str
    consequences: List[str]
    alternatives: List[Alternative] = field(default_factory=list)
    status: ADRStatus = ADRStatus.PROPOSED
    date: date = field(default_factory=date.today)
    supersedes: Optional[int] = None
    number: Optional[int] = None

    def generate_markdown(self) -> str:
        """Génère le document ADR en Markdown"""
        lines = []

        # En-tête
        lines.append(f"# ADR-{self.number:04d}: {self.title}")
        lines.append(f"\n**Date**: {self.date.strftime('%Y-%m-%d')}")
        lines.append(f"**Statut**: {self.status.value}")

        if self.supersedes:
            lines.append(f"**Remplace**: ADR-{self.supersedes:04d}")

        # Contexte
        lines.append("\n## Contexte\n")
        lines.append(self.context)

        # Alternatives considérées
        if self.alternatives:
            lines.append("\n## Alternatives Considérées\n")
            for i, alt in enumerate(self.alternatives, 1):
                lines.append(f"\n### Alternative {i}: {alt.name}\n")
                lines.append("**Avantages:**")
                for pro in alt.pros:
                    lines.append(f"- {pro}")
                lines.append("\n**Inconvénients:**")
                for con in alt.cons:
                    lines.append(f"- {con}")

        # Décision
        lines.append("\n## Décision\n")
        lines.append(self.decision)

        # Conséquences
        lines.append("\n## Conséquences\n")
        for consequence in self.consequences:
            lines.append(f"- {consequence}")

        return "\n".join(lines)

    def generate_org(self) -> str:
        """Génère le document ADR en Org-mode"""
        lines = []

        # En-tête
        lines.append(f"* ADR-{self.number:04d}: {self.title}")
        lines.append(f":PROPERTIES:")
        lines.append(f":DATE: {self.date.strftime('%Y-%m-%d')}")
        lines.append(f":STATUS: {self.status.value}")
        if self.supersedes:
            lines.append(f":SUPERSEDES: ADR-{self.supersedes:04d}")
        lines.append(f":END:\n")

        # Contexte
        lines.append("** Contexte\n")
        lines.append(self.context)

        # Alternatives considérées
        if self.alternatives:
            lines.append("\n** Alternatives Considérées\n")
            for i, alt in enumerate(self.alternatives, 1):
                lines.append(f"\n*** Alternative {i}: {alt.name}\n")
                lines.append("*Avantages:*")
                for pro in alt.pros:
                    lines.append(f"- {pro}")
                lines.append("\n*Inconvénients:*")
                for con in alt.cons:
                    lines.append(f"- {con}")

        # Décision
        lines.append("\n** Décision\n")
        lines.append(self.decision)

        # Conséquences
        lines.append("\n** Conséquences\n")
        for consequence in self.consequences:
            lines.append(f"- {consequence}")

        return "\n".join(lines)

class ADRExamples:
    """Exemples d'ADR pour différents cas"""

    @staticmethod
    def microservices_vs_monolith():
        return ADR(
            number=1,
            title="Architecture Microservices pour le nouveau module de paiement",
            context="""
Notre plateforme e-commerce actuelle est un monolithe Rails qui commence à montrer
des limites:
- Temps de déploiement: 45 minutes
- Incidents en cascade: un bug dans la recherche affecte le checkout
- Scalabilité: impossible de scaler indépendamment les composants
- Équipe: 15 développeurs qui se marchent sur les pieds

Le nouveau module de paiement doit:
- Supporter 10x le volume actuel (Black Friday)
- Intégrer 5 nouveaux providers de paiement
- Être maintenu par une équipe dédiée de 4 personnes
- Respecter PCI-DSS niveau 1
""",
            alternatives=[
                Alternative(
                    name="Continuer dans le monolithe",
                    pros=[
                        "Pas de changement d'architecture",
                        "Réutilisation du code existant",
                        "Pas de complexité distribuée"
                    ],
                    cons=[
                        "Scaling impossible indépendamment",
                        "Couplage fort avec le reste de l'app",
                        "Déploiements risqués et lents",
                        "Isolation PCI-DSS difficile"
                    ]
                ),
                Alternative(
                    name="Microservice autonome",
                    pros=[
                        "Scalabilité indépendante",
                        "Stack technique adaptée (Go pour la perf)",
                        "Isolation sécurité PCI-DSS",
                        "Équipe autonome"
                    ],
                    cons=[
                        "Complexité opérationnelle accrue",
                        "Nécessite expertise DevOps",
                        "Transactions distribuées",
                        "Latence réseau"
                    ]
                )
            ],
            decision="""
Nous créons un microservice autonome pour les paiements, avec:

1. *Stack technique*: Go + PostgreSQL
2. *Communication*: API REST + événements async (Kafka)
3. *Déploiement*: Kubernetes avec auto-scaling
4. *Isolation*: VPC séparé pour PCI-DSS

Compromis acceptés:
- Investissement initial 2-3 mois
- Formation équipe sur Go et K8s
- Complexité monitoring distribuée
""",
            consequences=[
                "Équipe paiement peut déployer 3x par jour sans impacter le monolithe",
                "Scalabilité horizontale: de 2 à 20 pods selon le trafic",
                "Certification PCI-DSS simplifiée (périmètre réduit)",
                "Besoin d'embaucher 1 SRE pour gérer K8s",
                "Mise en place observabilité distribuée (Jaeger, Prometheus)",
                "Latence +50ms sur checkout (acceptable selon Product)"
            ],
            status=ADRStatus.ACCEPTED
        )

# Génération du document
if __name__ == "__main__":
    adr = ADRExamples.microservices_vs_monolith()
    print("=== Format Markdown ===\n")
    print(adr.generate_markdown())
    print("\n\n=== Format Org-mode ===\n")
    print(adr.generate_org())
