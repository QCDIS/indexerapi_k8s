from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

#from .pipeline import index_all_research_infrastructures
#from .web_indexers.pipeline import index_all_research_infrastructures


from .api_indexers.pipeline import indexing_pipeline
class StandardView(APIView):
    def post(self, request, *args, **kwargs):
        #print(request.data)
        print("You are inside api indexing pipeline ...")
        indexing_pipeline()
        # For Celery
        #indexing_pipeline.delay()
        
        
        #index_all_research_infrastructures(reindex=False)
        # do processing

        return Response({'response' : "Success"}, status=status.HTTP_200_OK)