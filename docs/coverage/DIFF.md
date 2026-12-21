# 覆盖差异报告

列出已映射服务中，上游收录而本库未覆盖的条目。处理方式：有第一方依据的写入 `sources/` 并标注依据；拿不准的记入 [待确认清单](../../sources/coverage/pending.json)；失效或非该服务专属的不收。

未覆盖条目共 5581 个（去重），其中已判定 5546 个。

| 本库主库 | 上游清单 | 未覆盖条目 | 处理 |
| --- | --- | --- | --- |
| AI/AIStudio | blackmatrix7:BardAI | `makersuite.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/AIStudio | blackmatrix7:BardAI | `.bard.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/AIStudio | blackmatrix7:BardAI | `.gemini.google.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/AIStudio | blackmatrix7:BardAI | `.generativeai.google` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/AIStudio | blackmatrix7:BardAI | `.proactivebackend-pa.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| AI/Anthropic | blackmatrix7:Anthropic | `servd-anthropic-website.b-cdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Anthropic | blackmatrix7:Anthropic | `.anthropic.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/DeepMind | blackmatrix7:BardAI | `makersuite.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/DeepMind | blackmatrix7:BardAI | `.bard.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/DeepMind | blackmatrix7:BardAI | `.gemini.google.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/DeepMind | blackmatrix7:BardAI | `.generativeai.google` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/DeepMind | blackmatrix7:BardAI | `.proactivebackend-pa.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| AI/Gemini | blackmatrix7:Gemini | `makersuite.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Gemini | blackmatrix7:Gemini | `.bard.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Gemini | blackmatrix7:Gemini | `.gemini.google.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/Gemini | blackmatrix7:Gemini | `.generativeai.google` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Gemini | blackmatrix7:Gemini | `.proactivebackend-pa.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| AI/Gemini | blackmatrix7:Gemini | `.apis.google.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/Gemini | ACL4SSR:Gemini | `makersuite.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Gemini | ACL4SSR:Gemini | `.bard.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Gemini | ACL4SSR:Gemini | `.gemini.google.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/Gemini | ACL4SSR:Gemini | `.generativeai.google` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Gemini | ACL4SSR:Gemini | `.proactivebackend-pa.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| AI/Gemini | ACL4SSR:Gemini | `.apis.google.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| AI/Spark | blackmatrix7:Spark | `.amplitude.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | blackmatrix7:Spark | `.firebaseio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | blackmatrix7:Spark | `.hockeyapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | blackmatrix7:Spark | `.readdle.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | blackmatrix7:Spark | `.smartmailcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | ACL4SSR:Spark | `.amplitude.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | ACL4SSR:Spark | `.firebaseio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | ACL4SSR:Spark | `.hockeyapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | ACL4SSR:Spark | `.readdle.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| AI/Spark | ACL4SSR:Spark | `.smartmailcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Airlines/AirChina | blackmatrix7:AirChina | `.airchinacargo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/AppleMusic | blackmatrix7:AppleMusic | `audio.itunes.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/AppleMusic | blackmatrix7:AppleMusic | `.applemusic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/AppleMusic | blackmatrix7:AppleMusic | `.blobstore.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/AppleMusic | blackmatrix7:AppleMusic | `.music.apple.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Apple/AppleNews | blackmatrix7:AppleNews | `news-client-search.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/AppleTV | blackmatrix7:AppleTV | `tv.applemusic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/AppleTV | blackmatrix7:AppleTV | `.tv.apple.com` | 待确认：后缀会吞并本库已有的 1 条精确规则（如 tv.apple.com），改动需同时调整旧地址，暂不收 |
| Apple/AppleTV | ACL4SSR:AppleTV | `.tv.apple.com` | 待确认：后缀会吞并本库已有的 1 条精确规则（如 tv.apple.com），改动需同时调整旧地址，暂不收 |
| Apple/Beats | blackmatrix7:Beats | `.100beatscheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.1monsterbeatsbydreus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013beatsbydrdreonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013beatsbydrdreshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013beatsbydreshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013beatshdcybermonday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013cheapestbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013newbeatsworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2013pascherbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2014cheapbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2beatsdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2buybeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.2drdrebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.40shopping.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.4beatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.5beatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.aaagradeheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.aanaan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.abcheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.abeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.aeasyshop.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.airmay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.ajtalk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.albeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.annstores.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.aokwholesale.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.aucheapbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.audiobeatsau.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.audiobeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.audiomonsterbeatsonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.auricularemonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.auricularesbeatsbaratosshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.auricularesbeatsmarkt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.ausbeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.bag-glasses1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.bandgirlz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.baxsound.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.bbestmall.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.beatbd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatbydre2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatbydreheadphonesonsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatbydrekopen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatbydremonster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatbydreuk2014.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatdrdres.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatfactoryoutlets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatmonstersaustralia.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-by-dre-australia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydrdre.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydre-mall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydrecheapsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydreoutletonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydreoutletsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydreoutletsale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydreoutletssale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydrestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-bydreuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-deal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-dre-us.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-headphones-buy-cheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-headphones.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-sale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-seller.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats-soaho.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats1.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats1.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.beats1.com.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.beats1.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats123.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats2.com.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.beats4.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.beats4.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats4outlets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beats4salecheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsallsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsaudifonos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsaudiobydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsaudiobydre.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsaudios.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbeatsmonster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbestdeals.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsblackfridaydeals.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsblackfridayretails.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsboxingdayuksale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre-headphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre-officials5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre-online.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre-onsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre-store.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre-store.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdre4sale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdrebiz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdrecustom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdredanmark.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdremall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdreoutlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdres.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdresale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdrestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrdreus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-beatsheadphone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-chen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-club.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-headphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-headphonesshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-mall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-outlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-outletsale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-outletstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-sell.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-store.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-studio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre-us.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre2081.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre411.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydre4usales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreauofficial.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreausale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreaustralia-sale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreaustraliaonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreaustraliaonlines.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreaustraliasales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrebeatsby.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreblackfriday2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreblackfridaypro.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreboxingdayca.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecasquesfr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecheap-outletstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecheaper.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecheaponlinesales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecolors.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecustomwireless.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecybermondaydeals2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrecybermondaydeals2013.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydredanmarks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydredealsblackfriday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydredealscybermonday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrediscount.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrediscountonline.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydredr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreexecutivesale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreformall2013-nl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreforsalesonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreforshop2013-nl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreforstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreforyououtlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrefr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrefrcasquepascher.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrefriday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydregot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrehd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrehd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreheadphones-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreheadphonesolo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrehut.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreinexpensive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreireland-sales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreirelandonlines.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreirelandsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreirelandsonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydremall2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydremonsteraustralia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrenls.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrenorge1.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreofficialdanmark.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreoksale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreol.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreonlie2013-nl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreonlines-ireland.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreonlines-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreonlinesale-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreoordopjes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreoslo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreoutletsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreoutletscheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrerealstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydres-shop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresale-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresalemall2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresaleonlines-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresales.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresalesonline-australia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresdanmark.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreshop-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreshops.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresingapores.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresingaporesale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresold.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresolohdonline-canada.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresonline-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrespeakers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydressale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydressolo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydresstudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrestorevip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrestudio-australia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrestudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydretoutlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreuk.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydreus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrevipde.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrew.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbydrsmonsterinusa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbymusic.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbysdrbre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsbysdrdres.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatscasque-france.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatscheap-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatscheap-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatscheapforsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatscollection2014.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatscustomblackfriday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdanmark2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdre-headphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdre-it.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdre-solo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdre2014.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdrecuffie.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdrekaufenschweiz.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrdreneon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdre-monster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdre.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdre4cheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrecheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdredreheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdreforsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdreinau.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdremonster-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdrenewcolorful4usale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdreoutletsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdresale2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdresalestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdresolo2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsdreus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsearbudsheadphoness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatselectronic.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatselectronics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsep.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.beatsep.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsep.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsfacstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsfactoroutlets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsfactorycollection.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsfactoryoutles.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsforcheap-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsforme.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsfranceofficiel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphones-discount.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphones1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphones2u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphonesale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphonesdealer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphonesforcheap.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphonesonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphoness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphonestudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsheadphonesusamall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatshopuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsincanada.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsinsingapore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsireland.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsjoy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsmonstersales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsmusic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsmusic.wang` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsneon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsnzsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsodre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsofdre-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsonblackfriday2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsone.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsoutlet.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsoutletanytime.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsoutletonlines.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspascher-bydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspascher-fr.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspascher.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspaschers.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspillnewcolor.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspills.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspromonsterjp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatspromotions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssaleus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssaustraliabuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssbyaustralia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssbydredanmark.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsshop-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsshop-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsshopstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssingapores.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatssingaporeshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsstudiohodetelefoner.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsstudiosite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatstoreusa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatsua.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatswholesale.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatswirelesscheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.beatswirelesscuffie.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.begin-trade.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.bestbeats4u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.bestshoesale2014.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.biitii.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.blackfridaydrebeatsnew.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.blackfridaydrebeatsshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.bloommicroventures.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.bookonsky.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.bossae.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.brandeasygo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.brandelectronic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.brandproducts1688.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.brands098.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.businesswebwise.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.buy-from-shanghai.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.buybeatsbydre-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buybeatsheadphonesbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buycheapbeatsbus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buycheapbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buycheapbeatsbydreshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buycheapbeatsdreuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buydrdrebeatbox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buyminibeatbox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buyonlineheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.buyshoponly.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.buzzardflapper.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.bybeatsdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.bydrebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.canada-beatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casque-fr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsbydrdresolohd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsdocteurdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsdre2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsenligne.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsfracheter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsmer.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatsofficiel-fr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatspascher2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquebeatssolo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquedrdrebeatssfr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquemonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquemonsterbeatsbydre2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.casquesbeatsaudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheap-beats-by-dre.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheap-beatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbagshoes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeats.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeats365.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeats4sale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsaustraliasale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydrdrepro.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydre-au.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydre99.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydrefau.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydremall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydremonster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydrenz.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydreonsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydreoutlet-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydreoutlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydreoutlets2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydresale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydreshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydrestudioedition.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsbydrestudioutlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsdrdresolo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsdrestudios.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsheadphone2014.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsheadphones.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsie.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsla.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatssale4u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapbeatsshopbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapcustombeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapdrdrebeats8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapdrdrebeatsca.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapdrebeats8.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheaperbeatsbydresale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapestbeatsdrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapheadphonesland.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapheadphonessale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapheadsetmall.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cheapheadsetshop.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cheapmonsterbeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapmonsterbeatsheadsets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapmonsterbeatssale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapmonsterbeatsusa.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapmonstersbeatsonsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapnewbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapsalemonster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheapshoesvip.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cheapwireless04.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cheapwirelessbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cheerwholesale.us` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.chihair-straightener.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.chinaclothesstore.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.ciattackers.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cmhalq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cnshopin.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.coolmonster.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cozydrdrebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cqcorea.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.cuffiesaldi.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.custombeatsbydrebuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.custombeatsdeals.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.custombeatsforcheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.custombeatsny.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.custombeatssbydreus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.customdrdrebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.customizedbeatbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.customizedbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.customizedbeatsdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.cybermondaybeats4sale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.danemarket.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.danmarkbeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dctbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dealsbeatsblackfriday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.detaliczny.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.discountbeatsbydre-us.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.discountbeatsstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dkbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drbeatsukmart.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdre-beats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeats-chen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeats-headphone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeats-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsbillig.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsdesale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsdiscount.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsforu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsretail2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatssale7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrebeatsuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdrefnac.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdreheadphonebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdreheadphonekey.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdreheadphonesusstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdremonster-beats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdremonsterdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drdreprobeatssale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-australia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-france.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-monster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-monsteraustralia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-monsterusa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-singapore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-singapore.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-singaporecheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-singaporecheap.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-solo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeats-studio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsaustralia-cheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsaustralia-cheap.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsbydreoutlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatscanada.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsdeutschland.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsforsaleus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsheadphones-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatshome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsoldes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsoutletstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatspill.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatssite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatssolocybermondaysale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatsstudio2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebeatstudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.drebyby.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dremonsterbeatsoutlets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dreprobeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dreprofy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.dtsell.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.earphonescheapest.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.ebuyheadphones.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.esbeatsbydrebuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.etheadphones.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.famosascalvas.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.findmybeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.fr-beatsbydrestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.francecasquebeatssolde.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.frcasquesbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.free-aa.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.free-sns.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.frishoes.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.gamebeforethegame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.getdrebeatssale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.gmnetworks.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.gobeatsye.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.gobuyonlinestore.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.goodsdunk.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphonepubs.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphones-cool.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphones-dre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.headphones-outlet-online.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.headphonesbeatsaudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.headphonesbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.headphoneses.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.headphoneshome.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphoneshotsales.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphonesol.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphonesretailer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.headphonessupply.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headphonezip.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.headset987.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.hellokittybeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.highbolt.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.highdefinitionbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.hipaa6020.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.hipzoom.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.honawalaan.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.hotbeatsonsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.hotmonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.hottestheadphonesonline.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.hrsaz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.ibeats-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.ibeatsbydre.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.ibeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.igoshopping.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.illianacomputerrecycling.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.imonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.incentivetravelgifts.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.ioffergift.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.islamiccenterofnewlondon.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.italiabeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.jkbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.kickshatchannel.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.kobbeatssbydredk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.kopfhorergunstigshop.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.leecountytimes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.lexuemei.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.lovebeatsdr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.lovemarca.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.luckyissue.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.lyzsxx.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.mairbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.makeeu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.mallheadphone.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.mbeats-tech.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.mbheadphone.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.micstl.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.mmonsterheadphones.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monbeats2013.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monster-beats-by-dr-dre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monster-beats-headphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats-cheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats-headphone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats-onsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats-solo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats-solo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats365buy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeats8beatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsalestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsau.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrdre-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrdre-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrdrecanada.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrdrestudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydre-nz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydre-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydre2015.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydreaustraliacheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrebilligde.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrefactory.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydrenew.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydres.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsbydreshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatscasques.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatscommunity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsdrdrecheap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsfactory.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsfinland.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsforsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsheadphone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsheadphones.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatshere.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsitaly.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsmall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsnegozi.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsonlinestoreuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsoutlet.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatspascher.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsru.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatssales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatssalg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsshops.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatsstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatssydneyaustralia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatstang.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatstienda.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbeatstudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterbydrebeat.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monstercasquebeatspascher.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monstercheapbeatss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterdrebeats-canada.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterdrebeats-usa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterdrebeats-usa.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterheadphone.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monsterproduct.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.monstersbeatbydres.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monstersdebea.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.monstershopcheapbeats.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.moreheadphones.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.ms4dre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.mybeatsbydrestudio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.mybeatsbydreuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.mybeatscheapbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.myferrariheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.namemybeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.neborder.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.negozimonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.negoziomonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.newbeatsblackfriday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.newbemany.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.newdrediscount.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.newestbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.newlysprung.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.newmonst1erbeatsto1re.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.newmonsterbeatsheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.newschristmasshopping.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.nflhotsalejerseys.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.nicesshop.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.offerairjordanlebron.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.officialbeatsbydreshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.officialbeatsbydrestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.officialdrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.officialheadphone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.ogameblog.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.onbeatsbydresale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.onlinemonsterbeatsonsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.onsalekey.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.onsaletrend.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.outletbeatsshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.pascherbeatsmonster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.paulsimon-music.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.perfectkickz.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.personeelsland.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.picknicekicks.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.pickshoesclothes.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.pillbeatsblackfridaysale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.pocketbiketrader.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.powerbeats2wireless.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.powerbeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.powerbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.promonsterbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.prostudiobeatscybersale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.rbsgr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.repsneakermall.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.repswing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.salebeatslasteststyle4you.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.saleblackfridaydrebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.salecheaphandbags.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.samebags.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.sanvaras.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.scnshop.cc` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.shoers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shoestop2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.shop-headphones.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shopbeatsdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shopbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shopcustomizedbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shopdrebeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shopmonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.shopping-days.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.shoppinguheadphones.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.sneaker666.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.sneakerpage.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.sneakerskick.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.solostudioksale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.soso7778.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.specialtyheadphones.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.spiritclubs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.straightouttasomewhere.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.studiobeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.sulwerphoto.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.sunglassessale2014.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.superearsenjoy.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.supplybestjerseys.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.sustainthesound.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.sverigebeatsbydrdre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.szcheapmonsterheadphones.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.szwinnertechnology.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.takegoto.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.the-monster-beats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.thebeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.thebeatsbydre.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.thebeatsheadphonesale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.theuab.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.topbeatsbydrdreoutlet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.topbeatsdealer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.topbeatsforsale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.tradevip1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.tteshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.ubnw.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.unstyle.us` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.usa-beatsbydreheadphonesonsale.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.v-has.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.vip-beats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.vipbeatsbydre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.vipheadphones.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.vipshoes2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.wasdj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.wholesale-exporter1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.wholesalediscountpurses.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.wholesalefine.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Apple/Beats | blackmatrix7:Beats | `.wholesaleonlinemart.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.worldcoinpay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Beats | blackmatrix7:Beats | `.yourmonsterbeats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.apple.com.akadns.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Apple/Developer | blackmatrix7:Developer | `.appleswift.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.appleworldwidedeveloper.hb-api.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.appleworldwidedeveloper.sc.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.calendarserver.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.carekit.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.cups.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.developerservices2.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.devimages-cdn.apple.com` | 待确认：后缀会吞并本库已有的 1 条精确规则（如 devimages-cdn.apple.com），改动需同时调整旧地址，暂不收 |
| Apple/Developer | blackmatrix7:Developer | `.devstreaming-cdn.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.foundationdb.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.macosforge.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.macruby.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.macruby.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.macruby.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.notary-submissions-prod.s3-accelerate.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Apple/Developer | blackmatrix7:Developer | `.notary-submissions-prod.s3.us-west-2.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Apple/Developer | blackmatrix7:Developer | `.p-events-delivery.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.playgrounds-cdn.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchandcare.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchkit.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchkit.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchkit.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchkit.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchkit.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.researchkit.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.servicetalk.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.swift.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.swiftui.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.swiftui.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.timestamp.apple.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.webkit.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.webkitgtk.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.webobjects.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.wpewebkit.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.apache.org` | 待确认：后缀会覆盖本库其他服务的规则 |
| Apple/Developer | blackmatrix7:Developer | `.debian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.elastic.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.elastic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.fontawesome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.gitlab.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.jetbra.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.jitpack.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.macosicons.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.medium.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.mvnrepository.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.openai.com` | 待确认：多个上游映射到不同服务（Microsoft/Copilot / Apple/Developer） |
| Apple/Developer | blackmatrix7:Developer | `.postman-echo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.python.org` | 待确认：多个上游映射到不同服务（Apple/Developer / Developer/Python） |
| Apple/Developer | blackmatrix7:Developer | `.quay.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.redhat.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.sourcegraph.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.spring.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.spring.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | blackmatrix7:Developer | `.unpkg.com` | 不收：公共基础设施，非该服务专属 |
| Apple/Developer | ACL4SSR:Developer | `.apache.org` | 待确认：后缀会覆盖本库其他服务的规则 |
| Apple/Developer | ACL4SSR:Developer | `.elastic.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.elastic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.gitlab.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.jitpack.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.medium.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.mvnrepository.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.neon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.quay.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.redhat.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.sourcegraph.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.spring.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Apple/Developer | ACL4SSR:Developer | `.spring.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.17swan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.37swan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.91.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.911dns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.911dns.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.aicdn.work` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.aipage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.aiqicha.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.aiqicha.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.apollo-platform.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.apollo-share.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baeapps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baetyl.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-1img.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-2img.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-3img.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-bank.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-bank.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-cdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-cdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-int.com` | 待确认：百度内部域，用途待核 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-itm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu-tech.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Baidu | blackmatrix7:Baidu | `.baidu.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidu.mobi` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidubce.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidubce.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidubce.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidubcr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Baidu | blackmatrix7:Baidu | `.baidubos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiducloudapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduhui.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidupcs.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidupcs.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baidupcs.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduux.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduwaf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduwebgame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduxiaodai.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduxiaodai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyangguang.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyuncdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyuncdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyuncdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyundns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyundns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baiduyunwaf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baifae.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baihangbao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baihangbao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baihangdai.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baihangdai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baijincdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.baijincdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bakshifen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bce-cdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bce-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bce-cdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bceapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcedns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcedns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcedns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcedocument.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcehost.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcehosts.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bceidaas.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bceimg.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bceimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcelive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcevod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bcewaf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bchdemo.site` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdbae.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdcloudapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bddns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdeceimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdstatic.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdtjrcv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bduapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdycdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdycdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdycdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdydns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdydns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdymkt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdysite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bdysites.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bfe-networks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.bfe-networks.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.chuanke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.cloud-control.top` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.clouda.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.cloudajs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.content4ads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.daoru.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.data-schema.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dlnel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dlnel.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dmhmusic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dnsproxy.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dnsproxy.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.du-xiaomai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duapp-preview.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duapps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dulife.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dulightapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dumall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dusdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dusdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dusdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dushifen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duxiaomai.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duxuetang.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.duxuetang.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.dwz.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.estrongs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.eyoubaidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.fhldns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.fhldns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.fhldns.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.fhldns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.game-client.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.haluan2u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hao123.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hao123img.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Baidu | blackmatrix7:Baidu | `.hao222.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hao222.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.haokan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hiapk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hongmeiti.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hongmeiti.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hongmeiti.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.hongmeiti.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.huoyanyunying.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.ja-cloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jingling.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jomocdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jomocdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jomodns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jomodns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jomodns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.jpaas.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.kanduoduo.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.lasmasas.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.micro-game-client.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.mipcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.mipengine.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.mipengine.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.mipplan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.mipplan.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.nhmuni.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.nuomi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.oasesalliance.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.oortos.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openintelliedge.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.openrasp.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.paddlepaddle.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.popincdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.pubbcsapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.qianqian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.qxllq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.sanguows.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.searchcraft.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.sg.work` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.siteapp-static.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.smartapps.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.submusic.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.swan366.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.taihe.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| China/Baidu | blackmatrix7:Baidu | `.tieba.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.tiebaimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.tradaquan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.ttplayer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.umaz.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.videomind.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.videomind.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.videomind.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.vplay8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.webgamehome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.wenku.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.wshifen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.wssanguo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.xianfae.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.xiaodutv.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.xiaodutv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.xiaoduzaijia.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.xiaoduzaijia.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.xinzhi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yeyingkf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn10.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjs-cdn9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yjsops.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.youyou.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.youyou001.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu-cdn-dnssec.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu-cdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu-dns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu-dns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu-test.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasucdn.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasucdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasudns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasudns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasupreview.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.yunjiasussl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.zuoyebang.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.zuoyebang.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | blackmatrix7:Baidu | `.zybang.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | ACL4SSR:Baidu | `.baidu.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Baidu | ACL4SSR:Baidu | `.baidubcr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Baidu | ACL4SSR:Baidu | `.hao123img.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Baidu | ACL4SSR:Baidu | `.jomodns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Baidu | ACL4SSR:Baidu | `.yunjiasu-cdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `als.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `cdn.hiphotos.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `crab.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `dlswbr.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `feed-image.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `gomediago.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `gsp0.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `hmma.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `miaowu.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `mobads-log.baidu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `mobads.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `nsclick.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `tb.himg.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `tbmsg.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `tiebac.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `tiebapic.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/BaiduTieba | blackmatrix7:BaiDuTieBa | `.tieba.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.2333333333333.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.365yg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.activity-zhendingtech.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.activitybyte.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.aigcarena.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.aihst8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.amemv.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.amemv.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.artistrylab.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.baike.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bcy.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bcyimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bdactivity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bdgslb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bdxiguaimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bdxiguastatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bdxiguavod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.betastar.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bqtalk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.buydouke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byte-ticket.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byteac.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byteactivity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byteapk.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byteapk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytecdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytecdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytecdntp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byted.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedance.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedance.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedanceapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedanceoss.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedancevod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedns1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytedns2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byteeffecttos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytefcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytefcdnrd.com` | 待确认：多个上游映射到不同服务（China/ByteDance / Media/Douyu） |
| China/ByteDance | blackmatrix7:ByteDance | `.bytegslb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytelb.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytelove.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytemaimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytesfield.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytesmanager.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytesyscdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytetcc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.byteurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytexservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.capturetheflag.fun` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.cdn-build.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.cdn-build.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.cdndns1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.cdndns2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.changdunovel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.cookicut.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.csjplatform.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dailygn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dcarapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dcarimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dcarlive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dcarstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dcarvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dcdapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dongchedi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dongchediapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dou.top` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.doubao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinact.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinclips.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinec.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinhanyu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinmusicclips.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinmusicvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinshortvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.douyinvideo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dymusictape.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dymusicvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dyshortvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.dyvideotape.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ecom-lightapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ecombdapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ecombdimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ecombdstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ecombdvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.faceu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.faceu.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.faceu.mobi` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.faceu.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqiecopyright.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqieopen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqieopenpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqieopenstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqieopenvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqiesdk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqiesdkpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqiesdkstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fanqiesdkvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.feelgood.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.feiliao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovel-op.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovelim.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovelop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovelpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovelstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fqnovelvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.fullluckcalendar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.gogokid.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.gogokid.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.goodluckcalendar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.goofy-edge.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.healthybaike.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.heycan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hijackorg.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonvideo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonvideo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonzb.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonzb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.hotsoonzb.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huaxiong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshancdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshangroup.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanlive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanparty.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshante8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanvideo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanvideo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanxiaoshipin.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanxiaoshipin.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanzhibo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.huoshanzhibo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.icphoto.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.idouyinpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.idouyinstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.iesdouyin.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshs.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshs.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshuodong.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshuodong.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshuoshan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshuoshan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ieshuoshan.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ihaohaoxuexi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ihst8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ihuoshanimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ihuoshanvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.inluckcalendar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ixgvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jinritemai-inc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jinritemai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jinritoutiao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jiyi.biz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jiyi.top` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jiyunhudong.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jiyunhudong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jiyunhudong.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jokecommunity.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jokecommunity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jokecommunity.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jstti.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.jtamac.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.juejin.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.juejin.im` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.juliangyinqing.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.juliangyinqing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.juliangyinqing.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.knightedge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.kolbuyer.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.kspkg.com` | 待确认：多个上游映射到不同服务（China/ByteDance / China/Kuaishou） |
| China/ByteDance | blackmatrix7:ByteDance | `.lingovalley-cdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.luckforcalendar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.luckincalendar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.luckycalendar.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.maidouke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.marscode.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.mobilelegends.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.moonton.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.muyewx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ndcpp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihancommunity.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihancommunity.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.neihancommunity.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihandiantai.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihandiantai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihandiantai.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihanshequ.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.neihanshequ.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.nhlink.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.nhurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.novelfm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.novelfmpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.novelfmstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.novelfmvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.nvsgames.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.oceanengine.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.oceanengine.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| China/ByteDance | blackmatrix7:ByteDance | `.oortgslb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pacmantwo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pangle.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pangolin-dsp-toutiao-b.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pangolin-dsp-toutiao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pangolin-sdk-toutiao-b.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pangolin-sdk-toutiao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pangolin-sdk-toutiao1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.panplayable-toutiao-b.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.panplayable-toutiao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pglstatp-toutiao-b.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pglstatp-toutiao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.pipix.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.qmoji.mobi` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.qmoji.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.qwconnect.top` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.qznovelpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.qznovelstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.qznovelvod.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ribaoapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ribaocdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.samasty.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.semi.design` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.shoppingads.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.smartisan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.smartisan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.smartisanos.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.smartisanos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.tekkenthree.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.temaiapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.tetrisone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.tiquality.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.tiquality.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toscdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiao11.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiao12.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiao13.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiao14.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiao15.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaocdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaocloud.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaocloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaocloud.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaohao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaohao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaohao.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaohao.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaoimg.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaoimg.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaojisu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaolite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaolite1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaolite2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaopage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaoribao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaoribao.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaowap.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaowap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.toutiaowap.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.trae.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ttbyte.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ttbyte.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.ttbyte.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ttjisu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ugapk.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ugapk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ugh5.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ugsdk.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ugurl.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ugurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ulikecam.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ulikecam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ulikecam.mobi` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ulikecam.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.varchserverqa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.vireala.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.vireala.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.visactor.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.volcdem.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.volceapplog.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.volcsirius.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.woaihuoshan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.wohst8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.wtturl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.wukong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.wukongwenda.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.wukongwenda.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xiguaapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xiguaapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xiguashipin.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xiguashipin.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xiguavideo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xiguavideo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.xitu.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.yhgfb-cn-static.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.youdianyisi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.yueantech.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijiecdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijiecdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijiecdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijieimg.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijieimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijieimg.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijieurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijieurl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijieurl.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijiewap.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijiewap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zijiewap.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ByteDance | blackmatrix7:ByteDance | `.zilrms.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ziyrta.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zjbyte.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zjbyte.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zjgslb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zjurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zlinkurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.zlinkurl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.bytehwm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.ibytedapm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | blackmatrix7:ByteDance | `.idouyinvod.com` | 待确认：多个上游映射到不同服务（China/ByteDance / Media/Douyin） |
| China/ByteDance | ACL4SSR:ByteDance | `.bdxiguaimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.bdxiguastatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.bytexservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.feelgood.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.feiliao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.ibytedapm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.kspkg.com` | 待确认：多个上游映射到不同服务（China/ByteDance / China/Kuaishou） |
| China/ByteDance | ACL4SSR:ByteDance | `.toutiao13.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.toutiaocloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.toutiaohao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.toutiaohao.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.toutiaopage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.wukong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ByteDance | ACL4SSR:ByteDance | `.zijieimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Cainiao | blackmatrix7:CaiNiao | `.56che.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Cainiao | blackmatrix7:CaiNiao | `.cainiao-inc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Cainiao | blackmatrix7:CaiNiao | `.cainiao-inc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Cainiao | blackmatrix7:CaiNiao | `.cainiaoyizhan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Cainiao | blackmatrix7:CaiNiao | `.xiaog.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.10086kuaixiu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.12530.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.andfx.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.andfx.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.chinamobiledevice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cmccb2b.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cmdcl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cmdcxls.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cmecloud.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cmicrwx.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cmpassport.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.cxzx10086.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.ecpan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.fetion-portal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.fetionpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.fxltsbl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.lovev.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.lovev.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.migucc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.migucdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.migufm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.migugk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.migutv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.miguvideo.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.mmarket.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.mmarket6.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.monternet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.warmchina121.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaMobile | blackmatrix7:ChinaMobile | `.zdsdp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.95572.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| China/ChinaRail | blackmatrix7:12306 | `.china-ric.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| China/ChinaRail | blackmatrix7:12306 | `.crct.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.cre.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.crecc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.creip.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.crscl.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.gzrailway.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.nntlj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.peoplerail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.rails.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaRail | blackmatrix7:12306 | `.tdpress.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.01058511989.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.10000.gd.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.189jk.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.189qas.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.21cn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.21cnentmail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.21cnimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.21cnsales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.360sides.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.360sides.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.360sides.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.4008100800.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.8009900800.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.bnet.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.chinabnet.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.chinatelecom.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.chinatelecom.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.chinatelecomglobal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.chntel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctcdn.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctcdn.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctdns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctdns.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctdns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctdns.org` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctexcel.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctexcel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctexcel.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctexcel.fr` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctexcel.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.cthcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.cthcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.cthcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctid.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctlcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctlcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctlcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctmcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctmcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctmcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctrdc.com.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctxcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctxcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctxcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctycdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctycdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctycdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctycdn.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctycdn.org` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyun.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyun.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyunapi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyunbdcsc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyuncdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyuncdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctyuncdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctzcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctzcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ctzcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.gd12349.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.gdbnet.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.gddc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.gdtel.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.guangzhou.gd.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.id6.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.iptv.gd.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.iwuyou189.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.iwuyou189.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.pzclub.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.szny189.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.vnet.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.wuyou189.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.wuyou189.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.ycy100.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaTelecom | blackmatrix7:ChinaTelecom | `.yichuangyun.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.10010.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.10010.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.17wo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.chinaunicom.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.chinaunicombidding.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.chinaunicomglobal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.cu5gaia.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.cu5gaia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.cuecp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.cupb.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.e-engine.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.gd10010.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.gd116114.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.gd165.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.gnoc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.mucfc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.mychinaunicom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.unicomgd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.unicompayment.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.unicompayment.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.unicompayment.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.unicompayment.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.unimip.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.wo-link.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.wobaif.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/ChinaUnicom | blackmatrix7:ChinaUnicom | `.wom186.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.ele.to` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.eleme.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.eleme.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.eleme.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.elemecdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.fengniaopaotui.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.fengniaozhongbao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.xingxuanwaimai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.xyzele.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Eleme | blackmatrix7:Eleme | `.youcaishop.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.abhouses.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.agconnect.link` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.aicccloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.androidga.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.apifabric.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.apifabric.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.apifabric.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.attendees.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.attendees.link` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.bescloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.besclouds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.bisheng.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.bishengcompiler.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc1.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc2.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc3.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc5.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc6.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc7.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwc7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cdnhwcibv122.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.cloudnet-ecloud.com.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.cloudnetb2b.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.dbank.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.dbankcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.dbankcloud.asia` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.dbankedge.asia` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.dcia.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.devui.design` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.ewindcloud.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneec.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneec.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneec3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneec4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneec5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneec7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.gneeccloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.goldenear.club` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hc-cdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hiascend.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hiascend.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hiclc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hisilicon.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huawei.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiacad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweicloudapis.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweicloudlive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweicloudsite.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweicloudsite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweicloudwaf.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweicloudwaf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweidevice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweielab.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.huaweiief.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiief.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiita.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiita.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweils.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweimarine.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweirtc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweirtc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweisafedns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweisafedns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweisafehub.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweishop.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweisre.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweisre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweistatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiyun.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.huaweiyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwad.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwccpc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwccpc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwcloudlive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds-dns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds-dns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds-dns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.mobi` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwclouds.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwcloudsite.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwcloudsite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwcloudtest.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwcloudvis.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwcloudvis.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwgis.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwgis.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwht.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwht.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwitsm.com.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.hwlchain.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.hwmap.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.hwocloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwpan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwtelcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.hwtrip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.imc-oneaccess.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.imcapptest.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.italentclc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.livehwc3.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.mindspore.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.msg5.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhuaweicloud.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhuaweicloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwcloudlive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwclouds.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwclouds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwclouds.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.myhwclouds.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.openarkcompiler.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.openharmonyproject.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.owsgo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.pmallstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.powerapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.powerapp.com.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Huawei | blackmatrix7:Huawei | `.powerapp.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.router-hwtest.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.router-test.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.saasops.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.smartcom.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.speedvr.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.teleows.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.vmall-hw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | blackmatrix7:Huawei | `.vrbt.mobi` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | ACL4SSR:HuaWei | `.huawei.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Huawei | ACL4SSR:HuaWei | `.huaweishop.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Huawei | ACL4SSR:HuaWei | `.hwccpc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.00y9334535.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.027g3nkf40.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.02a5ji7vso.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.02pew65z89.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.04075k2xgr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.04qfw7m68o.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.04r0e3w2ac.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.055e8qn69j.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.08958e44r8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.09p9z7d1h8.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.0e91wut86c.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.0l23f6i4e8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.0np1ydukvn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.0s73o26p67.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.10p07v10o5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.12py879p9p.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1601sy4ge0.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.17l18w9s1z.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1845p3hr95.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.18t0f515a3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1blx503444.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1dw9r53h79.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1gdoutian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1jh3a5806i.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1mdoutian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1n1v97c96h.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1r0zwootq4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1sw12mvkbp.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.1w1w314c71.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.21fv52efm1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.25q7ekcc67.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.267pd1841t.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.2e56m039tk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.2l4938221x.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.2mpq9iu440.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.2v9t3xf9z2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.2z96vx20bx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.31062gs7f9.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.32974z0361.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.37x4kf0q4n.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.39nj8382uq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.3m099cey43.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.3x6gr4f829.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.3ywepvs8n1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.4000066666.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.44iuno85gr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.4687794fd9.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.46ny920931.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.47oupy0408.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.49r5eoqrd2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.4c5p021888.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.4do71q84l1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.4s4c0dw764.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.4u1mx79nlw.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.5026p06ot6.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.506u5nf5j5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.518h48fwg6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.52yitian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.56nb6oo06g.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.57273vy9x0.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.5dgbgv941b.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.5ka30l5885.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.5tjps9c62j.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.5uec9e3sj2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6000f6l4n8.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.64oak78y99.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.64ptd74095.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.666kuaishou.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.666kuaishou.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.671992tc08.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6gz6h1ze8r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6p7q8c3oa4.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6twrte12ft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6u9muvn94m.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6x69f31vso.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6za0l6fjl0.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.6zy37f4df2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.70gm27345d.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.70pf2fj3sd.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7217kf2961.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.72h6hn4r3e.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7534w8m16e.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.767qkdj34u.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.77cr0ip236.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.782e2u6m99.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7bip9h1k5s.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7eo8cc932r.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7h1fg6b6kd.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7rz37dp998.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.7wx3675l72.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.833k5u23mb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.83iiq501o2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.83mo7n9giq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.84460yhh7t.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8ft6h20ivn.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8gn2i0i5fc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8h15725mm7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8hy7q32i4q.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8k5lu58221.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8rlq38736p.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.8u7q5l9gox.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.91tm45tzyb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.92oz46nne1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.949047l1jr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.9574528ue9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.97lrf0l3xa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.9823f7b9o6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.994t7px765.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.9khc0iv5n7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.9m7v44974i.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.9nj563358x.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.9qd0wul789.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.a1t2w1lzfr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aarkpbkc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aatcmdvi.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.acfun.com` | 待确认：多个上游映射到不同服务（Media/AcFun / China/Kuaishou） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.acfun.tv` | 待确认：多个上游映射到不同服务（Media/AcFun / China/Kuaishou） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.acfunchina.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.acfunchina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.acfunchina.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.acguxhda.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.adkwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.adukwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aievsge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aikgmgre.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aiwvegax.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.amzqazc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ao3yiqag7zc8za.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ap4r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.apiqecz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.apmsecbg.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aqawzxeg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aqcmgvxk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aqigxaxv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aqvx8mcr392mv7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.aspqypmw.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.at7790s887.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.auqscfmk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.auqsipfm.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.avec6ua79dc6.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.avgroft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ax8dm212f0.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ayeucefm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.azmtszpk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.b1cjcgy8s2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.b55weik1d4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.b5nngc6zmt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.bh8cg18i96.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.btei6pis99.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.btzgamepkg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c052kzyp55.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c0f1lk250w.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c4sy726by8.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c54sauo3y85m2g.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c631dlc0br.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c72a775z36.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.c8uixr96iv79.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ca9ce6rv872ce1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.camreizuxphd.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.catus.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.catuscdn.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ceawgez.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ch6k5zd77f.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ciaxkzxy.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cktqeiau.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ckvmrtfg.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ckweax9zn5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.comsazms.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.coz9uiesr5zv6.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cozdyez2ap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cpvatgkx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cqgewerv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cswqvzh.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ctipckcx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cvpyqih.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cwitxoakk98d.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cwouzcmp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cxgaugrv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.cyktqdrp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.d37hw752kt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.dianmiao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.diyiyt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.doutianshequ.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.dqf14u8573.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.e1evh0lp4n.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.e84p8174c7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.e9x51y8t91.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ec07yxgd11.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eckgxbfa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eckwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eczuafam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.egpctiz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.egqkxzd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eguqwhvg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ekmic873o6vkza.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eksoi7mwa4fa27.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.emzexzfp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eorygadw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eqoavtbu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.er8gmvwi54p5x1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ercoabv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.esm8u7oe9ci5.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.etoote.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.etoote.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.etoote.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.etoote.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.etwgzkce.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.evgezphv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.exgpykzm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.eyzeafp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ezyotkp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.fast666ioceywit93h8a.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.fdh6up750n.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.g55m94b1za.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gatymciu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gdi5ap2ikn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ge3rge43r6.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gestagpu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gkrpgtee.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gomvyxvm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.goxytrbz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gpmycez.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gpuztrvt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gpxiv5kew4mvk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gqprgkr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gqzewmsk8yma18.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gr3xuaov74khb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gskwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gtrukxeo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gtwrmdxo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.guczkbdq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gvcr9zaemdzh.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gvmocpc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gvwyuik.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gwkvepgc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.gxgwuxe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.hkg3g299r4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.hmx3556y0o.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.i77p94y6yi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iaocwbk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.icomuimi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.icqmwrhm.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iemouepk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ieqkypcq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ifkz256x3p.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iirpwigs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ikqtcbva.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ikuaiying.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ikvoaxzw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.inkuai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.inkwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ioikypzw.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iotmrvr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ipqcrhf.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.itakutf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ivaoqph.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ivqamtkr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iwecxafv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ixzgkzps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iyoimar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.izetvetv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.iztigcpk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.j881p924q2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.k8azeicxy4idx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ke6payux9q4pih.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.keouaxbw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kgrestrg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kkuryat.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kmpwgxzy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kmvxwedy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.koagzrxt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.korqqr1l13.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kortatb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kotaqkew.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kpxmsbtw.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kqpgstxx.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.krioqxi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.krzwymfr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kskwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ksmq5a9kxzmr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kspkg.com` | 待确认：多个上游映射到不同服务（China/ByteDance / China/Kuaishou） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kstv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ksurl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ktovztie.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai-ying.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai-ying.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666aa8e43gomqhzeg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666bj7tu65rkdz82.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666bjeve6ks43qyw4vc8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666bjs3gsymi6v4h5pz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666e9rqs5wumk7at3.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666gki3osg54rx7a.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666gkq3semv1r34.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666i4rmp7c5i16hb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666kysktrxmwici27.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666m6vgmorxw77vb5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666ogv754urmpb4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666trqtauks5ht6x.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuai666vs5aq9o3ytdgp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaiads.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaiads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaiapps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishou.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishouapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishouapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishouapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishouapps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishougroup.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaishouzt.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaizhaogong.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kuaizhaogong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kv6om4zs5i47.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kvamerfx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kvrmicit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwai-group.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwai-pro.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwai.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwai.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwai666.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiad.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiadapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiadapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiads.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaibusiness.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaibusiness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaicdnx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaie65eu4gvs1943.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiekow98icxsp7fz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiesovc9xgzfcmt.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaigroup.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwailai.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwailai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwailala.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwailala.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwailine.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwairga8upiycbiv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwairia4qs5e76v52z.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwairpoewaum3s9z41.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwairr9aw56vso581r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaisczway7r4tz7m8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaishou.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaishouapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaishouapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaishouapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaitalk.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaitalk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaitv.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaitv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiww7t3qi8x217.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiying.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiying.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaiymx64war5a7f.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaizt.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwaizt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kwxpobrw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kxkzrcke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kxstykrgx8z3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kyubwsx1g5.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.kzrqicae.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.l799vk4qe2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.las-tech.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.live-voip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.m3mk7nyo17.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.m4vmsozi62ifz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.m6tza3ip7x8zr1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.m7686d7aw5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.m9c7ayme59tp.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.meiwpkpu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.meu95otw4967t.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mezamca.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mgaqehzm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mgcmehzt.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mgryekby.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.miawycxs.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mitpgxvm.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mki7rxcwmfe7c.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mok8uptsmk19.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mrqoxfvs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ms7caryw5i48t.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mt22q4s3w5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mtgmcim.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mulightapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mvmaster.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mvopri5ac153.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mvorgexv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mwquicio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mxeosbvt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mytqwpe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mzksgmex.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.mzyispmc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.nt7fck19y3.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.o014148q7p.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.o5zyk9vu2d.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.o790l1uw6q.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.oayqwkhg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ocwuaibq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.oepamvxq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ogaqcbfi.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ogivzztz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ogsoyxg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ogxeidiv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.omgaixm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.onyy255q8c.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.opuzswk5tbt25.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.originpic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.orvaegao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.orzoupri.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.osf5xep778.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.oskwai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.oskwai.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.otcaumiu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.otqyzk7mx2t8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ovaqrzcw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ovcgegxa.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ove3bi5rpn.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ox5tis8cm7zg82.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.oygteapq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ozmvpbhc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ozouckzr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.p0kc9ym05p.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.p24p75149p.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.p33t5y8b97.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.p4ws8zptrrdc6.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.p4wtpoqzihi8v.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.po7ryumvkx34.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.powpegxw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ppcwzebv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.pqyvzr56aceitx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ptmezkgg.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.pvacegurmbz3e.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.pxtzirma.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.pyral07m8m.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.q49d4486xg.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.q4yvu50kh2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.q7kyzxq4nj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.q89850n302.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qae3orq9we9t7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qaeczbxr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qazwobdu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qeoagphm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qeopzvgm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qeyopxb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qg3oed7882.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qgswvza.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qixayrvo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qpmwg68cre9pci.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qq3xkm64kavh.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qqcrvpv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qqkwsitu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qstkizve.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qsxezgai.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qtqsaadp.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qtsyzfc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.quqxphdm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.quzwamx.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qxmewmgr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qxqkeak.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qxqtwmgz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.qy7v7nn96e.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.r61lsi5tje.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.r6d7345371.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.r75y8c2628.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.r79xqa8r7e93.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rakpqgk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rawpic.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.reqgvheo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rgaxobcs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rgezppvk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rgzxraiu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rkrcemei.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ro8qwpaikd4kx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rokxyecc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rotiyfhp.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rquyzhda.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rrtoibg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rvgyckhp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rwrvthca.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rx4wiug6ec6r.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rxykamto.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rzmoizmk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.rzsuetrx.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.s3she5k7sm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.s57o79552f.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.saoztfii.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.scowqbfk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.sgcqscgu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.sgrsvakz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.shuimoo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.siozqkt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.smsvifv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.srcqeece.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ssixvo9gaybkp5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ssrcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ssscdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.stozxmveui4pvr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.sturmdcp.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.svk3o97xmyid93.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.svqsokp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.swq242xc54.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.swrtxtb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.sxwao4zi6dgp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.syc738gtwihc2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.t8703hd304.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tanbj7wflr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tatiqrf.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tc471cyhud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tegvzpvz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.teuxipet.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tewsiext.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tgxuwgdi.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tiqakcrxmyca6i.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tkqpggvx.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tmyirick.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.towyzcxc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.trtquxro.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tsarufaq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tsxgedz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ttqiadar.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ttvmexmk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tu54o7863tbf6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tvuctgze.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.twz1t32lzy.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tytgigty.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tzgamepkg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tzgkuci.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.tzmpqcfr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.u3l120di51.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.u3v1adybl4.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.u8164i46a4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.u8yb16b993.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uakwezgc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uaomprvw.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uctwydx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ugtemfeu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ukve4smo9gapv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.umaszdc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.umpxkvtt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uoevtxmx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uomrcipa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.upeaoktc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.urmuyhz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.urpwcei.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.urq7wvyumzfdi5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.urwkcgpt.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.utowekcr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.utuqafcr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.utvmuvpi.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uucqrdmk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uvlv75moy8.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uw36gicu5xav.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uyiqggpa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uzkqymgs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.uzosibzk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.v0668tm614.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.v3kyo4wb8i.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.v6eq34ykhek5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.v84z6a854d.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.v8a5rasf64.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.v9022f162g.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vacepcvu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vevsmize.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vg89qeas3xagd.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.video-voip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vk6oqcevmd1a.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vkrtzzc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vosvmamt.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vqskrzmq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vsmquvds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vvhcwpddaa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vycxvgmk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.vztkoegc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.w03voavpa5.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.w0x9r0k2l1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.w2n5cu58rn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.waxsivk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wemagfmp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wexguivq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wmgurt9zka425.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.woaiyt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wodeyt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wqszwhf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wqzsc36ou356m.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wseqtza.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wtg7ew8cvzxbk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wvkygvmu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wvmrczc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wvxkezhg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wweuzgtp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wxivzhvp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wygkmitk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.wytracir.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.x1047xv8b4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.x3a37ynn2n.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.x93r91l460.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.x9gc3siwevbpc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xacpubfs.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xauwvhgt.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xca551hgxm.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xcmwqdvc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xcukezmr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xfr3u4lz94.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xhw81pr263.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xk41v506m7.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xkaczxv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xkgiwdey.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xkoeccrq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xmgouemc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xogekfb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xoqeyeti.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xpsy3q9e5kr4.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xqtzigc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xqvxifvk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xresgrbw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xrxukegi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xtqarzip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xuezozx.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xuzpazms.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xvizubkg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xvuikerk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xvwprdk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.xwuorvhz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.y2374050fo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.y4rwk6v8s41kr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.y66b1pi5re.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.y70qeg6506.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.y8kj95k62v.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yd43s2q51b.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yeoebyevhq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yiqihuihui.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yiqioffice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yiqixie.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ykazgima.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ykmxemho.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ykugyph.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yqmoybz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yqtkgzbk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ytsexrb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ywputxks.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.ywvzxeau.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yx8tya36v8bp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yxepqcbc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yxixy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.yxzcemet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.z3145x0367.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.z4gwsoqmcvxt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.z82a3814j5.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.z8cqv59kh3ip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.za8g1nx4ft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zasyuhkq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zaucyih.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zawomkv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zcawuhvr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zgtzqvk.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zgvmxma.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zo5yap5sdc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zosurrdc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zotrppzv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zotumgxr.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zpwamdew.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zrpwxgp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zsciupd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zswpqfep.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zswyprkq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zvryuq7xg31x5g.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zwaztizp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Kuaishou | blackmatrix7:KuaiShou | `.zygvqivs.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Kuaishou | ACL4SSR:Kuaishou | `.kuaishou.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/OPPO | blackmatrix7:OPPO | `.aibreeno.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.andes.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.andesbrain.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.andesclouds.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.breenomeet.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.coloros.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.familyincloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.fenzijr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.finzfin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.finzjr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.heytap.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.heytapcloud.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.heytapcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.heytapugc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.ibreeno.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.keke.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.myoas.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.myoas.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.nearme.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.omeet.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.opdwz.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oplustrust.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppo.mobi` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/OPPO | blackmatrix7:OPPO | `.oppodataintel.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppodigital.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppodigital.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppoer.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppoer.me` | 待确认：多个上游映射到不同服务（China/OPPO / China/OPPO-System） |
| China/OPPO | blackmatrix7:OPPO | `.oppofind.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.oppopay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.opposales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.opposhop.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.ortc.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.realme.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.realmebbs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.realmeservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.sj6rgxtjg3tmb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.vayol.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.wanyol.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.xiaobool.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO | blackmatrix7:OPPO | `.zeku.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OPPO-System | ACL4SSR:Heytap | `.oppoer.me` | 待确认：多个上游映射到不同服务（China/OPPO / China/OPPO-System） |
| China/OnePlus | blackmatrix7:OnePlus | `.h2os.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OnePlus | blackmatrix7:OnePlus | `.oneplusbbs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/OnePlus | blackmatrix7:OnePlus | `.oneplusmobile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.feng1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.fslinker.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.hbjia.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.rongechain.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf-express.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf-intra-city.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf-jf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf-saas.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf-saas.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf-saas.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sf.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sfair.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sfbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/SFExpress | blackmatrix7:SFExpress | `.sfcar.hk` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/SFExpress | blackmatrix7:SFExpress | `.sffix.cn` | 待确认：用途与归属未知 |
| China/SFExpress | blackmatrix7:SFExpress | `.sfgy.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Tencent | ACL4SSR:Tencent | `.gcloudsvcs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Tencent | ACL4SSR:Tencent | `.myqcloud.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Tencent | ACL4SSR:Tencent | `.qq.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Tencent | ACL4SSR:Tencent | `.qqurl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Tencent | ACL4SSR:Tencent | `.smtcdns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Tencent | ACL4SSR:Tencent | `.smtcdns.net` | 待确认：多个上游映射到不同服务（Media/Bilibili / China/Tencent） |
| China/Tencent | ACL4SSR:Tencent | `.tencent.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| China/Tencent | ACL4SSR:Tencent | `.tencentmind.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Tencent | ACL4SSR:Tencent | `.weiyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.bbk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.bbktel.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.funtouchos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.gdbbk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.vivo.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.vivosjpt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.vivotc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.vmic.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Vivo | blackmatrix7:Vivo | `.vsearch.club` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `ixav-cse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `miav-cse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `miui-fxcse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `qsb.browser.miui.srv` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `rom.pt.miui.srv` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `sdkconf.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:MIUIPrivacy | `tmfsdk.m.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.408399.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.408399.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.816798.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.account-cn.huami.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.addatachain.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.airstar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.airstarfinance.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.aleenote.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.aleenote.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.alibiji.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.alinotes.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.aos-incentive.huami.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.api-aos-cnbj6.huami.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.api-mifit-cn.huami.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.api-mifit.huami.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.app-analytics-cn.huami.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.duokanbox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.facephoto.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.fe-cdn.huami.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.fe-static.huami.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.growth.ai.srv` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.heihei.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.hongmi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.i3ciebwk6ixfb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.kewucool.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.kssdata-yz1.kuaipandata.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.kssdata-yz2-lt.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.kssdata-yz2.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.kssm.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.kssv-w-yz01.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.leijun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.m3-cloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mgslb.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mgslb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mgslb.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mgslb.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-ae.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-ae.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-ae.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-ae.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-cache.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-customer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-dun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-img1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-img2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-img3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-img4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-img5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi-static.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi0.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mi1.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miav-cse.avlyun.com` | 未判定 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.micoce.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.micode.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.micode.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.micode.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mieco.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.migames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mij.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mijia.tech` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mijiayoupin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mikge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miliao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.milliant.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mios.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mios.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miot-spec.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mipush.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miredian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miren.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.misrm.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.misrm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.misrm.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.misrm.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mitalk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mitvos.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miui-fxcse.avlyun.com` | 未判定 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miui.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.mixinshe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.miyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.openvela.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.peijian.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.qinghedaxue.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.qsb.browser.miui.srv` | 未判定 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.res.mi.baidu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.shunwei.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.singapore01.kuaipandata.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.sodajs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.store-cdn.huami.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.thumb-yz01.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.thumb-yz02.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.thumb-yz69.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.thumb-yz96.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.timipc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.tj1-miui-bn-stage01.kscn` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | blackmatrix7:XiaoMi | `.wali.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaoaiassist.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaoaiscan.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaoaisound.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomi.open.qingting.fm` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomi.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomicache.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomicorp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomicorp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomicorp.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomicorp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomidns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomidns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomidns.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomidns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomiinc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomiinc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomiinc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomiinc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomimimo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomimobile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaominr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomiprint.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomisa.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomisa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomisa.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomisa.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomiwear.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xiaomixiaoai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.xlaomi.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.youpin.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.youpin.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | blackmatrix7:XiaoMi | `.zhutidasai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `ixav-cse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `miui-fxcse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `sdkconf.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `miav-cse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `tmfsdk.m.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `miui-fxcse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `sdkconf.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `sdkconf.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `miav-cse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `ixav-cse.avlyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `qsb.browser.miui.srv` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xiaomi | ACL4SSR:MIUIPrivacy | `rom.pt.miui.srv` | 不收：DNS 返回 NXDOMAIN（失效） |
| China/Xunlei | blackmatrix7:Xunlei | `.00cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.155.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.2sonar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.8uri.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.falconalliance.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.fontong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.geilijiasu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.geilijiasu.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.gigaget.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.kankan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.kuaipan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.n0808.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.neoimaging.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.newvr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.p2cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.sjzhushou.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.szxlxzb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.thundercdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xbase.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xbase.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xcloudbase.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xlisp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xlpan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xlyouxi.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | blackmatrix7:Xunlei | `.xunlei.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | ACL4SSR:Xunlei | `.00cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | ACL4SSR:Xunlei | `.kankan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | ACL4SSR:Xunlei | `.p2cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| China/Xunlei | ACL4SSR:Xunlei | `.thundercdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/DigitalOcean | blackmatrix7:DigitalOcean | `.digitaloceanspaces.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/DigitalOcean | blackmatrix7:DigitalOcean | `.nginxconfig.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.codei.sh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.codeish.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.codeish.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.heroku-app.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.heroku-charge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.heroku.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.heroku.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.herokuapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.herokucharge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Heroku | blackmatrix7:Heroku | `.herokussl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.a1cbafa5ea9a6480cb8e9ffba46cbad9-466059813.us-west-2.elb.amazonaws.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Cloud/Oracle | blackmatrix7:Oracle | `.addthis.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.addthis.com.edgekey.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Cloud/Oracle | blackmatrix7:Oracle | `.addthiscdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.addthisedge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.bluekai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.bronto.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.covid19-rx.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.covid19rx.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.eloqua.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.eloquaeditors.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.eloquapreview.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.en25.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.oraclefoundation.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.oracleinfinity.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.responsys.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Oracle | blackmatrix7:Oracle | `.sun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.aicdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.aicdn2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.aicdn3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.aicdn4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.aicdn5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.authbus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.oncdp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.shangketang.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Cloud/Upyun | blackmatrix7:UPYun | `.shangzhibo.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.sktcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.upai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.upaiyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.upcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.yupoo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Upyun | blackmatrix7:UPYun | `.zhidian-inc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.err.sh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.hyper.is` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.now.sh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.static.fun` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.title.sh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.turborepo.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel-analytics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel-insights.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel.app` | 不收：多租户托管域：承载用户自己的网站，不属于 Vercel 服务本身 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel.blog` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel.events` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel.link` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel.pub` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.vercel.store` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.zeit-world.co.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.zeit-world.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.zeit-world.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.zeit-world.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.zeit.sh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Cloud/Vercel | blackmatrix7:Vercel | `.zeitworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/AMP | blackmatrix7:AMP | `amp.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/AMP | blackmatrix7:AMP | `.ampproject.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Docker | blackmatrix7:Docker | `d1q6f0aelx0por.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/Docker | blackmatrix7:Docker | `d2wy8f7a9ursnm.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/Docker | blackmatrix7:Docker | `d36jcksde1wxzq.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/Docker | blackmatrix7:Docker | `.dockerhub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Docker | ACL4SSR:Docker | `d1q6f0aelx0por.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/Docker | ACL4SSR:Docker | `d2wy8f7a9ursnm.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/Docker | ACL4SSR:Docker | `d36jcksde1wxzq.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/Docker | ACL4SSR:Docker | `.dockerhub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.atom.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.github-atom-io-herokuapp-com.freetls.fastly.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Developer/GitHub | blackmatrix7:GitHub | `.github-avatars.oss-cn-hongkong.aliyuncs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.github-cloud.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Developer/GitHub | blackmatrix7:GitHub | `.github.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.githubapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.githubhackathon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.githubpreview.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.githubusercontent.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Developer/GitHub | blackmatrix7:GitHub | `.rawgit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.rawgithub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | blackmatrix7:GitHub | `.repo.new` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | ACL4SSR:Github | `.github.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | ACL4SSR:Github | `.githubapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitHub | ACL4SSR:Github | `.githubusercontent.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Developer/GitLab | blackmatrix7:GitLab | `.gitlab-assets.oss-cn-hongkong.aliyuncs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/GitLab | blackmatrix7:GitLab | `.gitter-static.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Gitee | blackmatrix7:Gitee | `.gitee.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.datalore.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.grazie.ai` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.intellij.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.intellij.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.jetbrains.ai` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.jetbrains.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.jetbrains.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.jetbrains.space` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.jetbrains.team` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | blackmatrix7:Jetbrains | `.kotlinconf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.intellij.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.intellij.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.jetbrains.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.jetbrains.space` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.jetbrains.team` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.datalore.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.kotlinconf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.grazie.ai` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/JetBrains | ACL4SSR:JetBrains | `.jetbrains.ai` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/LinuxKernel | blackmatrix7:Linux | `.linux.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.bugzilla.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.extensionworkshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.firefox.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.getpocket.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.mdn.mozillademos.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.media.prod.mdn.mozit.cloud` | 不收：DNS 返回 NXDOMAIN（失效） |
| Developer/Mozilla | blackmatrix7:Mozilla | `.mofoprod.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.mozilla.community` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.pocket-image-cache.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Mozilla | blackmatrix7:Mozilla | `.seamonkey-project.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Python | blackmatrix7:Python | `.pycon.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Python | blackmatrix7:Python | `.pypa.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Python | blackmatrix7:Python | `.pypi.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Python | blackmatrix7:Python | `.python.org` | 待确认：多个上游映射到不同服务（Apple/Developer / Developer/Python） |
| Developer/Unity | blackmatrix7:Unity | `.multiplay.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Unity | blackmatrix7:Unity | `.unity.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Unity | blackmatrix7:Unity | `.unity3dusercontent.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Unity | blackmatrix7:Unity | `.unitychina.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Unity | blackmatrix7:Unity | `.unityedu.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Unity | blackmatrix7:Unity | `.unityedu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Developer/Unity | blackmatrix7:Unity | `.unityedu.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ABC | blackmatrix7:ABC | `.bscabank.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ABC | blackmatrix7:ABC | `.openaboc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ABC | blackmatrix7:ABC | `.openaboc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ABC | blackmatrix7:ABC | `.openaboc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ABC | ACL4SSR:ABC | `.edgedatg.com` | 待确认：多个上游映射到不同服务（Media/Disney / Finance/ABC） |
| Finance/Alipay | blackmatrix7:AliPay | `.alipay-corp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipay-inc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipay-traffic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipay.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipaydesign.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipayeshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipaylog.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.alipaymo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.ifaa.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.luohanacademy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Alipay | blackmatrix7:AliPay | `.sinopayment.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccb-life.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbcos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbfund.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbfund.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbfund.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbfutures.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbfutures.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbhome.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbhome.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Finance/CCB | blackmatrix7:CCB | `.ccbintl.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbleasing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccblife-test.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbseoul.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbtrust.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/CCB | blackmatrix7:CCB | `.ccbxt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.dccnet.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc-at.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc-cz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc-uk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc-us.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.ae` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.be` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.co.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.co.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.co.nl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.es` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.kh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.kw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.la` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.mm` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.mo` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.mx` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.pe` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.pk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.qa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.com.vn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbc.lu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcalmaty.kz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcbr.com.br` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbccs.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbccstz.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbci.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcindia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbclondon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcmanila.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcme.ae` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcmoscow.ru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcmy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcnz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcpanama.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcparis.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcpl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcstandard.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcstandardbank.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcstandardresources.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcstandardsecurities.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcswiss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbcthai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbkfs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/ICBC | blackmatrix7:ICBC | `.icbkus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PSBC | blackmatrix7:PSBC | `.95580.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Finance/PSBC | blackmatrix7:PSBC | `.psbcoa.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.account-paypal.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.account-paypal.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.account-paypal.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.accountpaypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.accountpaypal.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.accountpaypal.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.anfutong.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.anfutong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.anfutong.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.beibao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.beibao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.beibao.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.bill-safe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.billmelater.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.billmelater.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.billmelater.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.bml.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.braintreegateway.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.braintreepayments.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.braintreepayments.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.braintreepayments.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.braintreepaymentsolutions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.braintreeps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.briantreepayments.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.briantreepayments.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.buyfast-paysmart.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.card.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.cash2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.cashify.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.cashify.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.devtools-paypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.experiencebillmelater.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.filipino-music.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.fundpaypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.getbraintree.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.gmoney.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.i-o-u.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.krakenjs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.loanbuilder.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.login-paypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.login-paypal.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.mywaytopay.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.mywaytopay.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pa9pal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paaypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paily.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paily.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paipal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pavpal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paydiant.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paylike.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypa1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypa1.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypaal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-activate.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-activate.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-activate.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-apac.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-apps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-biz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-brandcentral.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-business.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-business.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-business.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-cardcash.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-cash.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-center.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-center.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-center.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-center.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-communication.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-communications.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-communications.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-community.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-community.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-comunidad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-corp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-database.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-database.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-donations.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-dynamic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-engineering.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-europe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-excelinvoicing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-exchanges.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-forward.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-galactic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-gift.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-gpplus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-here.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-hrsystem.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-innovationlab.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-integration.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-japan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-knowledge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-labs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-latam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-learning.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-login.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-login.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-login.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-login.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-luxury.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-mainstreet.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-marketing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-media.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-merchantloyalty.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-mktg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-mobilemoney.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-network.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-notice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-notify.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-online.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-online.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-online.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-optimizer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-pages.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-photocard.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-plaza.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-portal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-prepagata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-prepagata.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-prepaid.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-profile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-proserv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-qrshopping.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-recargacelular.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-redeem.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-referral.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-retail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-scoop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-search.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-secure.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-secure.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-security.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-security.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-service.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-signin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-signin.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-special.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-specialoffers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-sptam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-status.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-support.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-survey.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-survey.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-team.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal-viewpoints.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.com.sg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.info` | 不收：DNS 返回 NXDOMAIN（失效） |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.so` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypal.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalbeacon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalbenefits.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalbrasil.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcommunity.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcommunity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcommunity.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcommunity.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcorp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcredit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalcreditcard.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalgivingfund.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalhere.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypali.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalinc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalindia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalinsuranceservices.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypallabs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalme.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalnet.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalnet.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalnetwork.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalnetwork.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalnetwork.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalonline.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalonline.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalprepagata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalprepagata.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalshopping.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalshopping.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalsurvey.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypalx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.paypaly.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.payppal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.payypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pdncommunity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pp-soc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.ppaypal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pppds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pypl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pypl.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pypl.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.pypl.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.s-xoom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.secure-paypal.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.securepaypal.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.simility.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.sslpaypal.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.swiftbank.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.swiftbank.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.swiftcapital.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.swiftfinancial.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.swiftfinancial.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.swiftfinancial.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.thepaypalshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.theshoppingexpresslane.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.venmo-touch.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.venmo.info` | 不收：DNS 返回 NXDOMAIN（失效） |
| Finance/PayPal | blackmatrix7:PayPal | `.venmo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.venmo.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.venmo.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Finance/PayPal | blackmatrix7:PayPal | `.webmoneyinfo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.wiremoneytoirelandwithxoomeasierandcheaper.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.www-paypal.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.www-paypal.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.wwwxoom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.xn--bnq297cix3a.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.xoom-experience.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.xoom.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.xoom.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.xoom.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/PayPal | blackmatrix7:PayPal | `.xoomcom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/Stripe | ACL4SSR:Stripe | `.stripe-terminal-local-reader.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.95516.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.airepay.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.chinapay.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.chinapay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.chinapayhongkong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.chinaunionpay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.chinaunionpay.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.chinaunionpay.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.cup62.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.unionpay.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Finance/UnionPay | blackmatrix7:UnionPay | `.unionpayintl.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.hemaapi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.hemamax.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.hemaopen.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.hemaos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.hemashare.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.marioall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.marioin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.mariowap.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.rexpos.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.rextech.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Hema | blackmatrix7:HeMa | `.shyhhema.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.4008-517-517.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.aboutmcdonalds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.happymeal.co.nz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.happymeal.com.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdelivery.co.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdelivery.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdelivery.com.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdelivery.com.my` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdelivery.com.sg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdelivery.com.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdindonesia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonalds.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonalds.hk` | 不收：DNS 返回 NXDOMAIN（失效） |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonalds.it` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonalds.no` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonalds.se` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonaldsarabia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonaldsparties.co.nz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.mcdonaldsparties.com.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/McDonalds | blackmatrix7:McDonalds | `.xn--qhrx81fxh2a.xn--55qx5d.hk` | 不收：DNS 返回 NXDOMAIN（失效） |
| Food/Starbucks | blackmatrix7:Starbucks | `.sbux.com.my` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.sbuxcard.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks-stars.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.ad` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.at` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.be` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.bg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.ch` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.co.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.co.nz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.co.th` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.co.za` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.ar` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.bn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.cy` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.gr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.kh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.kz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.mx` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.com.my` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucks.ie` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucksathome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Food/Starbucks | blackmatrix7:Starbucks | `.starbucksreserve.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/2K | blackmatrix7:2KGames | `.2kcoretech.online` | 未判定 |
| Game/2K | blackmatrix7:2KGames | `.2kgames.com` | 未判定 |
| Game/Blizzard | blackmatrix7:Blizzard | `.battlenet.com.cn` | 待确认：地区版（E-06）：应单独立份，待定 |
| Game/Blizzard | blackmatrix7:Blizzard | `.battlenet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blizzard.cn` | 待确认：后缀会覆盖本库其他服务的规则 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blizzard.nefficient.co.kr` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.blizzardgames.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blizzardgearstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blizzcon-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blz.nosdn.127.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.blzddist1-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blzddistkr1-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blzmedia-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blznav.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.blzstatic.cn` | 待确认：地区版（E-06）：应单独立份，待定 |
| Game/Blizzard | blackmatrix7:Blizzard | `.bnet.163.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.bnetcmsus-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.bnetproduct-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.bnetshopus.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.di.res.netease.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.diablo3.nosdn.127.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.firesidegatherings.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.hearthstone.nosdn.127.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.heroes.nos.netease.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.overwatch.nosdn.127.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.playwarcraft3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | blackmatrix7:Blizzard | `.sc2.nosdn.127.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.wow.nosdn.127.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Blizzard | blackmatrix7:Blizzard | `.wowchina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Blizzard | ACL4SSR:Blizzard | `.battlenet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.5253.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.bcshipgo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.bigda.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.blogchina.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.c19ce66ff87253fdda68740edcb7ce3b.v.smtcdns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.chinaduo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.duowan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.duowan.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.dwstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.hiido.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.hiido.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.hiido.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.huanju.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.huanju.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.huanjuyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.joyy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.joyyinc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.joyyued.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.pikoplay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.vooedit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.yy.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.yyclouds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.yygamedev.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Duowan | blackmatrix7:DuoWan | `.zhiniu8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `eaasserts-a.akamaihd.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/EA | blackmatrix7:EA | `originasserts.akamaized.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/EA | blackmatrix7:EA | `.anthemgame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.anthemthegame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.awayoutgame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefield1943.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefield3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefield4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefield5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefieldbadcompany2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefieldheroes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefieldv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefront2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlefrontii.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.battlelog.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.bejeweledstars.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.bejewled-stars.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.biowarestore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.blackboxgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.camelot-europe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.camelotherald.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.camelotherald.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.capitalgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.chillingo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.cloudsync-prod.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Game/EA | blackmatrix7:EA | `.cncrivals.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.commandandconquer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.conquerwithcharacter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.crysis.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.daoc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.darkageofcamelot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.darkness-risen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dawngate.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dawngatechronicles.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.deadspacegame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dicela.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dicela.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dragonage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dragonagemovie.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dungeonkeeper.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dungeonkeeper.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.dungeonkeeper.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.ea-anz-press.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.ea.tt.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eaaccess.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eaassets-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eablackbox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eacashcard.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eacodigos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eafootballworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eakorea.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eamirrorsedge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eamobile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eamythic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eamythic.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eanordic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easports.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easportsactive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easportsactiveonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easportsfootball.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easportsfootballclub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easportsmma.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.easportsworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.eastore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.electronicarts.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.electronicarts.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.fifastreet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.fifastreet3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.frostbite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.futpromos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.futunited.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.ghostgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.heroesofdragonage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.hutpromos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.industrialtoys.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.lordofultima.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.maddenchampionship.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.maddenrewards.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.maddenseason.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.maddenseason.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.maddenseason.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.masseffect.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.masseffectarchives.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.maxis.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mirrorsedge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mirrorsedge.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mirrorsedge.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mirrorsedge2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mirrorsedge2d.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mysims.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mysimsracing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mythicentertainment.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mythicentertainment.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.mythicgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedboost.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeeddriftkings.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedeliminator.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedlightning.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedoverdrive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedproven.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedredline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedshowdown.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedstreetkings.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedtakedown.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedtherun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedtimeattack.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.needforspeedundergroundeast.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.nfsworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.origin.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.plantsvszombies2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.play4free.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.playapex.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.pogobeta.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.projectapex.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.pvzgw2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.pvzheroes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.seaofsolitude.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.simcity-buildit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.simcity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.skate2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.spearhead.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.speedhunters.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.spore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.ssx3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.starwarsbattlefront.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.starwarsbattlefront2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.starwarsfallenorder.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.starwarsjedifallenorder.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.starwarstheoldrepublic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.swjedifallenorder.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.swjfo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.swtor.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.swtor.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.teamneedforspeed.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.thedreadwolfrises.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.thesims3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.thesims4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.thesimssocial.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.tiberiumalliances.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.tiburon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.titanfall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.ultimaforever.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.ultimaonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.unravel2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.unraveltwo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.uo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.uoherald.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.visceralgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.xdsummit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:EA | `.yogify.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EA | blackmatrix7:Origin | `cloudsync-prod.s3.amazonaws.com` | 未判定 |
| Game/EA | blackmatrix7:Origin | `eaasserts-a.akamaihd.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/EA | blackmatrix7:Origin | `originasserts.akamaized.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/EA | ACL4SSR:Origin | `cloudsync-prod.s3.amazonaws.com` | 未判定 |
| Game/EA | ACL4SSR:Origin | `eaasserts-a.akamaihd.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/EA | ACL4SSR:Origin | `originasserts.akamaized.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/EpicGames | ACL4SSR:Epic | `.helpshift.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/EpicGames | ACL4SSR:Epic | `.paragon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/GOG | blackmatrix7:Gog | `gog.salesmanago.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/GOG | blackmatrix7:Gog | `.gog-statics.com` | 待确认：后缀会吞并本库已有的 2 条精确规则（如 webinstallers.gog-statics.com），改动需同时调整旧地址，暂不收 |
| Game/GOG | blackmatrix7:Gog | `.gog.com` | 待确认：后缀会吞并本库已有的 7 条精确规则（如 www.gog.com），改动需同时调整旧地址，暂不收 |
| Game/GOG | blackmatrix7:Gog | `.gog.qtlglb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/HoYoverse | blackmatrix7:HoYoverse | `.honkaistarrail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/HoYoverse | blackmatrix7:HoYoverse | `.n0vadesktop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/HoYoverse | blackmatrix7:HoYoverse | `.themisweeps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.100classicbooks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.ac-pocketcamp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.amiibo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.ayudanintendo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.bowsersinsidestory.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.dialga.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.diddykongracing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.dkr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.donkeykongcountryreturns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.drmario-world.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.excitebots.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.fire-emblem-heroes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.fireemblemawakening.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.flipnotestudio.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Nintendo | blackmatrix7:Nintendo | `.giratina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.gloryofheracles.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.hackyourconsole.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.kirbysepicyarn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.kirbysuperstarultra.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.kyurem.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.legendofzelda.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.legendofzelda.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.marioandluigidreamteam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.mariobroswii.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.mariokart.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.mariokart.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.mariokart7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.mariokart8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.mariosupersluggers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.miitomo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.miitomo.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.miiverse.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.newsupermariobrosu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo-europe-sales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo.com.pt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo.dk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo.fi` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo.no` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo.ru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendo3ds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendodsi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendoeurope.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendolabo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendonetwork.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendonyc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendostore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendoswitch.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendoswitch.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendoswitchtogether.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.nintendowii.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.personaltrainermath.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.playnintendo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokedex3d.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemon-moon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemon-sun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemon-sunmoon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonbank.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonblackwhite.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonbw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonchampionships.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemongoldsilver.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonhome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonletsgoeevee.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonletsgopikachu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonmysterydungeon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonpicross.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonplatinum.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonrubysapphire.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonsunmoon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonswordshield.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonultrasunmoon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonvgc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.pokemonwifi.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Nintendo | blackmatrix7:Nintendo | `.splatoon2tournament.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.starfox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supermario.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supermario3dworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supermariobros.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supermariogalaxy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supermariorun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.superpapermario.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supersmashbros.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.supersmashbros.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.thelegendarystarfy.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Nintendo | blackmatrix7:Nintendo | `.thewonderful101.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wariolandshakeit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wariowarediy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wii-u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiifit.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiifitu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiipartyu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiisports.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiisportsresort.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiiugamepad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.wiivc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.xenoblade.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.xn--mts47c3w9b1qr.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.xn--mts47c3w9b1qr.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | blackmatrix7:Nintendo | `.yoshisnewisland.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Nintendo | ACL4SSR:Nintendo | `.nintendo.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/PlayStation | blackmatrix7:PlayStation | `.playstationnetwork.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/PlayStation | ACL4SSR:Sony | `.playstationnetwork.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/PlayStation | ACL4SSR:Sony | `.sony.com` | 不收：范围过宽：sony.com 覆盖索尼全部产品，不是 PlayStation 专属 |
| Game/Rockstar | blackmatrix7:Rockstar | `.gamedownloads-rockstargames-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Rockstar | blackmatrix7:Rockstar | `.videos-rockstargames-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.csgo.wmsj.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.dl.steam.clngaa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.dl.steam.ksyna.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.dota2.wmsj.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.edge.steam-dns.top.comcast.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.f3b7q2p3.ssl.hwcdn.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.fanatical.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.playartifact.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.st.dl.bscstorage.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.st.dl.eccdnx.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.st.dl.pinyuncloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steam-api.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Game/Steam | blackmatrix7:Steam | `.steam.apac.qtlglb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steam.cdn.on.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steam.cdn.orcon.net.nz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steam.cdn.slingshot.co.nz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steam.cdn.webra.ru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steam.eca.qtlglb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steam.naeu.qtlglb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steam.ru.qtlglb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steambroadcast.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamcdn-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamcommunity-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamconnecttest.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamcontent.tnkjmec.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steamgames.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Game/Steam | blackmatrix7:Steam | `.steammobile.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steampipe-kr.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steampipe-partner.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steampipe.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steampowered.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Game/Steam | blackmatrix7:Steam | `.steampowered.com.8686c.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steamstat.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamstatic.com` | 待确认：后缀会吞并本库已有的 18 条精确规则（如 community.steamstatic.com），改动需同时调整旧地址，暂不收 |
| Game/Steam | blackmatrix7:Steam | `.steamstatic.com.8686c.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Game/Steam | blackmatrix7:Steam | `.steamstore-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamunlocked.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamusercontent-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamuserimages-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.steamvideo-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | blackmatrix7:Steam | `.valve.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | ACL4SSR:Steam | `steambroadcast.akamaized.net` | 未判定 |
| Game/Steam | ACL4SSR:Steam | `steamcommunity-a.akamaihd.net` | 未判定 |
| Game/Steam | ACL4SSR:Steam | `steampipe.akamaized.net` | 未判定 |
| Game/Steam | ACL4SSR:Steam | `steamstore-a.akamaihd.net` | 未判定 |
| Game/Steam | ACL4SSR:Steam | `steamusercontent-a.akamaihd.net` | 未判定 |
| Game/Steam | ACL4SSR:Steam | `steamuserimages-a.akamaihd.net` | 未判定 |
| Game/Steam | ACL4SSR:Steam | `.fanatical.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | ACL4SSR:Steam | `.playartifact.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | ACL4SSR:Steam | `.steamgames.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Game/Steam | ACL4SSR:Steam | `.steampowered.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Game/Steam | ACL4SSR:Steam | `.steamstat.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Steam | ACL4SSR:Steam | `.steamstatic.com` | 待确认：后缀会吞并本库已有的 18 条精确规则（如 community.steamstatic.com），改动需同时调整旧地址，暂不收 |
| Game/TakeTwo | blackmatrix7:2KGames | `.2kcoretech.online` | 未判定 |
| Game/TakeTwo | blackmatrix7:2KGames | `.2kgames.com` | 未判定 |
| Game/Ubisoft | blackmatrix7:UBI | `.ubisoft-orbit-savegames.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Game/Ubisoft | blackmatrix7:UBI | `.ubisoft-uplay-savegames.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Game/Xbox | blackmatrix7:Xbox | `img-prod-cms-rt-microsoft-com.akamaized.net` | 待确认：多个服务共用，应进共享源（第 2 条③），待定 |
| Game/Xbox | blackmatrix7:Xbox | `.beth.games` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.bethesdagamestudios.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.callersbane.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.forzaracingchampionship.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.forzarc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.msgamestudios.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.orithegame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.renovacionxboxlive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.tellmewhygame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xbox.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xbox360.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xbox360.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xbox360.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xbox360.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xboxlive.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xboxone.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xboxone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xboxone.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xboxplayanywhere.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xboxservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | blackmatrix7:Xbox | `.xbx.lv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Game/Xbox | ACL4SSR:Xbox | `.xboxservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Android | ACL4SSR:GoogleFCM | `alt1.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt2.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt3.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt4.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt5.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt6.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt7.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `alt8.mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Android | ACL4SSR:GoogleFCM | `mobile-gtalk.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Google/Gmail | blackmatrix7:Mail | `apple.imap.mail.yahoo.com` | 未判定 |
| Google/Gmail | blackmatrix7:Mail | `apple.smtp.mail.yahoo.com` | 未判定 |
| Google/Gmail | blackmatrix7:Mail | `.imap.yandex.com` | 未判定 |
| Google/Gmail | blackmatrix7:Mail | `.smtp.yandex.com` | 未判定 |
| Google/Keep | blackmatrix7:Keep | `.calorietech.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Keep | blackmatrix7:Keep | `.gotokeep.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Keep | blackmatrix7:Keep | `.keep.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Keep | blackmatrix7:Keep | `.keep.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Keep | blackmatrix7:Keep | `.keepcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.cloud` | 不收：DNS 返回 NXDOMAIN（失效） |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.domains` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.education` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.eu` | 不收：DNS 返回 NXDOMAIN（失效） |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.limited` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.pl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.to` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.1lib.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.2lib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.3lib.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.aclweb.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.acm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.acs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.aiaa.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.aip.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.altmetric.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.amamanualofstyle.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ams.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.analytictech.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.anb.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.annualreviews.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.apa.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.apress.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.aps.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.art1lib.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ascelibrary.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.asha.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.asm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.asme.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.astm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.b-ok.africa` | 不收：DNS 返回 NXDOMAIN（失效） |
| Google/Scholar | blackmatrix7:Scholar | `.b-ok.asia` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.b-ok.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.b-ok.global` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.b-ok.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.berkeley.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.biomedcentral.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.biorxiv.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.blackstonespoliceservice.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.blackwell-synergy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.bmj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.book4you.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.bookfi.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.booksc.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.booksc.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.booksc.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.booksc.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.bookshome.info` | 不收：DNS 返回 NXDOMAIN（失效） |
| Google/Scholar | blackmatrix7:Scholar | `.bookshome.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.bookshome.world` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.brill.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cabdirect.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cambridge.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cambridgedigital.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cambridgemaths.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cambridgeschoolshakespeare.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cas.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cell.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.clarivate.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cnki.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.computer.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.computingreviews.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.cqvip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.crossref.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.csiro.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.de1lib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.deepdyve.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.degruyter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.dentalhypotheses.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.doi.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.doi.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ebscohost.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.elifesciences.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.els-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.elsevier-ae.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.elsevier.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.elsevier.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.emerald.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.endnote.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.engineeringvillage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.epigeum.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.europepmc.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.evise.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.frontiersin.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.gale.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.galegroup.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.geoscienceworld.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ggsrv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.hindawi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.hk1lib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ic.ac.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.icevirtuallibrary.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ieee.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ieeecomputer.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ieeecomputersociety.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.imf.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.imperial.ac.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.imperial.insendi.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Google/Scholar | blackmatrix7:Scholar | `.imperialbusiness.school` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.informs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.iop.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.isca-speech.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.isiknowledge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jamanetwork.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.japanknowledge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jbc.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jbe-platform.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jhu.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jmlr.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jneurosci.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.jstor.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.karger.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.knovel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.kuke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.lawdata.com.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.libguides.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.libsolutions.app` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.libsolutions.domains` | 不收：DNS 返回 NXDOMAIN（失效） |
| Google/Scholar | blackmatrix7:Scholar | `.libsolutions.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.liebertpub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.literatumonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ma1lib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.madsrevolution.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.mdpi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.mit.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.mit.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.mitpressjournals.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.mpg.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.myilibrary.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.nature.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ncbi.nlm.nih.gov` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.nejm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.neurology.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.newisiknowledge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oecd-ilibrary.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oed.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.omscr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.optica.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.osapublishing.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oup.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ouplaw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ovid.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ox.ac.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordaasc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordartonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordbibliographies.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordclinicalpsych.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxforddnb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordfirstsource.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordhandbooks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordlawtrove.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordmedicine.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordmusiconline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordpoliticstrove.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordre.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordreference.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordscholarlyeditions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordscholarship.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.oxfordwesternmusic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.peerj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.physiology.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.pkulaw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.plos.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.pnas.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.princeton.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.proquest.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.psyccareers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.readcube.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.researchgate.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.routledgehandbooks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.royalsocietypublishing.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.rsc.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sagepub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.scholarpedia.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sci-hub.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.science.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sciencedirect.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sciencedirectassets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sciencemag.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sciencenets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.scientificamerican.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.scitation.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.scopus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.semanticscholar.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.serialssolutions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sg1lib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.siam.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.silverchair-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.singlelogin.app` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.singlelogin.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.sipriyearbook.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.spiedigitallibrary.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.springer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.springerlink.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.springernature.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.statsmakemecry.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.tandf.co.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.tandfonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.taylorandfrancis.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.taylorfrancis.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.thelancet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.turnitin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.uchicago.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ucla.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.ukwhoswho.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.umass.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.un.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.uni-bielefeld.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.universitypressscholarship.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.uq.edu.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.uq.h5p.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.veryshortintroductions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.wanfangdata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.wanfangdata.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.webofknowledge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.webofscience.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.westlaw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.westlawchina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.wiley.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.wkap.nl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.worldbank.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.worldscientific.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.yale.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.z-lib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.zlib.life` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.zlibcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.zlibcdn2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | blackmatrix7:Scholar | `.zotero.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.acm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.acs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.aiaa.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.aip.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.ams.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.annualreviews.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.aps.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.ascelibrary.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.asm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.asme.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.astm.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.blackwell-synergy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.bmj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.cabdirect.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.cambridge.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.cas.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.cell.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.clarivate.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.cnki.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.cqvip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.crossref.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.csiro.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.deepdyve.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.doi.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.ebscohost.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.els-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.elsevier.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.emerald.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.endnote.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.engineeringvillage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.icevirtuallibrary.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.ieee.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.imf.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.iop.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.jamanetwork.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.jbc.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.jhu.edu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.jstor.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.karger.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.libguides.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.madsrevolution.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.mdpi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.mpg.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.myilibrary.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.nature.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.ncbi.nlm.nih.gov` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.oecd-ilibrary.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.optica.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.osapublishing.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.oup.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.ovid.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.oxfordartonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.oxfordbibliographies.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.oxfordmusiconline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.pkulaw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.pnas.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.proquest.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.readcube.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.researchgate.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.rsc.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.sagepub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.sci-hub.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.science.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.sciencedirect.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.sciencemag.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.scitation.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.scopus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.semanticscholar.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.siam.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.spiedigitallibrary.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.springer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.springerlink.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.tandfonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.un.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.uni-bielefeld.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.wanfangdata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.webofknowledge.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.westlaw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.westlawchina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.wiley.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.worldbank.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.worldscientific.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Google/Scholar | ACL4SSR:Scholar | `.zotero.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Duolingo | blackmatrix7:Duolingo | `.duolingo.cn` | 待确认：地区版（E-06）：应单独立份，待定 |
| Knowledge/SlideShare | blackmatrix7:SlideShare | `.slideshare.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.blogoverflow.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.codeforaliving.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.stackauth.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.stackmod.blog` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.stackoverflow.email` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.stackoverflowbusiness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.stackoverflowcareers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.stacksnippets.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.tex-talk.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/StackExchange | blackmatrix7:Stackexchange | `.thesffblog.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.toolforge.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.wikileaks.org` | 待确认：多个上游映射到不同服务（Knowledge/Wikimedia / Knowledge/Wikipedia） |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.wikimediacloud.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.wikipedia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.wmcloud.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.wmflabs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikimedia | blackmatrix7:Wikimedia | `.wmfusercontent.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Knowledge/Wikipedia | blackmatrix7:Wikipedia | `.wikileaks.org` | 待确认：多个上游映射到不同服务（Knowledge/Wikimedia / Knowledge/Wikipedia） |
| Knowledge/Wikipedia | ACL4SSR:Wikipedia | `.wikileaks.org` | 待确认：多个上游映射到不同服务（Knowledge/Wikimedia / Knowledge/Wikipedia） |
| Logistics/Kuaidi100 | blackmatrix7:KuaiDi100 | `.baidiapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Logistics/Kuaidi100 | blackmatrix7:KuaiDi100 | `.baidinet.com` | 待确认：用途与归属未知 |
| Logistics/Kuaidi100 | blackmatrix7:KuaiDi100 | `.ckd.im` | 待确认：官方入口页未引用，缺少第一方依据 |
| Logistics/Kuaidi100 | blackmatrix7:KuaiDi100 | `.kd100.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Logistics/Kuaidi100 | blackmatrix7:KuaiDi100 | `.kuaidilab.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `ds-vod-abematv.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `linear-abematv.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `vod-abematv.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.adx.promo` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.amebaownd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.amebaowndme.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.bucketeer.jp` | 待确认：第三方功能开关平台，整域后缀过宽；仅 api-abematv 子域属 ABEMA |
| Media/Abema | blackmatrix7:Abema | `.dokusho-ojikan.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.hayabusa.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.hayabusa.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.hayabusa.media` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | blackmatrix7:Abema | `.winticket.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Abema | ACL4SSR:AbemaTV | `.hayabusa.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/AcFun | blackmatrix7:AcFun | `.acfun.com` | 待确认：多个上游映射到不同服务（Media/AcFun / China/Kuaishou） |
| Media/AcFun | blackmatrix7:AcFun | `.acfun.tv` | 待确认：多个上游映射到不同服务（Media/AcFun / China/Kuaishou） |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `aod-dash-uk-live.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `aod-hls-uk-live.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `vod-dash-uk-live.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `vod-thumb-uk-live.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `.bbc.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `.bbcfmt.hs.llnwd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BBCiPlayer | ACL4SSR:BBCiPlayer | `.bbci.co` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:AsianMedia | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/Bilibili | blackmatrix7:AsianMedia | `.wetv.vip` | 未判定 |
| Media/Bilibili | blackmatrix7:AsianMedia | `.wetvinfo.com` | 未判定 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjsgrzdrc31.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjsgrzdrc3s.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjsgrzdrc3z.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjsgrzdrctt.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjsgrzdrctu.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjz8yzdnc31.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjz8yzdnc3t.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjzgazdrpba.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjzgazdrpbz.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr4uqmtt8y41hcjzgazdrpjt.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `0gr5dgmttgha1hcj38yzdncb3.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `112-81-125-43.dhost.00cdn.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `113-219-145-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `114-236-92-129.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `180-101-74-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `1geadrmttge3nhcjwgazdope.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1geadrmttge3nhcjwgwzdqqe.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr3uomttgr31hcjo8yzdnco.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr3uomttgr31hcjo8yzdnpy.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr3uomttgr31hcjtgezdkcy.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr4uqmtt8y41hcjigazdqca.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr4uqmtt8y41hcjigazdqce.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr4uqmtt8y41hcjigazdqco.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr4uqmtt8y41hcjigazdqpo.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr4uqmtt8y41hcjzgwzdkqe.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdcca.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdcco.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdkca.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdkco.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdkpe.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdkpy.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj38yzdkqy.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj3gczdcpa.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj3gczdcpe.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj3gczdcpo.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcj3gczdcqy.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1gr5dgmttgha1hcttgrzdnpo.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `1graukmttga4nhcjtgozdgce.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `218-91-225-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `219-155-150-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `222-188-6-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `36-104-134-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `36-25-252-1.ksyungslb.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `3ge3drmttga5nhcbqge3ur.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `3geauymtsgrzdnqbofa5do.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `3geauymtsgrzdnqbofa5dy.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `3geauymtsgrzdrcbzfahue.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `3geauymtsgrzdrcbzfahuk.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `4go41hcjtgazdoctqge4o.ourdvsss.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `p-bstarstatic.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `upos-bstar-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `upos-bstar1-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.animetamashi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.animetamashi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.anitama.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.anitama.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.baka.im` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bigfun.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | blackmatrix7:BiliBili | `.bigfunapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibili.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibili.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibili.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibiligame.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibiligame.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibiligame.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibilipay.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilibilipay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilicdn1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilicdn2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilicdn3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilicdn4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilicdn5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biligame.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biligame.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biligo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biliimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biliintl.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biliintl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.biliplus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.bilivideo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.corari.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.dreamcast.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.dyhgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.hdslb.com.w.kunlunhuf.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Bilibili | blackmatrix7:BiliBili | `.hdslb.com.w.kunlunpi.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Bilibili | blackmatrix7:BiliBili | `.hdslb.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.hdslb.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.im9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.mcbbs.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.mincdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.sharejoytech.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.smtcdns.net` | 待确认：多个上游映射到不同服务（Media/Bilibili / China/Tencent） |
| Media/Bilibili | blackmatrix7:BiliBili | `.upos-hz-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.uposdash-302-bilivideo.yfcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | blackmatrix7:BiliBili | `.yo9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:ChinaMedia | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.bigfun.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.bigfunapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.biliimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.im9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.smtcdns.net` | 待确认：多个上游映射到不同服务（Media/Bilibili / China/Tencent） |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.api.mob.app.letv.com` | 未判定 |
| Media/Bilibili | ACL4SSR:ChinaMedia | `.v.smtcdns.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | ACL4SSR:Bilibili | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/Bilibili | ACL4SSR:Bilibili | `.bigfun.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Bilibili | ACL4SSR:Bilibili | `.bigfunapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:Bilibili | `.bilibili.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:Bilibili | `.biliimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:Bilibili | `.biliintl.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:Bilibili | `.im9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:Bilibili | `.smtcdns.net` | 待确认：多个上游映射到不同服务（Media/Bilibili / China/Tencent） |
| Media/Bilibili | ACL4SSR:BilibiliHMT | `p-bstarstatic.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:BilibiliHMT | `upos-bstar-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:BilibiliHMT | `upos-bstar1-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Bilibili | ACL4SSR:BilibiliHMT | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/BilibiliIntl | ACL4SSR:BilibiliHMT | `p-bstarstatic.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BilibiliIntl | ACL4SSR:BilibiliHMT | `upos-bstar-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BilibiliIntl | ACL4SSR:BilibiliHMT | `upos-bstar1-mirrorakam.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/BilibiliIntl | ACL4SSR:BilibiliHMT | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/CBS | blackmatrix7:CBS | `.amlg.io` | 待确认：用途与归属未知 |
| Media/CBS | blackmatrix7:CBS | `.cbscorporation.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsi.live.ott.irdeto.com` | 待确认：多个上游映射到不同服务（Media/CBS / Media/ParamountPlus） |
| Media/CBS | blackmatrix7:CBS | `.cbsi.video` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsiam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsimg.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsinteractive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsplaylistserver.aws.syncbak.com` | 待确认：多个上游映射到不同服务（Media/CBS / Media/ParamountPlus） |
| Media/CBS | blackmatrix7:CBS | `.cbspressexpress.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsradio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbsservice.aws.syncbak.com` | 待确认：多个上游映射到不同服务（Media/CBS / Media/ParamountPlus） |
| Media/CBS | blackmatrix7:CBS | `.cbssports.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/CBS | blackmatrix7:CBS | `.cbsstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbssvideo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.cbstelevisioncity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.mtvnservices.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.showtime.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.viacbs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CBS | blackmatrix7:CBS | `.viacomcbspressexpress.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cctvlib.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cctvlib.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cctvlibrary.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cctvlibrary.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cctvpro.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cctvpro.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.chinaepg.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/CCTV | blackmatrix7:CCTV | `.chinalive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.citv.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cnms.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.cntvwb.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.gjgbdszt.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.gjgbdszt.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.gjgbdszt.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.ipanda.cn` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/CCTV | blackmatrix7:CCTV | `.ipanda.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/CCTV | blackmatrix7:CCTV | `.ipanda.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.ipanda.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.livechina.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.livechina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.olympicchannelchina.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.tvcc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.tvcc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.xn--fiq53l6wcx3kp9bc7joo6apn8a.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.xn--fiq53l90et9fpncc7joo6apn8a.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.xn--kprv4ewxfr9cpxcc7joo6apn8a.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.zggbdszt.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.zggbdszt.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.zggbdszt.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | blackmatrix7:CCTV | `.zygbdszt.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/CCTV | ACL4SSR:CCTV | `.livechina.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DAZN | blackmatrix7:DAZN | `.control.kochava.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DAZN | blackmatrix7:DAZN | `.d151l6v8er5bdm.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/DAZN | blackmatrix7:DAZN | `.d1sgwhnao7452x.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/DAZN | blackmatrix7:DAZN | `.dc2-vodhls-perform.secure.footprint.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/DAZN | blackmatrix7:DAZN | `.dca-ll-livedazn-dznlivejp.s.llnwi.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/DAZN | blackmatrix7:DAZN | `.dca-ll-voddazn-dznvodjp.s.llnwi.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/DAZN | blackmatrix7:DAZN | `.dcalivedazn.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DAZN | blackmatrix7:DAZN | `.dcblivedazn.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DAZN | blackmatrix7:DAZN | `.intercom.io` | 待确认：多个上游映射到不同服务（Microsoft/Copilot / Media/DAZN） |
| Media/DAZN | blackmatrix7:DAZN | `.logx.optimizely.com` | 不收：第三方统计平台的公共收集端点，非 DAZN 专属 |
| Media/DAZN | blackmatrix7:DAZN | `.s.yimg.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DAZN | ACL4SSR:DAZN | `d151l6v8er5bdm.cloudfront.net` | 未判定 |
| Media/DAZN | ACL4SSR:DAZN | `.d151l6v8er5bdm.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/DAZN | ACL4SSR:DAZN | `.d1sgwhnao7452x.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/DAZN | ACL4SSR:DAZN | `.dcblivedazn.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Dailymotion | blackmatrix7:Dailymotion | `.dmxleo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `discovery-us.conax.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `dplus-northamerica-cloudfront-gcs.prod-vod.h264.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `dplus-northamerica.media-edge.prod-vod.h264.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `.fwmrm.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `.getblueshift.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `.litix.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `.mobile-collector.newrelic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | blackmatrix7:DiscoveryPlus | `.uplynk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DiscoveryPlus | ACL4SSR:DiscoveryPlus | `.uplynk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.20thcenturystudios.com.au` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.20thcenturystudios.com.br` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.20thcenturystudios.jp` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.abc-studios.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.abc.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.abcnews.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.abcnews.edgesuite.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Disney | blackmatrix7:Disney | `.adobedtm.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.adventuresbydisney.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.babble.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.babyzone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.bam.nr-data.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.beautyandthebeastmusical.co.uk` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.braze.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.cdn.optimizely.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.conviva.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.d9.flashtalking.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.disney-asia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disney-discount.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disney-portal.my.onetrust.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.disney-studio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disney-studio.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disney.ch` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disney.demdex.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.disney.ru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyadsales.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyarena.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyaulani.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.disneybaby.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.disneychannelonstage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneychannelroadtrip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneycruisebrasil.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyenconcert.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyiejobs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyinflight.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyinternationalhd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyjunior.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyjuniortreataday.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneylandparis.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.co.il` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.co.uk` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.co.za` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.de` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.es` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.fr` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.gen.tr` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.gr` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.it` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmoments.pl` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymagicmomentsme.com` | 待确认：Disney 营销活动站，是否独立入口待核 |
| Media/Disney | blackmatrix7:Disney | `.disneymeetingsandevents.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneymovieinsiders.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneymusicpromotion.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneynewseries.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneynow.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneypeoplesurveys.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyplus.bn5x.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.disneyplus.com.ssl.sc.omtrdc.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.disneyredirects.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneysrivieraresort.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneystore.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.disneysubscription.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneytickets.co.uk` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.disneytvajobs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.disneyworld-go.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.dlp-media.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.dmed.technology` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.dtci.co` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Disney | blackmatrix7:Disney | `.dtci.technology` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Disney | blackmatrix7:Disney | `.edgedatg.com` | 待确认：多个上游映射到不同服务（Media/Disney / Finance/ABC） |
| Media/Disney | blackmatrix7:Disney | `.espn.co.uk` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Disney | blackmatrix7:Disney | `.espn.hb.omtrdc.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Disney | blackmatrix7:Disney | `.espndotcom.tt.omtrdc.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Disney | blackmatrix7:Disney | `.espnqa.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Disney | blackmatrix7:Disney | `.execute-api.us-east-1.amazonaws.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.go-disneyworldgo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.hsprepack.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.js-agent.newrelic.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Disney | blackmatrix7:Disney | `.marvel.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.marvel10thanniversary.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marveldimensionofheroes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marvelparty.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marvelpinball.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marvelsdoubleagent.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marvelspotlightplays.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marvelsuperheroseptember.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.marvelsuperwar.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.mickey.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.moviesanywhere.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.natgeomaps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.nationalgeographic.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.nationalgeographicpartners.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.ngeo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.nomadlandmovie.ch` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.playmation.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.shopdisney.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.shops-disney.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.sorcerersarena.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.spaindisney.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.star-brasil.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.star-latam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.starwars.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.starwarsgalacticstarcruiser.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.starwarskids.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.streamingdisney.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.themarvelexperiencetour.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.thestationbymaker.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/Disney | blackmatrix7:Disney | `.thisispolaris.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.watchdisneyfe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Disney | blackmatrix7:Disney | `.watchespn.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.adobedtm.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.bam.nr-data.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.braze.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.cdn.optimizely.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.cws.conviva.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.d9.flashtalking.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.disney-portal.my.onetrust.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.disney.demdex.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.disneyplus.bn5x.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.disneyplus.com.ssl.sc.omtrdc.net` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.execute-api.us-east-1.amazonaws.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/DisneyPlus | ACL4SSR:DisneyPlus | `.js-agent.newrelic.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/Douyin | blackmatrix7:DouYin | `.idouyinvod.com` | 待确认：多个上游映射到不同服务（China/ByteDance / Media/Douyin） |
| Media/Douyu | blackmatrix7:Douyu | `.bytefcdnrd.com` | 待确认：多个上游映射到不同服务（China/ByteDance / Media/Douyu） |
| Media/Douyu | blackmatrix7:Douyu | `.douyuba.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Douyu | blackmatrix7:Douyu | `.douyupcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Douyu | blackmatrix7:Douyu | `.doyonoc.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Douyu | blackmatrix7:Douyu | `.guguyuyin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Douyu | blackmatrix7:Douyu | `.oywtv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Douyu | ACL4SSR:Douyu | `.bytefcdnrd.com` | 待确认：多个上游映射到不同服务（China/ByteDance / Media/Douyu） |
| Media/ESPN | blackmatrix7:Espn | `espn.hb.omtrdc.net` | 未判定 |
| Media/ESPN | blackmatrix7:Espn | `espndotcom.tt.omtrdc.net` | 未判定 |
| Media/ESPN | blackmatrix7:Espn | `.dtci.co` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/ESPN | blackmatrix7:Espn | `.dtci.technology` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/ESPN | blackmatrix7:Espn | `.espn.co.uk` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/ESPN | blackmatrix7:Espn | `.espnqa.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/ESPN | blackmatrix7:Espn | `.watchespn.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/ESPN） |
| Media/Emby | blackmatrix7:Emby | `emby.enjoyit.eu.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `emby.lcloud.wiki` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `notnetflix.cos.cat` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.123456.al` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.285286.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.agahk1.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.agajp1.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.agasg1.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.aws.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.cf1.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.cristiamo.xyz` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.cjpc.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.cjpc.tv` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.cjpc.xyz` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.cristiamo.top` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.flowercloud.yt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.immtel.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.maying.club` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.mcwy.me` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.mdss.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.neko.edu.rs` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.nexitally.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.nyancat.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.ok.edu.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.paoche.ooo` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.prprcloud.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.emby.wtf` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.xeton.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.emby.ytoo.li` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.embymv.tk` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.embyplus.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.embyserver.ga` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.hinet.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.imetyou.top` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.jellyfin.asia` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.jellyfin.xeton.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.line.emby.men` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.mickeycloud.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.movie.xeton.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.ntt1.jmsooo.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.ohhhh.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.peachmv.me` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Emby | blackmatrix7:Emby | `.pilipiliultra.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.plusmedia.site` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.poloemby.xyz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.pornemby.club` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.servers.xeton.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Emby | blackmatrix7:Emby | `.xmsl.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.bcbolthboa-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.cf-images.ap-southeast-1.prod.boltdns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.dai3fd1oh325y.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/HBO | blackmatrix7:HBO | `.execute-api.ap-southeast-1.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Media/HBO | blackmatrix7:HBO | `.execute-api.us-east-1.amazonaws.com` | 待确认：多个上游映射到不同服务（Media/Disney / Media/DisneyPlus） |
| Media/HBO | blackmatrix7:HBO | `.forthethrone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbo.com.c.footprint.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/HBO | blackmatrix7:HBO | `.hbo.com.edgesuite.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/HBO | blackmatrix7:HBO | `.hbo.map.fastly.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/HBO | blackmatrix7:HBO | `.hboasia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hboasia1-i.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hboasia2-i.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hboasia3-i.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hboasia4-i.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hboasia5-i.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hboasialive.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogeo.cust.footprint.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/HBO | blackmatrix7:HBO | `.hbogo.co.th` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogo.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogoasia.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogoasia.ph` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogoasia.sg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogoasia.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbogoprod-vod.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbolb.onwardsmg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.hbomaxdash.s.llnwi.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/HBO | blackmatrix7:HBO | `.hbounify-prod.evergent.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/HBO | blackmatrix7:HBO | `.manifest.prod.boltdns.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.now-ashare.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/HBO | blackmatrix7:HBO | `.now-tv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.now.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.now.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.nowe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.nowe.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.players.brightcove.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBO | `.youboranqs01.com` | 待确认：多个上游映射到不同服务（Media/HBO / Media/TVB） |
| Media/HBO | blackmatrix7:HBOUSA | `.h264.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HBO | blackmatrix7:HBOUSA | `.hbomaxdash.s.llnwi.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Hulu | blackmatrix7:Hulu | `live-mediashield-ava-hulustream-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.112263.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.assetshuluimcom-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.callhulu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.cws-hulu.conviva.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.findyourlimits.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.freehulu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hooloo.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hoolu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hoolu.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hu1u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huloo.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huloo.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulu.hb.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulu.sc.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulu.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluasks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulucall.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulufree.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulugans.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulugermany.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluim.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluinstantmessenger.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluitaly.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulunet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulunetwork.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluplus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulupremium.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulupurchase.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulurussia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluspain.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulusports.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluteam.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.hulutv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.huluusa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.joinmaidez.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.mushymush.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.originalhulu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.payhulu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.registerhulu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.thehulubraintrust.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.wwwhuluplus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | blackmatrix7:Hulu | `.yb.uncn.jp` | 待确认：多个上游映射到不同服务（Media/Hulu / Media/HuluJP） |
| Media/Hulu | ACL4SSR:Hulu | `.cws-hulu.conviva.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | ACL4SSR:Hulu | `.hulu.hb.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | ACL4SSR:Hulu | `.hulu.sc.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | ACL4SSR:Hulu | `.huluad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Hulu | ACL4SSR:Hulu | `.huluim.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/HuluJP | blackmatrix7:HuluJP | `.yb.uncn.jp` | 待确认：多个上游映射到不同服务（Media/Hulu / Media/HuluJP） |
| Media/HuluJP | ACL4SSR:HuluJapan | `.yb.uncn.jp` | 待确认：多个上游映射到不同服务（Media/Hulu / Media/HuluJP） |
| Media/Huya | blackmatrix7:HuYa | `.huya.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Huya | blackmatrix7:HuYa | `.peiwanlu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Huya | blackmatrix7:HuYa | `.snapplay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IMDb | blackmatrix7:IMDB | `.boxofficemojo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IMDb | blackmatrix7:IMDB | `.imdb.to` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IMDb | blackmatrix7:IMDB | `.media-imdb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IQIYI | blackmatrix7:AsianMedia | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/IQIYI | blackmatrix7:AsianMedia | `.wetv.vip` | 未判定 |
| Media/IQIYI | blackmatrix7:AsianMedia | `.wetvinfo.com` | 未判定 |
| Media/IQIYI | ACL4SSR:ChinaMedia | `upos-hz-mirrorakam.akamaized.net` | 未判定 |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.bigfun.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.bigfunapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.biliimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.im9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.smtcdns.net` | 待确认：多个上游映射到不同服务（Media/Bilibili / China/Tencent） |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.api.mob.app.letv.com` | 未判定 |
| Media/IQIYI | ACL4SSR:ChinaMedia | `.v.smtcdns.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/ITVX | blackmatrix7:ITV | `itvpnpmobile-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/ITVX | ACL4SSR:ITV | `itvpnpmobile-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/LineTV | blackmatrix7:LineTV | `d17lx9ucc6k9fc.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/LineTV | blackmatrix7:LineTV | `d3pgb93pk7bvxj.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/LineTV | blackmatrix7:LineTV | `d3vm9lcxb6xcm4.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/LineTV | blackmatrix7:LineTV | `.d3c7rimkq79yfu.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/LineTV | ACL4SSR:LineTV | `d3c7rimkq79yfu.cloudfront.net` | 未判定 |
| Media/LineTV | ACL4SSR:LineTV | `.d3c7rimkq79yfu.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/MangoTV | blackmatrix7:HunanTV | `.hunaniptv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/MangoTV | blackmatrix7:HunanTV | `.tazai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/MyTVSuper | blackmatrix7:myTVSUPER | `mytvsuperlimited.hb.omtrdc.net` | 未判定 |
| Media/MyTVSuper | blackmatrix7:myTVSUPER | `mytvsuperlimited.sc.omtrdc.net` | 未判定 |
| Media/MyTVSuper | ACL4SSR:MyTVSuper | `mytvsuperlimited.hb.omtrdc.net` | 未判定 |
| Media/MyTVSuper | ACL4SSR:MyTVSuper | `mytvsuperlimited.sc.omtrdc.net` | 未判定 |
| Media/NBC | blackmatrix7:NBC | `nbcstreaming.sc.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.bravotv.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.cnbc.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.cnbcfm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.eluniverso.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.eonline.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.msnbc.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.nbc-sports.go-vip.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.nbcnews.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.nbcsports.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.nbcsports.h-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.nbcudigitaladops.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.oxygen.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.s-nbcnews.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NBC | blackmatrix7:NBC | `.syfy.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.telemundo.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.universalkids.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NBC | blackmatrix7:NBC | `.usanetwork.com` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/NetEaseMusic | blackmatrix7:NetEaseMusic | `netease.ugcvideoss.ourdvs.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/NetEaseMusic | blackmatrix7:NetEaseMusic | `.api.iplay.163.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NetEaseMusic | blackmatrix7:NetEaseMusic | `.hz.netease.com` | 待确认：多个服务共用，应进共享源（第 2 条③），待定 |
| Media/NetEaseMusic | blackmatrix7:NetEaseMusic | `.mam.netease.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NetEaseMusic | blackmatrix7:NetEaseMusic | `.music.163.com.163jiasu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NetEaseMusic | blackmatrix7:NetEaseMusic | `.yun-app.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NetEaseMusic | ACL4SSR:NetEaseMusic | `.api.iplay.163.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NetEaseMusic | ACL4SSR:NetEaseMusic | `.hz.netease.com` | 待确认：多个服务共用，应进共享源（第 2 条③），待定 |
| Media/NetEaseMusic | ACL4SSR:NetEaseMusic | `.mam.netease.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/NetEaseMusic | ACL4SSR:NetEaseMusic | `.music.163.com.163jiasu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `e13252.dscg.akamaiedge.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Netflix | blackmatrix7:Netflix | `h-netflix.online-metrix.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Netflix | blackmatrix7:Netflix | `netflix.com.edgesuite.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Netflix | blackmatrix7:Netflix | `.cookielaw.org` | 不收：公共基础设施，非该服务专属 |
| Media/Netflix | blackmatrix7:Netflix | `.flxvpn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflix.com.edgesuite.net` | 未判定 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest0.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest10.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.netflixdnstest9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.nflximg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.nflxsearch.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | blackmatrix7:Netflix | `.onetrust.com` | 不收：公共基础设施，非该服务专属 |
| Media/Netflix | blackmatrix7:Netflix | `.us-west-2.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Media/Netflix | ACL4SSR:Netflix | `netflix.com.edgesuite.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest0.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.netflixdnstest9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Netflix | ACL4SSR:Netflix | `.nflximg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Niconico | blackmatrix7:Niconico | `.niconico.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Niconico | blackmatrix7:Niconico | `.simg.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Niconico | blackmatrix7:Niconico | `.socdm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/ParamountPlus | blackmatrix7:ParamountPlus | `cbsi.live.ott.irdeto.com` | 未判定 |
| Media/ParamountPlus | blackmatrix7:ParamountPlus | `cbsplaylistserver.aws.syncbak.com` | 未判定 |
| Media/ParamountPlus | blackmatrix7:ParamountPlus | `cbsservice.aws.syncbak.com` | 未判定 |
| Media/ParamountPlus | blackmatrix7:ParamountPlus | `link.theplatform.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/PrimeVideo | blackmatrix7:PrimeVideo | `d1v5ir2lpwr8os.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/PrimeVideo | blackmatrix7:PrimeVideo | `d22qjgkvxw22r6.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/PrimeVideo | blackmatrix7:PrimeVideo | `d25xi40x97liuc.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/PrimeVideo | blackmatrix7:PrimeVideo | `d27xxe7juh1us6.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/PrimeVideo | blackmatrix7:PrimeVideo | `dmqdd6hw24ucf.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/PrimeVideo | blackmatrix7:PrimeVideo | `fls-na.amazon.com` | 待确认：多个服务共用，应进共享源（第 2 条③），待定 |
| Media/SlingTV | blackmatrix7:Sling | `.movenetworks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/SlingTV | blackmatrix7:Sling | `.slinginternational.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/SoundCloud | ACL4SSR:SoundCloud | `.soundcloud.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `audio4-ak-spotify-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `cdn-spotify-experiments.conductrics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `heads-ak-spotify-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `spotify.com.edgesuite.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Spotify | blackmatrix7:Spotify | `spotify.map.fastly.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Spotify | blackmatrix7:Spotify | `spotify.map.fastlylb.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/Spotify | blackmatrix7:Spotify | `.audio-ak-spotify-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `.heads4-ak-spotify-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `.spotify-com.akamaized.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Spotify | blackmatrix7:Spotify | `.spotify-everywhere.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `.spotify.app.link` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Spotify | blackmatrix7:Spotify | `.spotilocal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `bcbolt446c5271-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `edge.api.brightcove.com` | 待确认：多个上游映射到不同服务（Media/TVB / Media/TVer） |
| Media/TVB | blackmatrix7:TVB | `tvbtracking.azurewebsites.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/TVB | blackmatrix7:TVB | `.bigbigshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.content.jwplatform.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.encoretvb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.mytvsuperlimited.hb.omtrdc.net` | 待确认：多个上游映射到不同服务（Media/TVB / Media/MyTVSuper） |
| Media/TVB | blackmatrix7:TVB | `.mytvsuperlimited.sc.omtrdc.net` | 待确认：多个上游映射到不同服务（Media/TVB / Media/MyTVSuper） |
| Media/TVB | blackmatrix7:TVB | `.tvb.com.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.tvbanywhere.com.sg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.tvbc.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.tvbeventpower.com.hk` | 待确认：需新建主库：有独立入口（第 1 条），不并入该服务 |
| Media/TVB | blackmatrix7:TVB | `.tvbweekly.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.tvmedia.net.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVB | blackmatrix7:TVB | `.videos-f.jwpsrv.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/TVB | blackmatrix7:TVB | `.youboranqs01.com` | 待确认：多个上游映射到不同服务（Media/HBO / Media/TVB） |
| Media/TVer | blackmatrix7:TVer | `.dogatch.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TVer | blackmatrix7:TVer | `.edge.api.brightcove.com` | 未判定 |
| Media/TVer | blackmatrix7:TVer | `.gorin.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `00713915daab0be43def5c338c02c80b.dlied1.cdntips.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `17caa75e77d31e1f5a7841e0b3374569.dlied1.cdntips.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `iacc.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `ios.video.mpush.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `rdelivery.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `ts.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `v.streaming.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `video-public-1258344701.shiply-cdn.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `video-search-1258344701.shiply-cdn.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `video-vip-1258344701.shiply-cdn.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `.pgdt.gtimg.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TencentVideo | blackmatrix7:TencentVideo | `.v.smtcdns.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/TencentVideo | ACL4SSR:TencentVideo | `.v.smtcdns.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Tidal | blackmatrix7:TIDAL | `.tidal-cms.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Media/Tidal | blackmatrix7:TIDAL | `.wimpmusic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Tidal | ACL4SSR:TIDAL | `.tidal-cms.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Media/TikTok | blackmatrix7:TikTok | `lf16-effectcdn.byteeffecttos-g.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `lf16-pkgcdn.pitaya-clientai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `p16-tiktokcdn-com.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `trae-api-sg.mchost.guru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.bytegecko-i18n.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.capcut.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.capcutapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.capcutapi.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.capcutstatic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.marscode.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.tiktokd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.tiktokd.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.tiktokmusic.app` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/TikTok | blackmatrix7:TikTok | `.ttwebview.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Twitch | blackmatrix7:Twitch | `.twitch-ext.rootonline.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Twitch | blackmatrix7:Twitch | `.twitchcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Twitch | ACL4SSR:Twitch | `.twitch-ext.rootonline.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Twitch | ACL4SSR:Twitch | `.twitchcdn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Viki | blackmatrix7:Viki | `.kalhlspd-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Viki | blackmatrix7:Viki | `.m-content-viki.s.llnwi.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Media/Viki | blackmatrix7:Viki | `.twemoji.maxcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Viki | blackmatrix7:Viki | `.viki.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Viki | blackmatrix7:Viki | `.vikidash.akamaized.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vhxqa1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vhxqa2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vhxqa3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vhxqa4.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vhxqa6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeo-staging.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeo-staging2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeo.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeobusiness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeogoods.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeoondemand.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Vimeo | blackmatrix7:Vimeo | `.vimeostatus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.ggpht.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.ggpht.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Media/YouTube | blackmatrix7:YouTube | `.video.google.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.wide-youtube.l.google.com` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ae` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.al` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.am` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.at` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.az` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ba` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.be` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.bg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.bh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.bo` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.by` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.cat` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ch` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.cl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.ae` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.at` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.cr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.hu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.il` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.ke` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.ma` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.nz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.th` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.tz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.ug` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.ve` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.za` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.co.zw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ar` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.au` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.az` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.bd` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.bh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.bo` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.br` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.by` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.do` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ec` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ee` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.eg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.es` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.gh` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.gr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.gt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.hn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.hr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.jm` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.jo` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.kw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.lb` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.lv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ly` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.mk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.mt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.mx` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.my` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ng` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ni` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.om` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.pa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.pe` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ph` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.pk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.pt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.py` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.qa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ro` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.sa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.sg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.sv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.tn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.tr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.tw` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ua` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.uy` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.com.ve` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.cr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.cz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.dk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ee` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.es` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.fi` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ge` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.gr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.gt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.hk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.hr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.hu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ie` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.iq` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.is` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.it` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.jo` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.kz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.la` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.lk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.lt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.lu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.lv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ly` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ma` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.md` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.mk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.mn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.mx` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.my` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ng` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ni` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.nl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.no` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.pa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.pe` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ph` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.pk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.pl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.pr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.pt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.qa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ro` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.rs` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.sa` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.se` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.sg` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.si` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.sk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.sn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.soy` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.sv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.tn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ua` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.ug` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.uy` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtube.vn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubeembeddedplayer.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubego.co.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubego.co.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubego.com.br` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubego.id` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubego.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/YouTube | blackmatrix7:YouTube | `.youtubei.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| Media/Youku | blackmatrix7:Youku | `.0co3geye.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.2isbbess.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.33lwhaoinc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.52mtkvideo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.9xsecndns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.b82yxres.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.gamenow.club` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.kumiao.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.kuxiaomiao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.kuxiaomiao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.kuxiaomiao.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.kuxiaomiao.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.ns6mitkxo.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.sk2cdsnw.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.sogoodtech1.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.ukoo.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.wenyupages.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.wingsmobiletek.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.yodou.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.yoku.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.yoqoo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.yoqoo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.yoqoo.net.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.yoqoo.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.youku.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.youku.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Media/Youku | blackmatrix7:Youku | `.youqoo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | blackmatrix7:Bing | `.bing.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Microsoft/Bing | blackmatrix7:Bing | `.bingads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | blackmatrix7:Bing | `.bingagencyawards.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | blackmatrix7:Bing | `.bingapistatistics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | blackmatrix7:Bing | `.bingsandbox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | blackmatrix7:Bing | `.bingvisualsearch.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | blackmatrix7:Bing | `.bingworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Bing | ACL4SSR:Bing | `.bing.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Microsoft/Bing | ACL4SSR:Bing | `.copilot.microsoft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `api.statsig.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `browser-intake-datadoghq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `gateway.bingviz.microsoft.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Microsoft/Copilot | blackmatrix7:Copilot | `gateway.bingviz.microsoftapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `in.appcenter.ms` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `location.microsoft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `openai-api.arkoselabs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `openaicomproductionae4b.blob.core.windows.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `production-openaicom-storage.azureedge.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Microsoft/Copilot | blackmatrix7:Copilot | `static.cloudflareinsights.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `sydney.bing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.algolia.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.api.microsoftapp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.auth0.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.bing-shopping.microsoft-falcon.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.challenges.cloudflare.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.chatgpt.livekit.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.client-api.arkoselabs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.edgeservices.bing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.events.statsigapi.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.featuregates.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.host.livekit.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.identrust.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.intercom.io` | 待确认：多个上游映射到不同服务（Microsoft/Copilot / Media/DAZN） |
| Microsoft/Copilot | blackmatrix7:Copilot | `.intercomcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.launchdarkly.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.observeit.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.openai.com` | 待确认：多个上游映射到不同服务（Microsoft/Copilot / Apple/Developer） |
| Microsoft/Copilot | blackmatrix7:Copilot | `.openaiapi-site.azureedge.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.openaicom.imgix.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.segment.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Copilot | blackmatrix7:Copilot | `.turn.livekit.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Edge | blackmatrix7:MicrosoftEdge | `iecvlist.microsoft.com` | 未判定 |
| Microsoft/OneDrive | blackmatrix7:OneDrive | `.microsoftpersonalcontent.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | blackmatrix7:OneDrive | `.onedrive.live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | blackmatrix7:OneDrive | `.photos.live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | blackmatrix7:OneDrive | `.spoprod-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | blackmatrix7:OneDrive | `.storage.live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | ACL4SSR:OneDrive | `.microsoftpersonalcontent.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | ACL4SSR:OneDrive | `.onedrive.live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | ACL4SSR:OneDrive | `.photos.live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | ACL4SSR:OneDrive | `.spoprod-a.akamaihd.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/OneDrive | ACL4SSR:OneDrive | `.storage.live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Outlook | blackmatrix7:Mail | `apple.imap.mail.yahoo.com` | 未判定 |
| Microsoft/Outlook | blackmatrix7:Mail | `apple.smtp.mail.yahoo.com` | 未判定 |
| Microsoft/Outlook | blackmatrix7:Mail | `.imap.yandex.com` | 未判定 |
| Microsoft/Outlook | blackmatrix7:Mail | `.smtp.yandex.com` | 未判定 |
| Microsoft/Teams | blackmatrix7:Teams | `.teams.cdn.live.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Microsoft/Windows-System | blackmatrix7:MicrosoftEdge | `iecvlist.microsoft.com` | 未判定 |
| Music/Joox | blackmatrix7:JOOX | `.sanook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.cobeuz.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.cobuz.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.cobuzz.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.kobuz.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.at` | 不收：DNS 返回 NXDOMAIN（失效） |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.be` | 不收：DNS 返回 NXDOMAIN（失效） |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.biz` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.ch` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.co.uk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.de` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.eu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.fi` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.gr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.hk` | 不收：DNS 返回 NXDOMAIN（失效） |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.it` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.lt` | 不收：DNS 返回 NXDOMAIN（失效） |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.lu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.pl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.ro` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.se` | 不收：DNS 返回 NXDOMAIN（失效） |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.qobuz.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.quobuz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.quobuz.fr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Music/Qobuz | blackmatrix7:Qobuz | `.static-qobuz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/DingTalk | blackmatrix7:DingTalk | `.dg-work.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/DingTalk | blackmatrix7:DingTalk | `.dingding.xin` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/DingTalk | blackmatrix7:DingTalk | `.lwurl.to` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/DingTalk | blackmatrix7:DingTalk | `.realapp.xin` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Dropbox | blackmatrix7:Dropbox | `.paper-attachments.s3.amazonaws.com` | 不收：公共基础设施，非该服务专属 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.35go.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.35go.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.3ny8.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.3r5y.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.4848360.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.4848360.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.51dzt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.78h34.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.800wen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.93trf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.9724.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.9724.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ahjk34.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.baobianli.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.baobianli.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.baozengzhang.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.beike.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.bestcloudcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.bestclouddns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.bk3r.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cheetahgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cheetahgo.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cheetahmobile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cleanmaster.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcloud.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmadmin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmcmai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmiot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmpc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmsecurity.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmserv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmcmtrans.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.cmdev.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.coh5.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.conew.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.conew.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.crasheye.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.d4z1onkegyrs5.cloudfront.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.d9j8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.dfig0.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.dgk2n.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.di28nl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.diffir.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.djkhgy2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.djrhf0.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.dkhg23.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.docer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.douhuameiquan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.douhuameiquan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.douhuameiquan.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.drivergenius.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.duba.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.duba.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.duojoy.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.dur9.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.erg3r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.fatherai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.firefallgame.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.g768r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.gfh82.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.global-ks-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.h803w.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.hd8y.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.heytime.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.hid98ys.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.hkd82.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.iappsafe.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.iappsafe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.iciba.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.iciba.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.id4r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.id4r.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.idaasksyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ifireeye.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ifireeye.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ihuoyan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ihuoyan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ijinshan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ileopard.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ingags.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ishengdian.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.iuhtg8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.iweikan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ixiede.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.j6n29.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.jkhds872.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.jksdhgu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.jxfeng.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.jxphone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.jxsj2sy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kcdnvip.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.keniu.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kimg.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kingcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kingcloudad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kingmb.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kingmb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kingmobi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kingsoft-office-service.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kisops.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kjsdh6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kmail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ks-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ks-cdn1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ks-cdnv6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ks-live.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksc-test.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kscbigdata.cloud` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kscloudapi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksdhgy.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kshwtj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksmobile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksmobile.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksoapp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksops.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksosoft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksycdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyna.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyun.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyunacc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyunad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyuncdn-k1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyuncdn-k2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyuncdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyuncdnv6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyuncs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyungslb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyungslb2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyunv5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyunv6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyunv7.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ksyunwaf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.kuaipandata.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.lbmobi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.liebao.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.liebao.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.liebaoh5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.liebaopay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ljhks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ljhks.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.marshotspot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.myfiles.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.northgun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.oversea-ks-cdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.papocket.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.pc120.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.prpracg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.q-supreme.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.q-supreme.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.q78s5.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.qinglidashi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.qwe1e.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.qwps.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.qwps.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.r9t1.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.rat3c.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ratingtoken.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.ratingtoken.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.rubylink.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.s-zone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.s7y3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.safeapk.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.safeapp.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.sdg53.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.sdhgu.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.seasungame.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.seasungames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.shangyouxuan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.shkdfua.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.shoujikong.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.showshell.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.skdj5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.skidstorm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.slja2.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.snap-buy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.springen.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.supervisionus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.t4x3.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.t79d6.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.t7rt5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.tellbuy.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.testplus.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.typeeasy.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.typeeasy.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.v78q.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wakaligong.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.weikan.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.whwps.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wps-h5.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpseco.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpsep.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpsgo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpsit.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpske.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpske.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpsmail.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpspay.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpspdf.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpsplus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.wpsxiu.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.x3g1.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiaobaobianli.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiaobaobianli.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiaobaobianli.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xindexuexi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xindexuexi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xishanju.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang01.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang02.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang03.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang04.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang05.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang06.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang07.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang08.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang09.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang10.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang11.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang12.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang13.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang14.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang15.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang16.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang17.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang18.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang19.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutang20.cn` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xiutangh5.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xoyo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xoyobox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xoyocdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xsjcs.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.xsjom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.y78r.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.yingyongso.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.yk72e.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.yt98w.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.z211.top` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.z211.vip` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.zhishifanli.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.zhishifanli.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.zhishifanli.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.zj8t5.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | blackmatrix7:Kingsoft | `.znstartups.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | ACL4SSR:Kingsoft | `.iciba.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Kingsoft | ACL4SSR:Kingsoft | `.ksosoft.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/Notion | blackmatrix7:Notion | `http-inputs-notion.splunkcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Productivity/ProtonMail | blackmatrix7:Protonmail | `.proton.me` | 待确认：后缀会覆盖本库其他服务的规则 |
| PublicService/GovCN | blackmatrix7:GovCN | `.91huayi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.91huayi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.91huayi.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.gov.cn` | 待确认：后缀会覆盖本库其他服务的规则 |
| PublicService/GovCN | blackmatrix7:GovCN | `.heart301.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.henancme.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.huayi.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.huayiweibo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.huayiyuan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.robot301.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.roboticsurg301.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| PublicService/GovCN | blackmatrix7:GovCN | `.scncrc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.shiyanma.org.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.sqpx.org` | 不收：DNS 返回 NXDOMAIN（失效） |
| PublicService/GovCN | blackmatrix7:GovCN | `.wsglw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| PublicService/GovCN | blackmatrix7:GovCN | `.wsglw.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bby.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bbycloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bbycontent.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bbycontent.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bbyintl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bbyurl.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbhy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy-audio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy-communityrelations.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy-giftcard.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy-int.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy-jobs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy.com.mx` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuy24x7solutions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuybusiness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuybusinessadvantageaccount.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuycanada.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuycanada.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuycanadaltd.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuycharityclassic.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuycoffeemakers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyethics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyforbusiness.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuygsm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyideax.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyphotoworkshoptours.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyrewards.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyrewardzone.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuys.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuysgeeksquad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuysolutions.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuystores.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuytradein.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bestbuyus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.besztbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bextbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.bienvenuechezbestbuy.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.cowboom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.dealtree.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.futureshop.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geek-squad-support.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geek-squad.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geek-squad.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geek-squads.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquad.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquad.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquad.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquad.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadcares.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadcentral.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadforums.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadonline.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadprotectionplan.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadservices.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.geeksquadwebroot.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.gscanada.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.gsccdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.gslink.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.initproducts.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.magnoliaav.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.mybestbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.mybestbuyclaims.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.myrewardzone.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.myrz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.onlinegeeksquad.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.pacifickitchenandhome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.rocketfishproducts.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.techliquidators.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.tiendabestbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.unbrandedproducts.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.welcometobestbuy.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.wolfatbestbuy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.wolfatbestbuy.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/BestBuy | blackmatrix7:Bestbuy | `.www-bestbuystores.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/JD | ACL4SSR:JD | `.paipai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/SMZDM | blackmatrix7:SMZDM | `.faxianpindao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/SMZDM | blackmatrix7:SMZDM | `.quaolai.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/SMZDM | blackmatrix7:SMZDM | `.smzdmimg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/SMZDM | blackmatrix7:SMZDM | `.valueq-sea.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/SMZDM | blackmatrix7:SMZDM | `.wanwuzhinan.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/SMZDM | blackmatrix7:SMZDM | `.zdm.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.10035.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.chinadzfp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.cloudytrace.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.cloudytrace.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.cloudytrace.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.laox.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.pinjiago.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.pinjiago.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.redbaby.com.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.sndlj.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.snqrc.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningcdn.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningcdn.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/Suning | blackmatrix7:SuNing | `.suningdns.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningdns.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningdns.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/Suning | blackmatrix7:SuNing | `.suningestate.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suninggslb.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suninggslb.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningholdings.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suninghotel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningmail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningyunyou.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.suningyunyou.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.wuliuyun.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Suning | blackmatrix7:SuNing | `.yifubao.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.ewqcxz.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/Xianyu | blackmatrix7:XianYu | `.hjkhjkl.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/Xianyu | blackmatrix7:XianYu | `.iopiopl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.lkjujm.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/Xianyu | blackmatrix7:XianYu | `.mnbvdfg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.nfmrtfv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.poiuytw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.qazasd.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.redfcv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.svfrrg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.tfgvb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.uyhjnm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.vbmnmy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.wsxsdf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.xcbbtf.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/Xianyu | blackmatrix7:XianYu | `.xianyu.mobi` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.about.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.auction.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.e-bay.it` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay-us.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.cn` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.co.krhe` | 不收：DNS 返回 NXDOMAIN（失效） |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.co.ve` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.co.za` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.com.ar` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.com.ec` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.com.mt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.lt` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.ph` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebay.pk` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebaykorea.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebaymainstreet.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.ebayprivacycenter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.esmplus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.g9.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Shopping/eBay | blackmatrix7:eBay | `.gmarket.co.kr` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Ameba | ACL4SSR:AbemaTV | `.hayabusa.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Daum | blackmatrix7:KakaoTalk | `.daumkakao.io` | 未判定 |
| Social/Daum | blackmatrix7:KakaoTalk | `.daumpotplayer.com` | 未判定 |
| Social/Daum | blackmatrix7:KakaoTalk | `.potplayer.tv` | 未判定 |
| Social/Discord | blackmatrix7:Discord | `.airhorn.solutions` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.airhornbot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.bigbeans.solutions` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.discord-attachments-uploads-prd.storage.googleapis.com` | 不收：公共基础设施，非该服务专属 |
| Social/Discord | blackmatrix7:Discord | `.discordactivities.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.discordapp.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.discordapp.page.link` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.discordcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Discord | blackmatrix7:Discord | `.discordpartygames.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/Discord | blackmatrix7:Discord | `.hammerandchisel.ssl.zendesk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.aboutfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.accessfacebookfromschool.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.acebooik.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.acebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.achat-followers-instagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.acheter-followers-instagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.acheterdesfollowersinstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.acheterfollowersinstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.advancediddetection.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.askfacebook.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.askfacebook.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.atdmt2.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.atlasdmt.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.atlasonepoint.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.atscaleconference.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.binoculus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.bookstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.botorch.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.buck.build` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.buckbuild.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.buyingfacebooklikes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.buyoculus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.careersatfb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.carstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.celebgramme.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.chickstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.china-facebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.click-url.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.como-hackearfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.componentkit.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.crowdtangle.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.dacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.dlfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.dotfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.dotfacebook.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.draftjs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.expresswifi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.f8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faacebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faasbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facbebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facbeok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facboo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facbool.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facboox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faccebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faccebookk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facdbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facdebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.face-book.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceabook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebboc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebboook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebcook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebdok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebgook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebhook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebkkk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebo-ok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboak.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebock.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebocke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebof.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboik.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebokbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebokc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebokk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebokok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebol.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebolk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebomok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooa.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboob.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboobok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboock.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebood.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooe.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboof.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooik.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooik.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooj.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-corp.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-covid-19.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-ebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-forum.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-hardware.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-inc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-login.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-newsroom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-newsroom.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-pmdcenter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-pmdcenter.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-pmdcenter.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-privacy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-program.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-studio.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-support.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-texas-holdem.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook-texas-holdem.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.br` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.ca` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.design` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.hu` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.in` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.nl` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.se` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.shop` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook.wang` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook123.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook30.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook30.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook30.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebook4business.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookadvertisingsecrets.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookappcenter.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookappcenter.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookappcenter.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookatschool.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookawards.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookblueprint.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookbrand.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookbrand.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcanadianelectionintegrityinitiative.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcareer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcheats.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookck.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookclub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookconnect.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookconsultant.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcoronavirus.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcovers.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookcredits.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookdating.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookdevelopergarage.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookdusexe.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookemail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookenespanol.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookexchange.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookexchange.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookflow.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookgames.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookgraphsearch.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookgraphsearch.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookgroups.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookhome.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookhome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookhome.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookhub.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooki.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookinc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookland.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklikeexchange.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklive.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklivestaging.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklivestaging.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklogin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklogin.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookloginhelp.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooklogs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmail.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmanager.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmarketing.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmarketingpartner.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmarketingpartners.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmobile.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookmsn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooknews.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooknfl.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooknude.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookofsex.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpaper.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookphonenumber.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookphoto.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookphotos.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpmdcenter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpoke.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpoke.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpoker.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookpokerchips.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookporn.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookporn.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookporno.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookportal.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookquotes4u.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooks.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksafety.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksecurity.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookshop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksignup.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksite.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookstories.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookstudios.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookstudios.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksupplier.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksuppliers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookswagemea.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookswagstore.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooksz.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookthreads.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooktv.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooktv.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookvacation.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookw.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookwork.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebookworld.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebool.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebool.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebooll.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboon.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboonk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboooik.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceboox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebopk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebpook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebuk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebuok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebvook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebyook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facebzook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facecbgook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facecbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facecbook.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facecook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facecook.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facedbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceebot.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facegbok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facegbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceobk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceobok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceobook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faceook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facerbooik.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facerbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facesbooc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facesounds.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facetook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facevbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facewbook.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facewook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facfebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faciometrics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fackebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facnbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facrbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facvebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facwebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.facxebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fadebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faebookc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faeboook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faecebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faesebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fafacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faicbooc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fasebokk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fasebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faseboox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fasttext.cc` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.favebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.faycbok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fb.careers` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbaddins.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbbmarket.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbboostyourbusiness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbcdn-a.akamaihd.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/Facebook | blackmatrix7:Facebook | `.fbf8.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbfeedback.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbhome.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbidb.io` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbinc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbinfer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbinnovation.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fblitho.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbmarketing.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbmessenger.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbredex.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbreg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbrell.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbrpms.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbsbx.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbsupport-covid.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbthirdpartypixel.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbthirdpartypixel.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbthirdpartypixel.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fbworkmail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fcacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fcaebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fcebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fcebookk.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fcfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fdacebook.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feacboo.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feacbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feacbooke.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fecbbok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fecbooc.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fecbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feceboock.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fecebook.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feceboox.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fececbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.feook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.ferabook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fescebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fesebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.ffacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fgacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.ficeboock.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.flow.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.flow.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.flowtype.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fmcebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fnacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fosebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fpacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fqcebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fracebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freeb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freebasics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freebasics.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freebs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freefacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freefacebook.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freefacebookads.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freefblikes.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.freindfeed.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.frescolib.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.friendbook.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.friendfed.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.friendfeed-api.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.friendfeed-media.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.friendfeed.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.friendfeedmedia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fsacebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fscebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.fundraisingwithfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.funnyfacebook.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.futureofbusinesssurvey.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.gacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.gameroom.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.gfacecbook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.groups.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hackerfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hackfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hackfacebookid.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hacklang.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hhvm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hifacebook.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.howtohackfacebook-account.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.hsfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.httpfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.httpsfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.httpwwwfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.i.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.igcdn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.igtv.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.imstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.imtagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instaadder.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instachecker.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instafallow.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instafollower.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagainer.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagda.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagify.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagmania.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagor.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagram-brand.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagram-engineering.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagram-help.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagram-press.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagram-press.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramci.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramcn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramdi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramhashtags.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramhilecim.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramhilesi.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramium.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramizlenme.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramkusu.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramlogin.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramn.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagrampartners.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramphoto.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramsepeti.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramtakipcisatinal.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramtakiphilesi.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramtips.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagramtr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagran.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagranm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagrem.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagrm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagtram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instagy.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instamgram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instangram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instanttelegram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instaplayer.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instastyle.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.instgram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.intagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.intagrm.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.internet.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.intgram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.ip6.static.sl-reverse.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.kingstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.klik.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.liverail.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.liverail.tv` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.lnstagram-help.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.login-account.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.makeitopen.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.markzuckerberg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.mcrouter.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.mcrouter.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.messengerdevelopers.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.meta.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Social/Facebook | blackmatrix7:Facebook | `.midentsolutions.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.mobilefacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.moneywithfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.myfbfans.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.nbabot.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.newsfeed.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.nextstop.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.ocul.us` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculus-china.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculus2014.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculus3d.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusblog.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusbrand.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculuscasino.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusconnect.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusdiving.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusforbusiness.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusrift.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oculusvr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.ogp.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.oninstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.online-deals.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.online-instagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.onlineinstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.opencreate.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.opengraphprotocol.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.opengraphprotocol.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.parse.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.powersunitedvr.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.pyrobot.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.reachtheworldonfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.react.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.reactjs.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.reactjs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.recoiljs.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.redkix.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.rocksdb.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.rocksdb.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.rocksdb.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.shopfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.sportsfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.sportstream.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.supportfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.terragraph.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.thefacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.thefacebook.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.thefind.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.theinstagramhack.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.toplayerserver.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.viewpointsfromfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.web-instagram.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.whatsapp-plus.info` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.whatsapp-plus.me` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.whatsapp-plus.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.whatsappbrand.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.whyfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.workplaceusecases.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.worldhack.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.www-facebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.wwwfacebok.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.wwwfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.wwwinstagram.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.wwwmfacebook.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.yogalayout.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.zuckerberg.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Facebook | blackmatrix7:Facebook | `.zuckerberg.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Kakao | blackmatrix7:KakaoTalk | `.daumkakao.io` | 未判定 |
| Social/Kakao | blackmatrix7:KakaoTalk | `.daumpotplayer.com` | 未判定 |
| Social/Kakao | blackmatrix7:KakaoTalk | `.potplayer.tv` | 未判定 |
| Social/LINE | blackmatrix7:Line | `.line.me` | 待确认：后缀会覆盖本库其他服务的规则 |
| Social/LINE | blackmatrix7:Line | `.naver.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LINE | blackmatrix7:Line | `.nhncorp.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LINE | ACL4SSR:Line | `.line.me` | 待确认：后缀会覆盖本库其他服务的规则 |
| Social/LINE | ACL4SSR:Line | `.nhncorp.jp` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `e122475.dscg.akamaiedge.net` | 不收：CNAME 目标主机：Surge 按请求主机名匹配，不会命中 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `licdn.cn.cdn20.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/LinkedIn | blackmatrix7:LinkedIn | `linkedin.sc.omtrdc.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `.bizographics.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `.l-0005.dc-msedge.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `.l-0005.l-msedge.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `.licdn.cn` | 待确认：地区版（E-06）：应单独立份，待定 |
| Social/LinkedIn | blackmatrix7:LinkedIn | `.linkedin.cn` | 待确认：地区版（E-06）：应单独立份，待定 |
| Social/Pinterest | blackmatrix7:Pinterest | `.pinterest.ru` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Reddit | blackmatrix7:Reddit | `.reddituploads.com.cdn-cf.behance.net` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/Snapchat | blackmatrix7:Snap | `.snapads.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Snapchat | blackmatrix7:Snap | `.snapkit.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `api.imem.app` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `api.swiftgram.app` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `.mbrx.app` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `.quiz.directory` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `.telega.one` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `.telegram-cdn.org` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/Telegram | blackmatrix7:Telegram | `.telegramdownload.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Telegram | blackmatrix7:Telegram | `.usercontent.dev` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `slife.xy-asia.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `vweixinf.tc.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `wup.imtt.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.iot-tencent.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.map.qq.com` | 待确认：后缀会覆盖本库其他服务的规则 |
| Social/WeChat | blackmatrix7:WeChat | `.qpic.cn` | 待确认：后缀会覆盖本库其他服务的规则 |
| Social/WeChat | blackmatrix7:WeChat | `.up-hl.3g.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.vweixinthumb.tc.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.wechatlegal.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.wechatos.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.wechatpay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | blackmatrix7:WeChat | `.wxs.qq.com` | 不收：DNS 返回 NXDOMAIN（失效） |
| Social/WeChat | blackmatrix7:WeChat | `.yun-hl.3g.qq.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | ACL4SSR:Wechat | `.qpic.cn` | 待确认：后缀会覆盖本库其他服务的规则 |
| Social/WeChat | ACL4SSR:Wechat | `.wechatlegal.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WeChat | ACL4SSR:Wechat | `.wechatpay.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/WhatsApp | blackmatrix7:Whatsapp | `.bintray.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | blackmatrix7:Twitter | `.ads-twitter.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | blackmatrix7:Twitter | `.tellapart.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | blackmatrix7:Twitter | `.twimg.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | blackmatrix7:Twitter | `.twimg.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | blackmatrix7:Twitter | `.twitteroauth.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | blackmatrix7:Twitter | `.twvid.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | ACL4SSR:Twitter | `.twimg.co` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/X | ACL4SSR:Twitter | `.twimg.org` | 待确认：官方入口页未引用，缺少第一方依据 |
| Social/Xiaohongshu | blackmatrix7:XiaoHongShu | `.fengkongcloud.com` | 待确认：官方入口页未引用，缺少第一方依据 |
| Travel/Tongcheng | blackmatrix7:TongCheng | `.17u.net` | 待确认：官方入口页未引用，缺少第一方依据 |
| Travel/Tongcheng | blackmatrix7:TongCheng | `.17usoft.net` | 待确认：官方入口页未引用，缺少第一方依据 |
