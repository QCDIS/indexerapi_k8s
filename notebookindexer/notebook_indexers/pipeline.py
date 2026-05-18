import os

import pandas as pd

from . import utils
from . import repositories
from celery import shared_task
from typing import Type
import types
import inspect


class RepositoryMapper:
    repos = {
        'Kaggle': repositories.KaggleRepository,
        'GitHub': repositories.GitHubRepository,
        }

    def __init__(self):
        pass

    def resolve(self, repo_name) -> Type[repositories.Repository]:
        if repo_name not in self.repos:
            raise ValueError(f'Unknown repository: {repo_name}')
        return self.repos[repo_name]


class Pipeline:

    def __init__(self, repo):
        self.repo = repo
        print("Printing Repo", repo)

    def search(self):
        print(f'Search notebooks from {self.repo.name}')

        df_queries = pd.read_csv(
            os.path.join(
                os.path.dirname(__file__),
                'data_sources/envri_queries.csv'
                )
            )
        queries = df_queries['queries'].values
        self.repo.searcher().bulk_search(queries, page_range=10)

    def download(self):
        print(f'Download notebooks from {self.repo.name}')
        self.repo.downloader().bulk_download()

    def preprocess(self):
        print(f'Preprocess notebooks {self.repo.name}')

        p = self.repo.preprocessor(self.repo.name)
        p.dump_raw_notebooks()
        p.add_new_features()

    def index(self):
        print(f'Ingesting notebooks from {self.repo.name}')

        data_dir = os.path.join(utils.get_data_dir(), 'notebook')
        data_dir = os.path.join(
            data_dir, self.repo.name, 'repositories_metadata')
        self.repo.indexer('notebooks', data_dir).bulk_ingest()

    # @staticmethod
    # @shared_task
    def run(self):
        self.search()
        # self.download()
        print("Searching Done ...")
        # self.preprocess()
        self.index()

        print("Indexing done ................")




### WORKING WITH CELERY ###

# class Pipeline:
#     def __init__(self, repo):
#         self.repo = repo  # Assume repo is initialized outside

#     def search(self):
#         print(f'Search notebooks from {self.repo.name}')

#         # Loading queries as plain list of strings
#         queries = pd.read_csv(
#             os.path.join(os.path.dirname(__file__), 'data_sources/envri_queries.csv')
#         )['queries'].tolist()

#         self.repo.searcher().bulk_search(queries, page_range=10)

#     def download(self):
#         print(f'Download notebooks from {self.repo.name}')
#         self.repo.downloader().bulk_download()

#     def preprocess(self):
#         print(f'Preprocess notebooks {self.repo.name}')
        
#         p = self.repo.preprocessor(self.repo.name)
#         p.dump_raw_notebooks()
#         p.add_new_features()

#     def index(self):
#         print(f'Ingesting notebooks from {self.repo.name}')
#         data_dir = os.path.join(utils.get_data_dir(), 'notebook', self.repo.name, 'repositories_metadata')
#         self.repo.indexer('notebooks', data_dir).bulk_ingest()

#     #@staticmethod
#     #@shared_task
#     def run(repo_name):
#         # Reinitialize the repo or pipeline here based on the repo_name
#         repo = RepositoryMapper().resolve(repo_name)()  # Assuming you have a way to resolve repo from repo_name
#         pipeline = Pipeline(repo)
        
#         # Execute methods within the Celery task
#         pipeline.search()
#         # pipeline.download()
#         print("Searching Done ...")
#         # pipeline.preprocess()
#         pipeline.index()
#         print("Indexing done ................")

