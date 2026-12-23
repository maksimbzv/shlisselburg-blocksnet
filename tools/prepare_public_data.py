"""Подготовка публикации из локальных оригиналов. Не требуется при клонировании."""

import hashlib
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'
PUBLIC = DATA / 'services_public'
GRAPH_DIR = DATA / 'processed' / 'provision'
KEEP = {'@id', 'id', 'full_id', 'osm_id', 'osm_type', 'fid', 'service_name',
        'service_id', 'capacity', 'name', 'amenity', 'shop', 'landuse', 'leisure'}


def main():
    sources = sorted((DATA / 'raw' / 'Services').glob('*.geojson'))
    if len(sources) != 58:
        raise ValueError('Нужны локальные оригиналы всех 58 слоёв в data/raw/Services')
    graph = GRAPH_DIR / '02_walk_graph.graphml'
    record = json.loads((GRAPH_DIR / 'cache_manifest.json').read_bytes())['Граф']
    if hashlib.sha256(graph.read_bytes()).hexdigest() != record['files'][graph.name]:
        raise ValueError('Граф и его контрольная сумма не совпадают')
    PUBLIC.mkdir(exist_ok=True)
    for path in sources:
        doc = json.loads(path.read_bytes(), parse_constant=lambda _: None)
        for feature in doc['features']:
            props = feature['properties']
            feature['properties'] = {k: v for k, v in props.items() if k in KEEP}
        text = json.dumps(doc, ensure_ascii=False, allow_nan=False, separators=(',', ':'))
        (PUBLIC / path.name).write_text(text + '\n', encoding='utf-8', newline='\n')
    snapshot = json.dumps(record, ensure_ascii=False, indent=2)
    (GRAPH_DIR / 'graph_snapshot.json').write_text(snapshot + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
