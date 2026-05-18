from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from typing import Type
import types



from .dataset_indexers.pipeline import Pipeline
from .dataset_indexers.repositories.common import Repository

from .dataset_indexers import repositories
import inspect




class RepositoryMapper:
    def __init__(self):
        self._discover()

    def _discover(self):
        self.repos = {}
        for _, m in inspect.getmembers(repositories):
            if isinstance(m, types.ModuleType):
                for _, c in inspect.getmembers(m):
                    if (inspect.isclass(c)
                            and issubclass(c, Repository)
                            and (c is not Repository)):
                        self.repos[c.name] = c

    def resolve(self, repo_name) -> Type[Repository]:
        if repo_name not in self.repos:
            raise ValueError(f'Unknown repository: {repo_name}')
        return self.repos[repo_name]



class StandardView(APIView):
    def post(self, request, *args, **kwargs):
        #print(request.data)
        print("You are inside dataset indexing pipeline ...")
        repo_mapper = RepositoryMapper()
        #if not repos:
        repos = list(repo_mapper.repos.keys())

        print("Printing the repo list", repos)
        # ORIGINAL PIPELINE:

        # pipelines = [
        #     Pipeline(
        #         repo_mapper.resolve(repo),
        #         reindex=True,
        #         keep_files=True,
        # )
        # for repo in repos if repo not in {"DiSSCo", "LifeWatch", "ICOS", "SIOS, SeaDataNet CDI"}
        # ]
        # # Dissco and lifewatch are bad
        # for p in pipelines:
        #     # For celery
        #     #Pipeline.run.delay(p.to_dict())
        #     Pipeline.run(p.to_dict())

        # DONE
        
        
        ###################################################### IGNORE ######################################################
        listTemp = ['DiSSCo', 'IAGOS', 'ICOS', 'LifeWatch', 'SeaDataNet CDI', 'SeaDataNet EDMED', 'SIOS', 'SeaDataNet VOC']
        pipe = Pipeline(
            repo_mapper.resolve(listTemp[7]),
            reindex=True,
            keep_files=True,
            )
        Pipeline.run(pipe.to_dict())
        ###################################################### IGNORE ######################################################

        return Response({'response' : "Success"}, status=status.HTTP_200_OK)
    
        ### Task ID, background elastic processing MQTT, RabbitMQ
        ### Parallel processig of apis


# BACKUP

"""

for p in pipelines:
            #p.run()
            pass
        
        listTemp = ['DiSSCo', 'ICOS', 'LifeWatch', 'SeaDataNet CDI', 'SeaDataNet EDMED', 'SIOS']
        pipe = Pipeline(
            repo_mapper.resolve(listTemp[1]),
            reindex=True,
            keep_files=True,
            )
        pipe.run()

"""

# ORIGINAL PIPELINE:

#  pipelines = [
#             Pipeline(
#                 repo_mapper.resolve(repo),
#                 reindex=True,
#                 keep_files=True,
#         )
#         for repo in repos if repo not in {"DiSSCo", "LifeWatch", "ICOS", "SIOS, SeaDataNet CDI"}
#         ]
#         # Dissco and lifewatch are bad
#         for p in pipelines:
#             # For celery
#             #Pipeline.run.delay(p.to_dict())
#             Pipeline.run(p.to_dict())
        
        