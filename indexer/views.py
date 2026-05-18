from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

#from .pipeline import index_all_research_infrastructures
from .web_indexers.pipeline import index_all_research_infrastructures

class StandardView(APIView):
    def post(self, request, *args, **kwargs):
        #print(request.data)
        print("You are just before Celery ...")
        # For Celery
        #index_all_research_infrastructures.delay(reindex=False)
        index_all_research_infrastructures(reindex=False)

        # do processing

        return Response({'response' : "Success"}, status=status.HTTP_200_OK)