# development started

import json
import re
from xml.etree import ElementTree
import urllib.request
import string

from bs4 import BeautifulSoup

from .common import Repository
from ..download import TwoStepDownloader, SPARQLDownloader
from ..convert import Converter
from ..index import Indexer

#?s ?p ?o
# ?s <http://www.w3.org/2004/02/skos/core#related> ?o
class SeaDataNetVOCDownloader(TwoStepDownloader, SPARQLDownloader):
    # new endpoint https://cdi.seadatanet.org/sparql
    # seadatadanet vocabulary https://vocab.nerc.ac.uk/sparql/
    documents_list_url = 'https://vocab.nerc.ac.uk/sparql'
    document_extension = '.html'

    def get_documents_urls(self, max_records=None, offset=0):
        query = r"""
            SELECT ?o WHERE {
            ?s ?p ?o .
            FILTER(STRSTARTS(STR(?o), "http://vocab.nerc.ac.uk/collection/"))
        }
        """
        urls = self.sparql_query(
            self.documents_list_url,
            query,
            max_records=max_records,
            offset=offset,
            )[:-1]
        
        print("Printing URLS ...", urls)
        
        return [f'{url}' for url in urls]
        


class SeaDataNetVOCConverter(Converter):
    contextual_text_fields = ["name", "keywords", "measurementTechnique"]
    contextual_text_fallback_field = "abstract"
    RI = "SeaDataNet"

    def __init__(self, paths):
        super().__init__(paths)

    @staticmethod
    def _cleanhtml(raw_html):
        CLEANR = re.compile('<.*?>')
        cleantext = re.sub(CLEANR, '', raw_html)
        res = ''.join(x for x in cleantext if x in string.printable)
        return res.replace("'", "").replace("\"", "").strip()

    def convert_record(self, raw_filename, converted_filename, metadata):
        print("Printing raw filename in the filename", raw_filename)
        try:
            if "P0" not in raw_filename:
                print("SKIPPING ...")
                return 
            with open(raw_filename, 'rb') as f:
                d = f.read().decode('latin1')
                soup = BeautifulSoup(d, 'lxml')

            print("Getting vocabulary ...")
            fourth_div = soup.find_all("div")[3]
            # Find the next <h2> after that div
            title = fourth_div.find_next("h2")
            print("Getting vocabulary ...", title.text.strip())

            
            raw_doc = dict()
            for tr in soup.find_all('tr'):
                th = tr.findChild('th')
                if th:
                    #print(th, tr)

                    if th.text == "Within Vocab":
                        raw_doc["Within Vocab"] = tr.text.split("\n")[2]
                        #print(tr.text.split("\n"))
                    
                    if th.text == "Alternative Labels":
                        raw_doc["Alternative Labels"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    if th.text == "Definition":
                        raw_doc["Definition"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    if th.text == "Date":
                        raw_doc["Date"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    if th.text == "Identifier":
                        raw_doc["Identifier"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    if th.text == "Note":
                        raw_doc["Note"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    if th.text == "Has Current Version":
                        raw_doc["Has Current Version"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    if th.text == "Same As":
                        raw_doc["Same As"] = tr.text.split("\n")[2]
                        #print(tr.text.strip())

                    
                    
                    #raw_doc[th.text] = tr.findChild('td').text
            #print("printing raw doc ", raw_doc)
            converted_doc = {
                'contact': None,
                'contributor': "The NERC Vocabulary Server (NVS)",
                'creator': "National Oceanography Centre",
                'description': raw_doc.get('Definition'),
                'discipline': None,
                'identifier': raw_doc.get('Identifier'),
                'instrument': None,
                'modification_date': raw_doc.get('Date'),
                'keywords': None,
                'language': None,
                'publication_year': raw_doc.get('Date'),
                'publisher': "National Oceanography Centre",
                'related_identifier': raw_doc.get('Identifier'),
                'repo': self.RI,
                'rights': None,
                'size': None,
                'source': metadata['url'],
                'spatial_coverage': None,
                'temporal_coverage': None,
                'title': title.text.strip(),
                'version': raw_doc.get('Has Current Version'),
                'essential_variables': None,
                'potential_topics': None,
                }
            print("converted dodc", converted_doc)
            self.language_extraction(raw_doc, converted_doc)
            self.post_process_doc(converted_doc)
            self.save_index_record(converted_doc, converted_filename)
        except FileNotFoundError as e:
            print("Could not find file name ", raw_filename)

class SeaDataNetEDMEDRepository(Repository):
    name = 'SeaDataNet VOC'

    downloader = SeaDataNetVOCDownloader
    converter = SeaDataNetVOCConverter
    indexer = Indexer
