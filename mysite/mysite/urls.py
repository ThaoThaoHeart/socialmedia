from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from users import views as user_views

urlpatterns = [
    path('', user_views.home_redirect, name='home'),
    path('admin/', admin.site.urls),
	path('users/', include('users.urls')),
	path('posts/', include('posts.urls')),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
