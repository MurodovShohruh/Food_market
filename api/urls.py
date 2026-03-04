from api.spectacular.urls import urlpatterns as doc_urls
from foods_menu.urls import urlpatterns as foods_menu_urls

app_name = 'api'

urlpatterns = []

urlpatterns += doc_urls
urlpatterns += foods_menu_urls