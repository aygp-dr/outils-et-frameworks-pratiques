"""
Cas pratiques pour la présentation
Scénarios réels anonymisés de décisions de Tech Lead
"""

import sys
sys.path.insert(0, '..')

from dataclasses import dataclass
from typing import List

@dataclass
class CaseStudyResult:
    scenario: str
    decision: str
    reasoning: str
    outcome: str

class CaseStudy1:
    """
    Cas: L'équipe veut réécrire en Rust un service Python critique
    """

    @staticmethod
    def scenario() -> str:
        return """
        Contexte:
        - Service de traitement de données en Python (2 ans d'âge)
        - Performance actuelle: 1000 req/s
        - L'équipe a découvert Rust et veut tout réécrire
        - Business ne voit pas de problème de perf actuellement

        Pression:
        - L'équipe est motivée et veut apprendre
        - Rust serait effectivement plus performant
        - Mais... 6 mois de dev pour un refactor complet
        """

    @staticmethod
    def decision_analysis() -> CaseStudyResult:
        return CaseStudyResult(
            scenario="Réécriture Python -> Rust",
            decision="REPORTER avec compromis",
            reasoning="""
            Analyse selon le Triangle de Décision:

            TECHNIQUE:
            - Dette technique: 0 (service stable)
            - Performance: +1 (gain potentiel mais pas nécessaire)
            - Maintenabilité: -1 (nouveau langage = moins d'experts)

            ÉQUIPE:
            - Motivation: +2 (très enthousiastes)
            - Compétences: +2 (développement personnel)
            - Charge cognitive: -1 (apprentissage intensif)

            BUSINESS:
            - Time to market: -2 (6 mois de retard)
            - Coût: -1 (temps de dev important)
            - Valeur client: 0 (pas d'impact visible)

            Score pondéré: Négatif sur le court terme
            """,
            outcome="""
            Décision finale: Compromis
            1. Créer un nouveau micro-service en Rust (pas réécrire)
            2. Choisir un composant non-critique pour expérimenter
            3. 20% du temps alloué à l'apprentissage Rust
            4. Évaluation dans 3 mois

            Résultat 6 mois plus tard:
            - L'équipe a acquis de l'expertise Rust
            - Un nouveau service performant en Rust
            - Le service Python continue de fonctionner
            - Business satisfait (pas de retard)
            """
        )


class CaseStudy2:
    """
    Cas: Le CTO veut livrer une feature majeure en 2 semaines
    """

    @staticmethod
    def scenario() -> str:
        return """
        Contexte:
        - Feature complexe: intégration d'un nouveau système de paiement
        - Estimation réaliste: 6-8 semaines
        - CTO promet 2 semaines au board
        - Équipe déjà en surcharge

        Pression:
        - "C'est stratégique pour la boîte"
        - "On peut couper des corners"
        - "L'équipe peut faire des heures sup"
        """

    @staticmethod
    def decision_analysis() -> CaseStudyResult:
        return CaseStudyResult(
            scenario="Deadline irréaliste du CTO",
            decision="NÉGOCIER avec données",
            reasoning="""
            Approche: Rendre les coûts visibles

            Préparer pour la discussion:
            1. Breakdown détaillé des tâches
            2. Vélocité historique de l'équipe
            3. Risques techniques identifiés
            4. Impact sur la dette technique
            5. Alternatives possibles
            """,
            outcome="""
            Actions prises:
            1. Réunion préparée avec le CTO (pas en public)
            2. Présentation des données objectives
            3. Proposition de MVP en 3 semaines
            4. Plan complet en 6 semaines

            Résultat:
            - CTO comprend les contraintes
            - MVP livré en 3.5 semaines
            - Version complète en 7 semaines
            - Qualité préservée
            - Équipe pas épuisée

            Leçon: Toujours quantifier, jamais accuser
            """
        )


class CaseStudy3:
    """
    Cas: Un développeur senior résiste au changement
    """

    @staticmethod
    def scenario() -> str:
        return """
        Contexte:
        - Dev senior (10 ans dans la boîte)
        - Refuse d'adopter les nouvelles pratiques (tests, CI/CD)
        - Dit "ça a toujours marché comme ça"
        - Influence négative sur les juniors

        Pression:
        - Difficile à remplacer (connaissance métier)
        - Politique interne
        - Équipe divisée
        """

    @staticmethod
    def decision_analysis() -> CaseStudyResult:
        return CaseStudyResult(
            scenario="Senior résistant au changement",
            decision="FEEDBACK OISC + Plan d'amélioration",
            reasoning="""
            Application du framework OISC:

            OBSERVATION:
            "J'ai observé que les 5 derniers déploiements de ton module
            ont nécessité des hotfixes dans les 24h"

            IMPACT:
            "Cela représente 15h de travail supplémentaire pour l'équipe
            et a causé 2 incidents clients"

            SUGGESTION:
            "Je propose qu'on ajoute des tests sur les chemins critiques.
            Commençons par les 3 fonctions les plus problématiques"

            SUPPORT:
            "Je peux organiser une session avec Marie qui a fait ça
            sur son module. On peut aussi allouer 2 jours la semaine
            prochaine pour démarrer ensemble"
            """,
            outcome="""
            Résultat après 2 mois:
            1. Premier 1-1 difficile mais factuel
            2. Résistance initiale puis ouverture
            3. Mentorat inversé: junior aide senior sur les tests
            4. Couverture de tests passée de 0% à 45%
            5. Incidents réduits de 80%

            Le senior est devenu un champion des tests
            (effet de propriété sur "sa" méthode)
            """
        )


def print_case_study(case_class):
    """Affiche un cas d'étude de manière formatée"""
    print(f"\n{'='*60}")
    print(f"CAS D'ÉTUDE: {case_class.__doc__.strip()}")
    print('='*60)

    print("\n📋 SCÉNARIO:")
    print(case_class.scenario())

    result = case_class.decision_analysis()

    print(f"\n🎯 DÉCISION: {result.decision}")
    print(f"\n💭 RAISONNEMENT:{result.reasoning}")
    print(f"\n✅ RÉSULTAT:{result.outcome}")


if __name__ == "__main__":
    print("ÉTUDES DE CAS - TECH LEAD EN 2026")
    print("Scénarios réels anonymisés")

    print_case_study(CaseStudy1)
    print_case_study(CaseStudy2)
    print_case_study(CaseStudy3)
