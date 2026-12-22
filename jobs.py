"""Set APIFY_TOKEN in your environment. This starts a real Apify run."""
import json,os,urllib.request
url='https://api.apify.com/v2/acts/shubing_wulitou~greenhouse-jobs-deduplicator/run-sync-get-dataset-items'
request=urllib.request.Request(url,data=json.dumps({'boards':['datadog'],'maxResults':100}).encode(),headers={'Authorization':'Bearer '+os.environ['APIFY_TOKEN'],'Content-Type':'application/json'})
with urllib.request.urlopen(request,timeout=210) as response:
    rows=json.load(response)
    for row in rows:
        print(row['roleKey'],row['title'],row['locations'],row['applyUrl'])
    if any(row['partial'] for row in rows):
        print('Partial snapshot. Check the limit and SUMMARY in Apify.')
