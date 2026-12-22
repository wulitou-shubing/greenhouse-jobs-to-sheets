if (!process.env.APIFY_TOKEN) throw new Error('Set APIFY_TOKEN in your environment.');
const response = await fetch('https://api.apify.com/v2/acts/shubing_wulitou~greenhouse-jobs-deduplicator/run-sync-get-dataset-items',{
 method:'POST',headers:{Authorization:'Bearer '+process.env.APIFY_TOKEN,'Content-Type':'application/json'},
 body:JSON.stringify({boards:['datadog'],maxResults:100}),signal:AbortSignal.timeout(210000)
});
if(!response.ok) throw new Error('Apify HTTP '+response.status);
const rows=await response.json();
for (const r of rows) console.log(r.roleKey,r.title,r.locations,r.applyUrl);
if(rows.some(r=>r.partial)) console.warn('Partial snapshot. Check the limit and SUMMARY in Apify.');
