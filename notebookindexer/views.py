from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from typing import Type
import types
import inspect


from .notebook_indexers.pipeline import Pipeline
from .notebook_indexers import repositories



class RepositoryMapper:
    repos = {
        #'Kaggle': repositories.KaggleRepository,
        'GitHub': repositories.GitHubRepository,
        }

    def __init__(self):
        pass

    def resolve(self, repo_name) -> Type[repositories.Repository]:
        if repo_name not in self.repos:
            raise ValueError(f'Unknown repository: {repo_name}')
        return self.repos[repo_name]


class StandardView(APIView):
    def post(self, request, *args, **kwargs):
        #print(request.data)
        print("You are inside notebook indexing pipeline ...")
        
       
        repo_mapper = RepositoryMapper()
        repos = list(repo_mapper.repos.keys())
        
        pipelines = [
        Pipeline(
            repo_mapper.resolve(repo),
            )
        for repo in repos]

        ############ Following 3 Lines working with the old Class Pipeline ############
        for p in pipelines:
            p.run()
        #pipelines[1].run()


        # for p in pipelines:
        #     # For Celery
        #     #p.run.delay(p.repo.name) 
        #     p.run(p.repo.name)
        
        return Response({'response' : "Success"}, status=status.HTTP_200_OK)