"""
Framework de décision pour Tech Leads
Évalue les décisions selon trois axes : Technique, Équipe, Business
"""

from dataclasses import dataclass
from typing import Dict, List
from enum import Enum

class ImpactCategory(Enum):
    TECHNICAL = "technical"
    TEAM = "team"
    BUSINESS = "business"

@dataclass
class DecisionCriteria:
    name: str
    category: ImpactCategory
    weight: float = 1.0

@dataclass
class DecisionScore:
    criteria: DecisionCriteria
    score: int  # -2 (très négatif) à +2 (très positif)
    justification: str

class TechLeadDecisionFramework:
    """Framework pour évaluer les décisions techniques"""

    def __init__(self):
        self.criteria = self._init_criteria()

    def _init_criteria(self) -> List[DecisionCriteria]:
        return [
            # Critères techniques
            DecisionCriteria("Dette Technique", ImpactCategory.TECHNICAL, 1.5),
            DecisionCriteria("Maintenabilité", ImpactCategory.TECHNICAL, 1.3),
            DecisionCriteria("Performance", ImpactCategory.TECHNICAL, 1.0),

            # Critères équipe
            DecisionCriteria("Charge Cognitive", ImpactCategory.TEAM, 1.4),
            DecisionCriteria("Motivation", ImpactCategory.TEAM, 1.2),
            DecisionCriteria("Développement Compétences", ImpactCategory.TEAM, 1.1),

            # Critères business
            DecisionCriteria("Time to Market", ImpactCategory.BUSINESS, 1.3),
            DecisionCriteria("Coût", ImpactCategory.BUSINESS, 1.2),
            DecisionCriteria("Valeur Client", ImpactCategory.BUSINESS, 1.5),
        ]

    def evaluate_decision(self, scores: List[DecisionScore]) -> Dict:
        """Évalue une décision basée sur les scores fournis"""

        total_weighted_score = 0
        max_possible_score = 0
        category_scores = {cat: 0 for cat in ImpactCategory}

        for score in scores:
            weighted = score.score * score.criteria.weight
            total_weighted_score += weighted
            max_possible_score += 2 * score.criteria.weight
            category_scores[score.criteria.category] += weighted

        normalized_score = (total_weighted_score / max_possible_score) * 100

        return {
            "total_score": total_weighted_score,
            "normalized_score": normalized_score,
            "recommendation": "APPROUVER" if normalized_score > 0 else "REJETER/REPORTER",
            "category_breakdown": category_scores,
            "details": [
                {
                    "criteria": s.criteria.name,
                    "score": s.score,
                    "justification": s.justification
                }
                for s in scores
            ]
        }

# Exemple d'utilisation
if __name__ == "__main__":
    framework = TechLeadDecisionFramework()

    # Exemple : Décision de refactorer un module critique
    decision_scores = [
        DecisionScore(
            framework.criteria[0],  # Dette Technique
            score=2,
            justification="Réduira significativement la dette existante"
        ),
        DecisionScore(
            framework.criteria[3],  # Charge Cognitive
            score=-1,
            justification="Court terme : apprentissage nécessaire"
        ),
        DecisionScore(
            framework.criteria[6],  # Time to Market
            score=-1,
            justification="Retardera la feature suivante de 2 semaines"
        ),
    ]

    result = framework.evaluate_decision(decision_scores)
    print(f"Décision: {result['recommendation']}")
    print(f"Score normalisé: {result['normalized_score']:.1f}%")
