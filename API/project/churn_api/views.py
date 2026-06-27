import os
import json
import joblib
import numpy as np
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.normpath(os.path.join(BASE_DIR, '..', 'models'))

model = joblib.load(os.path.join(MODELS_DIR, 'logistic_model.pkl'))
scaler = joblib.load(os.path.join(MODELS_DIR, 'scaler.pkl'))
feature_names = joblib.load(os.path.join(MODELS_DIR, 'feature_names.pkl'))


@csrf_exempt
@require_http_methods(["POST"])
def predict_churn(request):
    try:
        data = json.loads(request.body)

        features = np.array([[
            float(data["gender"]),
            float(data["SeniorCitizen"]),
            float(data["Partner"]),
            float(data["Dependents"]),
            float(data["tenure"]),
            float(data["MonthlyCharges"]),
            float(data["TotalCharges"]),
            float(data["InternetService_Fiber_optic"]),
            float(data["InternetService_No"]),
            float(data["Contract_One_year"]),
            float(data["Contract_Two_year"]),
        ]])

        features_scaled = scaler.transform(features)
        prediction = int(model.predict(features_scaled)[0])
        probability = float(model.predict_proba(features_scaled)[0][1])

        if probability > 0.7:
            risk_level = "Élevé"
            recommendation = "Contacter immédiatement le client pour proposer une offre de rétention."
        elif probability > 0.4:
            risk_level = "Modéré"
            recommendation = "Proposer une réduction ou un upgrade de service."
        else:
            risk_level = "Faible"
            recommendation = "Client fidèle - maintenir la qualité de service."

        return JsonResponse({
            "churn": bool(prediction),
            "churn_label": "Oui" if prediction else "Non",
            "probability": round(probability, 4),
            "risk_level": risk_level,
            "recommendation": recommendation,
        })
    except Exception as e:
        return JsonResponse(
            {"error": str(e)},
            status=400
        )


def health_check(request):
    return JsonResponse({"status": "healthy"})


def model_info(request):
    coeffs = model.coef_[0].tolist()
    odds_ratios = np.exp(model.coef_[0]).tolist()
    return JsonResponse({
        "model_type": "LogisticRegression",
        "features": feature_names,
        "coefficients": [round(c, 4) for c in coeffs],
        "odds_ratios": [round(o, 4) for o in odds_ratios],
        "accuracy": 0.8069,
        "f1_score": 0.5970,
    })


def test_page(request):
    return render(request, 'test.html')


def result_page(request):
    return render(request, 'result.html')


def dashboard_page(request):
    return render(request, 'dashboard.html')
