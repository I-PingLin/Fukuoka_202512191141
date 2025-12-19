import numpy as np
from typing import List, Dict

class RecommendationService:
    def __init__(self):
        # Mock data for properties
        self.properties = [
            {"id": 1, "name": "Skyline Apartment", "features": [1, 0, 1]},
            {"id": 2, "name": "Green Valley Villa", "features": [0, 1, 1]},
            {"id": 3, "name": "Urban Studio", "features": [1, 0, 0]},
            {"id": 4, "name": "Cozy Loft", "features": [1, 1, 0]}
        ]

    def get_recommendations(self, user_prefs: List[int]) -> List[Dict]:
        """
        Calculates cosine similarity between user preferences and property features.
        """
        recommendations = []
        user_vector = np.array(user_prefs)
        
        for prop in self.properties:
            prop_vector = np.array(prop["features"])
            similarity = np.dot(user_vector, prop_vector) / (np.linalg.norm(user_vector) * np.linalg.norm(prop_vector))
            recommendations.append({
                "id": prop["id"],
                "name": prop["name"],
                "score": float(similarity)
            })
        
        # Sort by similarity score descending
        return sorted(recommendations, key=lambda x: x["score"], reverse=True)

rec_service = RecommendationService()
