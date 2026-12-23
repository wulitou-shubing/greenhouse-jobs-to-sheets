# Greenhouse jobs to CSV and Google Sheets

[Run the Greenhouse Jobs Scraper on Apify](https://apify.com/shubing_wulitou/greenhouse-jobs-deduplicator) · [Import the n8n workflow](greenhouse-to-sheets.json) · [Sample CSV](sample.csv) · [Case study](case-study.md) · [Compare job counts across 12 boards](https://wulitou-shubing.github.io/greenhouse-jobs-to-sheets/)

[Python tutorial on DEV](https://dev.to/shubing_wulitou/how-to-deduplicate-greenhouse-job-postings-in-python-without-losing-locations-301i) · [Watch or download the 45-second walkthrough](https://raw.githubusercontent.com/wulitou-shubing/greenhouse-jobs-to-sheets/main/greenhouse-guide.mp4)


Track a list of Greenhouse job boards without creating a spreadsheet row for every city. Group by board and internal job ID. Every posting keeps its own location and application link in the JSON export.

| Example | Role key | Locations | Postings |
| --- | --- | --- | ---: |
| Data Engineer | demo:job:42 | London, Paris | 2 |
| Data Engineer | demo:job:67 | London | 1 |

The sample CSV is synthetic. The tool reads live published postings. Use boards you are authorized to process. No applicant data or job applications are involved. This repository contains integration examples for our independent Apify Actor.

## Export one board to CSV with no credentials

[Download the standalone n8n workflow](https://raw.githubusercontent.com/wulitou-shubing/greenhouse-jobs-to-sheets/main/greenhouse-to-csv.json). Import the JSON file into n8n, set the board token in **Choose Greenhouse board**, then click **Execute workflow**. Download `greenhouse-roles.csv` from the final node’s Binary tab. This workflow reads the public board directly. Every run produces a new snapshot.

In a local component test, 396 Datadog postings yielded 351 groups. All post IDs were retained. Board contents change over time. The test used a local HTTP and JavaScript harness with the n8n CSV converter. The full hosted editor was not tested.

| Goal | Workflow |
| --- | --- |
| Download a snapshot of one board | [Standalone CSV](greenhouse-to-csv.json) |
| Run several boards, filter by title or location, export Excel | [Greenhouse Jobs Scraper on Apify](https://apify.com/shubing_wulitou/greenhouse-jobs-deduplicator) |
| Update a spreadsheet on a schedule | [Sheets workflow](greenhouse-to-sheets.json) with your own Apify and Google credentials |

## Try it in under a minute

1. [Open the Actor](https://apify.com/shubing_wulitou/greenhouse-jobs-deduplicator) and click **Try for free**.
2. Start with the example board or replace it with your Greenhouse board token. For example, use `datadog` for `https://job-boards.greenhouse.io/datadog`.
3. Run it. Compare **Jobs** with **All posting links**. Use the full JSON export to preserve the nested posts array. Apify platform usage applies.

## Sync with n8n

Download [the JSON file](https://raw.githubusercontent.com/wulitou-shubing/greenhouse-jobs-to-sheets/main/greenhouse-to-sheets.json) and import it into n8n. The schedule and Slack delivery are inactive on import. The workflow uses built-in nodes and requires your own connections. Tested for JSON structure and transformation logic. No live Google or Slack account was used for verification.

1. Create a blank sheet named **Jobs**. Paste this tab-separated header into A1.
   
```text
roleKey	board	title	locations	postCount	applyUrl	allUrls	postIds	updatedAt	partial	asOf
```

2. In **Get Greenhouse roles**, set an HTTP Header Auth credential. Header name is `Authorization` and value is `Bearer YOUR_APIFY_TOKEN`. Use the n8n credential manager. Never paste secrets into workflow JSON. Change boards and limits in the JSON body.
3. In **Upsert by roleKey**, connect Google Sheets and select the spreadsheet and Jobs tab. Refresh the columns if needed. Match on `roleKey`, use automatic mapping and RAW cell values.
4. Execute manually. Check the rows and run a second time to verify that existing keys update. The default HTTP request retrieves up to 500 grouped roles. Multiple users running the same workflow incur their own platform usage.
5. Optionally connect Slack and select a channel. The digest uses first-seen keys in n8n history. Test the baseline before enabling notifications. A history reset can cause existing roles to appear new. Keep Slack disabled if you only need Sheets.
6. Review the workflow timezone before activating the weekday 09:00 schedule. Each scheduled execution starts a real Actor run. Stop the schedule when no longer needed.

This workflow updates rows and never deletes them. Check `asOf` for freshness. If `partial` is true, review the run's SUMMARY and adjust the board list or result limit. Even a complete snapshot cannot establish that a person was hired. If a request times out, check the Apify console before retrying.

## API examples

Set APIFY_TOKEN securely in your local environment. Run either `python3 jobs.py` or `node jobs.mjs` (Node 20+). Each example starts one live run. Source examples are available for [Python](jobs.py) and [JavaScript](jobs.mjs).

**中文说明**　[打开工具](https://apify.com/shubing_wulitou/greenhouse-jobs-deduplicator)，输入企业招聘页标识，点击 Start。Jobs 按岗位编号合并，All posting links 逐条保留地区和申请链接。示例文件不含凭证。工作流默认未启用定时运行。

For questions, open an issue without tokens or private data. This project is independent of Greenhouse.
