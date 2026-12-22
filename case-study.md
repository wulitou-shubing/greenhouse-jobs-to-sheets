# 3,181 job ads across 12 boards. How many job IDs?

We tested the public [Greenhouse Job Board API](https://developers.greenhouse.io/job-board.html) on December 22, 2026 while building our [Greenhouse Jobs Scraper](https://apify.com/shubing_wulitou/greenhouse-jobs-deduplicator). A recruiting dashboard that counts each advertisement separately can overstate how many distinct job records appear on a board.

Across this sample, 3,181 postings mapped to **3,016 board-specific internal job IDs**. Nine boards had repeated IDs. Grouping by title within each board would have removed 367 rows, compared with 165 using the IDs. Teams can share a title, and one ID can have multiple titles. Neither metric tells us how many people will be hired.

| Board | Postings | Grouped IDs | Extra posts | Removed by title alone |
| --- | ---: | ---: | ---: | ---: |
| discord | 24 | 24 | 0 | 0 |
| gitlab | 230 | 227 | 3 | 14 |
| datadog | 395 | 350 | 45 | 104 |
| twilio | 107 | 107 | 0 | 15 |
| okta | 336 | 331 | 5 | 63 |
| coinbase | 219 | 212 | 7 | 20 |
| reddit | 174 | 157 | 17 | 18 |
| duolingo | 61 | 60 | 1 | 1 |
| cloudflare | 558 | 523 | 35 | 33 |
| airbnb | 195 | 179 | 16 | 34 |
| stripe | 730 | 694 | 36 | 65 |
| figma | 152 | 152 | 0 | 0 |

## How to repeat the comparison

Take one snapshot per board. Count unique posting IDs, then group by the pair of board token and internal job ID. Keep posts without an internal ID separate. For the title comparison use exact title strings within each board. Keep original links and locations with each group for auditing. We retried four initial network failures. This small convenience sample changes over time and does not represent the entire labor market.

In the Actor, use one board at a time, set the limit above the board's result count and leave filters blank. Check SUMMARY for the counts and any errors. To maintain a spreadsheet, use [the n8n template](greenhouse-to-sheets.json) with roleKey as the match column.
