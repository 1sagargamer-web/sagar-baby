Research pipeline (run from a scratch folder, Playwright is preinstalled):
1. `node search.js "query1" "query2" ...` -> search.json (YouTube search, uploaded this week; edit `sp=` in search.js for other filters)
2. put channel urls (churl from search.json) into chans.json + chnames.json ({url: name}); `node chan.js` -> chan_raw.json (channel /videos page text)
3. `python3 an.py` -> outliers.json (views / median of the channel's other recent videos, last 20 days only); filter out non-gaming channels
4. verify video ids with https://www.youtube.com/oembed?format=json&url=... ; build thumbnail collage with PIL (thumbs: https://i.ytimg.com/vi/<id>/hqdefault.jpg)
