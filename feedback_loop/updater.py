import csv, json

def ingest_results(path='examples/sample_results.csv'):
    # Simple updater: read result lines and print adjustments
    try:
        with open(path, encoding='utf-8') as f:
            r = csv.DictReader(f)
            for row in r:
                print('Ingested result:', row)
    except FileNotFoundError:
        print('No results file found (demo).')

if __name__=='__main__':
    ingest_results()
