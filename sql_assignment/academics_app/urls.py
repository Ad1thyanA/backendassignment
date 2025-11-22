from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, SemesterViewSet, SubjectViewSet, TechSkillViewSet

router = DefaultRouter()
router.register('courses', CourseViewSet, basename='course')
router.register('semesters', SemesterViewSet, basename='semester')
router.register('subjects', SubjectViewSet, basename='subject')
router.register('techskills', TechSkillViewSet, basename='techskill')

urlpatterns = router.urls
