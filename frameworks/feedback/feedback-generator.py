"""
Générateur de feedback structuré pour Tech Leads
Basé sur le modèle OISC (Observation, Impact, Suggestion, Support)
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class FeedbackTemplate:
    observation: str
    impact: str
    suggestion: str
    support: str
    context: Optional[str] = None
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

    def generate(self) -> str:
        """Génère le feedback formaté"""
        feedback = []

        if self.context:
            feedback.append(f"Contexte: {self.context}\n")

        feedback.append(f"Observation:")
        feedback.append(f"{self.observation}\n")

        feedback.append(f"Impact:")
        feedback.append(f"{self.impact}\n")

        feedback.append(f"Suggestion:")
        feedback.append(f"{self.suggestion}\n")

        feedback.append(f"Support disponible:")
        feedback.append(f"{self.support}")

        return "\n".join(feedback)

class FeedbackExamples:
    """Exemples de feedback pour différentes situations"""

    @staticmethod
    def code_quality_issue():
        return FeedbackTemplate(
            context="Sprint review du module d'authentification",
            observation="J'ai remarqué que le module auth contient 5 fonctions "
                       "de plus de 100 lignes, avec une complexité cyclomatique > 15",
            impact="Cela rend le code difficile à maintenir et à tester. "
                  "Le dernier bug a pris 3h à débugger à cause de cette complexité",
            suggestion="Commençons par extraire les validations dans des fonctions "
                      "séparées. Je peux te montrer des exemples de notre codebase "
                      "qui utilisent le pattern Strategy pour ce type de logique",
            support="Je peux faire une session de pair programming pour démarrer "
                   "le refactoring. On peut aussi ajouter des métriques de complexité "
                   "dans la CI pour suivre les progrès"
        )

    @staticmethod
    def communication_improvement():
        return FeedbackTemplate(
            context="Stand-up meetings des 2 dernières semaines",
            observation="Tu mentionnes souvent que tu es 'bloqué' sans préciser "
                       "par quoi ni demander d'aide",
            impact="L'équipe ne peut pas t'aider efficacement, et les blocages "
                  "durent plus longtemps qu'nécessaire. Hier, on a découvert "
                  "que tu étais bloqué depuis 2 jours sur un problème que Marie "
                  "avait déjà résolu",
            suggestion="Quand tu es bloqué, précise : 1) sur quoi exactement, "
                      "2) ce que tu as déjà essayé, 3) de quel type d'aide tu as besoin. "
                      "Exemple: 'Je suis bloqué sur la config OAuth, j'ai essayé X et Y, "
                      "quelqu'un a déjà fait ça ?'",
            support="On peut créer un canal Slack #tech-help pour les questions rapides. "
                   "Je suis aussi dispo 15min chaque matin après le stand-up pour "
                   "débloquer les situations urgentes"
        )

    @staticmethod
    def positive_reinforcement():
        return FeedbackTemplate(
            context="Incident de production résolu la semaine dernière",
            observation="Tu as géré l'incident de prod avec beaucoup de calme : "
                       "diagnostique méthodique, communication claire avec les stakeholders, "
                       "et une post-mortem détaillée",
            impact="L'incident a été résolu en 45min au lieu des 2-3h habituelles. "
                  "Les équipes business ont apprécié la transparence. La post-mortem "
                  "a identifié 3 améliorations qu'on peut implémenter",
            suggestion="Continue ce niveau de rigueur ! Ton approche pourrait servir "
                      "de modèle. Serais-tu intéressé de documenter ta méthode pour "
                      "l'équipe ou de mentorer quelqu'un sur la gestion d'incidents ?",
            support="Je peux t'aider à créer un template de runbook basé sur ton approche. "
                   "On pourrait aussi te donner la responsabilité d'améliorer notre "
                   "processus de gestion d'incidents si ça t'intéresse"
        )

# Exemples d'utilisation
if __name__ == "__main__":
    print("=== Exemple 1: Qualité de code ===")
    print(FeedbackExamples.code_quality_issue().generate())
    print("\n" + "="*50 + "\n")

    print("=== Exemple 2: Communication ===")
    print(FeedbackExamples.communication_improvement().generate())
    print("\n" + "="*50 + "\n")

    print("=== Exemple 3: Feedback positif ===")
    print(FeedbackExamples.positive_reinforcement().generate())
