from django.urls import path
from .views import landing_view

urlpatterns=[
path("",landing_view.as_view(),name="landing_view")

]