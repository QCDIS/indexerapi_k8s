from elasticsearch import Elasticsearch

def esconnect():

    elasticsearch_username = "elastic"
    #os.environ.get('ELASTICSEARCH_USERNAME')
    elasticsearch_password = "3g53NNL+Xusi3yzEV+Od"
    #os.environ.get('ELASTICSEARCH_PASSWORD')
    if elasticsearch_username and elasticsearch_password:
        http_auth = [elasticsearch_username, elasticsearch_password]
    else:
        http_auth = None

    # es = Elasticsearch(
    #     hosts=[elasticsearch_host],
    #     http_auth=http_auth,
    #     #time_out=30
    #     )
    es = Elasticsearch([{'host': 'localhost', 'port': 9200, "scheme": "https"}], basic_auth=http_auth, ca_certs="../http_ca.crt")
    print("Printing ping and information*****", es.ping())
    print(es.info())

    return es
