import abc

from .common import Paths
import inspect
from ..dataset_indexers.repositories.common import Repository
from ..dataset_indexers import repositories
from typing import Type
import types

from celery import shared_task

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

# class Pipeline(abc.ABC):

#     def __init__(self, repo, reindex=False, keep_files=False):
#         self.repo = repo
#         self.reindex = reindex
#         self.keep_files = keep_files

#         self.paths = Paths(self.repo.name)
#         print("********************** Printing Self Paths **********************")
#         print(self.paths)

#     def download(self, max_records=None, offset=0):
#         print(f'Download records from {self.repo.name}')
#         self.repo.downloader(self.paths).download_all(
#             reindex=self.reindex,
#             max_records=max_records,
#             offset=offset,
#             )

#     def convert(self):
#         print(f'Converting records from {self.repo.name}')
#         self.repo.converter(self.paths).convert_all(keep_files=self.keep_files)

#     def index(self):
#         print(f'Ingesting records {self.repo.name}')
#         self.repo.indexer(self.paths).ingest_all(keep_files=self.keep_files)
    
#     @staticmethod
#     @shared_task()
#     def run(self):
#         # Nafis: Hardcoded by Nafis
#         self.download(max_records=300)
#         self.convert()
#         print("Converting done ...............")
#         self.index()
#         print("Indexing done .................")


class Pipeline(abc.ABC):

    def __init__(self, repo, reindex=False, keep_files=False):
        self.repo = repo
        self.reindex = reindex
        self.keep_files = keep_files
        self.paths = Paths(self.repo.name)

    def to_dict(self):
        """Convert the Pipeline instance to a JSON-compatible dictionary."""
        return {
            'repo_name': self.repo.name,  # Only store the name of the repo, not the entire object
            'reindex': self.reindex,
            'keep_files': self.keep_files,
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruct a Pipeline instance from a JSON-compatible dictionary."""
        #repo = RepositoryMapper.resolve(data['repo_name'])  # Recreate the repo from its name
        repo_mapper = RepositoryMapper()

        # Use the instance to resolve the repository based on `repo_name` from `data`
        repo = repo_mapper.resolve(data['repo_name'])
        return cls(repo, reindex=data['reindex'], keep_files=data['keep_files'])

    # The rest of the methods remain the same
    def download(self, max_records=None, offset=0):
        print(f'Download records from {self.repo.name}')
        self.repo.downloader(self.paths).download_all(
            reindex=self.reindex,
            max_records=max_records,
            offset=offset,
        )

    def convert(self):
        print(f'Converting records from {self.repo.name}')
        self.repo.converter(self.paths).convert_all(keep_files=self.keep_files)

    def index(self):
        print(f'Ingesting records {self.repo.name}')
        self.repo.indexer(self.paths).ingest_all(keep_files=self.keep_files)
    
    #@staticmethod
    #@shared_task
    def run(pipeline_data):
        # Reconstruct the Pipeline instance from dictionary data
        pipeline = Pipeline.from_dict(pipeline_data)
        print("beginning download ...")
        pipeline.download(max_records=10000)
        # Max 300 for testing only
        #pipeline.download()
        pipeline.convert()
        print("Converting done ...............")
        pipeline.index()
        print("Indexing done .................")
