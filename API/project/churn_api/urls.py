from django.urls import path
from .views import predict_churn, health_check, model_info, test_page, result_page, dashboard_page

urlpatterns = [
    path("predict/", predict_churn, name="predict-churn"),
    path("health/", health_check, name="health-check"),
    path("model-info/", model_info, name="model-info"),
    path("test/", test_page, name="test-page"),
    path("result/", result_page, name="result-page"),
    path("dashboard/", dashboard_page, name="dashboard-page"),
]
