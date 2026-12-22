"""Count Greenhouse postings versus board-specific job IDs. Python 3.9+, standard library.
Run: python3 greenhouse-job-counts.py datadog
Use a public board you are authorized to access. A job ID is not a headcount.
"""
import collections
import json
import re
import sys
import urllib.request

def compare(posts):
    records = {str(p['id']):p for p in posts}
    groups = collections.defaultdict(list)
    for pid, post in records.items():
        gid = post.get('internal_job_id')
        groups[('job', str(gid)) if gid else ('post', pid)].append(post)
    return {
        'distinct_posts': len(records),
        'role_groups': len(groups),
        'extra_posts': len(records)-len(groups),
        'titles_only': len({p['title'] for p in records.values()}),
        'groups_with_multiple_posts': sum(len(g)>1 for g in groups.values())
    }

if __name__ == '__main__':
    board = sys.argv[1] if len(sys.argv)==2 else ''
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,100}',board):
        raise SystemExit('Pass one board token, e.g. datadog')
    with urllib.request.urlopen('https://boards-api.greenhouse.io/v1/boards/'+board+'/jobs',timeout=30) as response:
        jobs = json.load(response)['jobs']
    print(json.dumps(compare(jobs),indent=2))
