"""Publish a reviewed release log with a single local writer; never upload article text.

This is separate from the images-only upload tool. It reuses its storage signing client.
"""
from __future__ import annotations
import argparse
import os
import hashlib
import importlib.util
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

if __package__:
    from .check_blog_images import check_releases
else:
    from check_blog_images import check_releases

ROOT = Path(__file__).resolve().parents[1]
AMSTERDAM = ZoneInfo('Europe/Amsterdam')


def validate_records(records, now):
    seen = set()
    for record in records:
        if set(record) - {'slug','date','modified','hash','publishedAt','sourceReviewedAt','backfill'}:
            raise ValueError('Release records cannot contain article text or extra metadata')
        if 'backfill' in record and record['backfill'] is not True:
            raise ValueError('Backfill must be an explicit true flag')
        if record.get('backfill') and ('modified' in record or not all(k in record for k in ('publishedAt','sourceReviewedAt'))):
            raise ValueError('Backfills require real review/release timestamps and no modification date')
        if record.get('modified',record['date']) < record['date']: raise ValueError('Modification predates original publication')
        if record.get('modified',record['date']) > now.astimezone(AMSTERDAM).date().isoformat():
            raise ValueError('Future records cannot enter the public log')
        if len(record['hash']) != 64 or any(c not in '0123456789abcdef' for c in record['hash']):
            raise ValueError('A reviewed SHA-256 content hash is required')
        key = (record['slug'], record['hash'])
        if key in seen: raise ValueError('Duplicate release record')
        seen.add(key)
        if 'publishedAt' in record or 'sourceReviewedAt' in record:
            published = datetime.fromisoformat(record['publishedAt'])
            reviewed = datetime.fromisoformat(record['sourceReviewedAt'])
            if published.tzinfo is None or reviewed.tzinfo is None:
                raise ValueError('Explicit timestamp offsets are required')
            if not reviewed <= published <= now:
                raise ValueError('Invalid review/publication chronology')
            publication_day=published.astimezone(AMSTERDAM).date().isoformat()
            if record.get('backfill'):
                if reviewed.astimezone(AMSTERDAM).date().isoformat() != publication_day or record['date'] >= publication_day:
                    raise ValueError('A backfill needs an earlier editorial date and same-day source review/release')
            elif any(t.astimezone(AMSTERDAM).date().isoformat() != record.get('modified',record['date']) for t in [reviewed,published]):
                raise ValueError('Source review and actual publication must be on the stated day')


def validate_history(records, previous, allow_backfill=False):
    if any(record not in records for record in previous):
        raise ValueError('Refusing to remove existing release history')
    if not allow_backfill and any(record.get('backfill') and record not in previous for record in records):
        raise ValueError('New backfills require explicit --allow-backfill authorization')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', required=True)
    parser.add_argument('--records', type=Path, required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--image-review', type=Path, action='append', default=[],
                      help='Private image inventory for one new article. Repeat for batches.')
    mode.add_argument('--check', action='store_true',
                      help='Validate records only. Use check_blog_images.py to check an inventory offline.')
    parser.add_argument('--key', default='publication/releases.json')
    parser.add_argument('--allow-backfill', action='store_true', help='Permit new historical-date records only when the user explicitly requested them')
    args = parser.parse_args()
    if args.check:
        validate_records(json.loads(args.records.read_text()), datetime.now(AMSTERDAM))
        print('Release records valid'); return
    lock_directory=ROOT/'.local/locks'
    lock_directory.mkdir(parents=True,exist_ok=True)
    # The configured Supabase S3 endpoint ignores conditional PUT headers.
    # Every writer must run here under this exclusive local lock.
    import re
    if not re.fullmatch(r'[a-z0-9-]+',args.profile): raise ValueError('Invalid profile ID')
    lock=lock_directory/f'{args.profile}-publication.lock'
    descriptor=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    try:
        os.write(descriptor,str(os.getpid()).encode())
        publish(args)
    finally:
        os.close(descriptor)
        lock.unlink()


def publish(args):
    records = json.loads(args.records.read_text())
    validate_records(records, datetime.now(AMSTERDAM))
    if args.check:
        print('Release records valid'); return
    spec = importlib.util.spec_from_file_location('ink_storage_signing', ROOT/'.agents/blog-image-uploader/mcp/blog-image-s3/server.py')
    module = importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module);module.REPO_ROOT=ROOT
    selected = module.resolve_ink_profile({
        'profile': args.profile, 'profile_config': str(ROOT / '.local/context/ink-profiles.local.json')
    })
    if selected is None:
        raise ValueError('A configured Ink profile is required for publication')
    config = module.load_profile_config(selected)
    client=module.S3Client(config)
    url,host,uri=client._build_request_target(args.key)
    headers=client._signed_headers('GET',host,uri,'','',{})
    previous=[]
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=30) as response:
            previous=json.loads(response.read())
    except urllib.error.HTTPError as error:
        if error.code!=404: raise
    validate_history(records, previous, args.allow_backfill)
    check_releases(selected[1], [r for r in records if r not in previous], args.image_review)
    body=(json.dumps(records,ensure_ascii=False,indent=2)+'\n').encode()
    extra={'content-type':'application/json','cache-control':'public, max-age=0, must-revalidate'}
    headers=client._signed_headers('PUT',host,uri,'',hashlib.sha256(body).hexdigest(),extra)
    with urllib.request.urlopen(urllib.request.Request(url,data=body,headers=headers,method='PUT'),timeout=30) as response:
        print('Release log written:',response.status,client.public_url(args.key))
    # Verify the public endpoint, not only the authenticated object write.
    with urllib.request.urlopen(client.public_url(args.key),timeout=30) as response:
        if json.loads(response.read()) != records: raise RuntimeError('Public release log does not match the reviewed records')

if __name__=='__main__': main()
