# 域名依据

本页记录收录依据。厂商网络清单、官方入口、资源引用和跳转的证明范围不同。后两类只能说明服务使用过相应主机，不能证明整域专属或实时可用。未取得足够依据的条目列在[待复核清单](REVIEW.md)。

带 `*.` 的条目表示本库使用 `DOMAIN-SUFFIX`，覆盖根域及所有子域。该标记不代表服务商公布了通配符。其余条目为 `DOMAIN` 精确匹配。链接仅供核对，规则运行时不依赖外部资料。

## [Apple · 企业网络主机清单](https://support.apple.com/en-us/101555)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Apple/AppleIntelligence](Surge/Apple/AppleIntelligence.list) | `apple-relay.apple.com`、`apple-relay.cloudflare.com`、`apple-relay.fastly-edge.com`、`apple-relay.mask.apple-dns.net`、`cp4.cloudflare.com` |
| [Apple/AppleIntelligence](Surge/Apple/AppleIntelligence.list) | `guzzoni.apple.com` |
| [Apple/AppleIntelligence](Surge/Apple/AppleIntelligence.list) | `*.smoot.apple.com` |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `account.apple.com`、`idmsa.apple.com`、`appleid.cdn-apple.com`、`gsa.apple.com` |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `*.apps.apple.com`、`bag.itunes.apple.com`、`buy.itunes.apple.com`、`init.itunes.apple.com`、`iosapps.itunes.apple.com`、`osxapps.itunes.apple.com`、`se.itunes.apple.com`、`su.itunes.apple.com` |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `*.mzstatic.com` |
| [Apple/AppleMaps](Surge/Apple/AppleMaps.list) | `*.apple-mapkit.com` |
| [Apple/Push](Surge/Apple/Push.list) | `*.push.apple.com` |
| [Apple/iCloud](Surge/Apple/iCloud.list) | `*.icloud.com`、`*.icloud.com.cn`、`*.icloud-content.com`、`*.icloud.apple.com`、`*.apple-cloudkit.com`、`*.apple-livephotoskit.com`、`*.apzones.com`、`*.iwork.apple.com` |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `appldnld.apple.com`、`configuration.apple.com`、`gdmf.apple.com`、`gg.apple.com`、`ig.apple.com`、`mesu.apple.com`、`oscdn.apple.com`、`osrecovery.apple.com`、`skl.apple.com`、`swcdn.apple.com`、`swdist.apple.com`、`swdownload.apple.com`、`swscan.apple.com`、`updates-http.cdn-apple.com`、`updates.cdn-apple.com`、`gdmf-ados.apple.com`、`gsra.apple.com`、`wkms-public.apple.com`、`fcs-keys-pub-prod.cdn-apple.com` |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `bpapi.apple.com`、`cssubmissions.apple.com`、`fba.apple.com` |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `lcdn-registration.apple.com`、`suconfig.apple.com`、`lcdn-locator.apple.com`、`serverstatus.apple.com` |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `albert.apple.com`、`captive.apple.com`、`sq-device.apple.com` |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `deviceenrollment.apple.com`、`deviceservices-external.apple.com`、`iprofiles.apple.com`、`mdmenrollment.apple.com`、`axm-servicediscovery.apple.com`、`axm-adm-enroll.apple.com`、`axm-adm-mdm.apple.com`、`axm-adm-scep.apple.com` |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `*.business.apple.com`、`api-business.apple.com`、`api.ent.apple.com` |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `*.school.apple.com`、`api-school.apple.com`、`api.edu.apple.com`、`upload.appleschoolcontent.com`、`pg-bootstrap.itunes.apple.com`、`cls-iosclient.itunes.apple.com`、`cls-ingest.itunes.apple.com` |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `time.apple.com`、`time-ios.apple.com`、`time-macos.apple.com` |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `certs.apple.com`、`crl.apple.com`、`ocsp.apple.com`、`ocsp2.apple.com`、`valid.apple.com` |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `ppq.apple.com`、`*.appattest.apple.com` |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `app-site-association.cdn-apple.com`、`app-site-association.networking.apple` |
| [Apple/Developer](Surge/Apple/Developer.list) | `devimages-cdn.apple.com`、`playground-assets-cdn.apple.com`、`playground-cdn.apple.com` |

## [OpenAI · ChatGPT 网络要求](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)

| 规则文件 | 匹配范围 |
| --- | --- |
| [AI/ChatGPT](Surge/AI/ChatGPT.list) | `*.chatgpt.com`、`*.oaistatic.com`、`*.oaiusercontent.com`、`chat.openai.com`、`android.chat.openai.com`、`desktop.chat.openai.com`、`ios.chat.openai.com`、`tcr9i.chat.openai.com` |
| [AI/OpenAI-Auth](Surge/AI/OpenAI-Auth.list) | `*.auth.openai.com`、`auth0.openai.com` |
| [AI/OpenAI-API](Surge/AI/OpenAI-API.list) | `cdn.platform.openai.com` |

## [OpenAI · API 参考](https://platform.openai.com/docs/api-reference/introduction)

| 规则文件 | 匹配范围 |
| --- | --- |
| [AI/OpenAI-API](Surge/AI/OpenAI-API.list) | `api.openai.com` |

## [Anthropic · Claude Code 网络要求](https://code.claude.com/docs/en/network-config)

| 规则文件 | 匹配范围 |
| --- | --- |
| [AI/Anthropic-API](Surge/AI/Anthropic-API.list) | `api.anthropic.com`、`platform.claude.com` |
| [AI/Claude](Surge/AI/Claude.list) | `mcp-proxy.anthropic.com`、`assets-proxy.anthropic.com` |

## [GitHub · Copilot 服务端点](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)

| 规则文件 | 匹配范围 |
| --- | --- |
| [AI/GitHubCopilot](Surge/AI/GitHubCopilot.list) | `*.githubcopilot.com`、`copilot-proxy.githubusercontent.com`、`origin-tracker.githubusercontent.com`、`production-copilot-host.webpubsub.azure.com`、`production-copilot-host-centralus.webpubsub.azure.com`、`production-copilot-host-centralus-02.webpubsub.azure.com`、`production-copilot-host-eastasia.webpubsub.azure.com`、`production-copilot-host-austriaeast.webpubsub.azure.com`、`production-copilot-host-westus.webpubsub.azure.com`、`production-copilot-host-westus3.webpubsub.azure.com` |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `avatars.githubusercontent.com` |

## [GitHub · Meta API 的 domains 字段](https://api.github.com/meta)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `*.github.com`、`*.githubassets.com`、`*.github.dev`、`*.ghcr.io`、`objects.githubusercontent.com`、`objects-origin.githubusercontent.com`、`github-releases.githubusercontent.com`、`github-registry-files.githubusercontent.com`、`release-assets.githubusercontent.com`、`*.actions.githubusercontent.com`、`mavenregistryv2prod.blob.core.windows.net`、`npmregistryv2prod.blob.core.windows.net`、`nugetregistryv2prod.blob.core.windows.net`、`rubygemsregistryv2prod.blob.core.windows.net` |

## [Docker · Desktop 网络端点](https://docs.docker.com/desktop/setup/allow-list/)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Developer/Docker](Surge/Developer/Docker.list) | `dhi.io`、`docker-pinata-support.s3.amazonaws.com` |

## [Google · Meet 网络要求](https://support.google.com/a/answer/1279090?hl=en)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Google/Meet](Surge/Google/Meet.list) | `meet.google.com`、`meetings.googleapis.com`、`stream.meet.google.com` |
| [Google/Accounts](Surge/Google/Accounts.list) | `accounts.google.com` |

## [Google · 云端硬盘和协作平台网络要求](https://support.google.com/a/answer/2589954?hl=en)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Google/Drive](Surge/Google/Drive.list) | `*.drive.google.com`、`drive.usercontent.google.com`、`googledrive.com`、`drive-data-export.usercontent.google.com`、`drive-data-export-eu.usercontent.google.com` |
| [Google/Docs](Surge/Google/Docs.list) | `*.docs.google.com`、`sheets.google.com`、`slides.google.com` |
| [Google/Docs](Surge/Google/Docs.list) | `*.sites.google.com` |
| [Google/Docs](Surge/Google/Docs.list) | `script.google.com` |
| [Google/Accounts](Surge/Google/Accounts.list) | `takeout.google.com` |

## [Firebase · FCM 网络要求](https://firebase.google.com/docs/cloud-messaging/network-configuration)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Google/FCM](Surge/Google/FCM.list) | `mtalk.google.com`、`fcm.googleapis.com`、`mtalk4.google.com`、`mtalk-dev.google.com`、`mtalk-staging.google.com`、`alt1-mtalk.google.com`、`alt2-mtalk.google.com`、`alt3-mtalk.google.com`、`alt4-mtalk.google.com`、`alt5-mtalk.google.com`、`alt6-mtalk.google.com`、`alt7-mtalk.google.com`、`alt8-mtalk.google.com` |

## [Microsoft 365 · 全球版服务端点](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `account.live.com`、`login.live.com`、`login.microsoft.com`、`login.microsoftonline.com`、`login.windows.net`、`login-us.microsoftonline.com`、`login.microsoftonline-p.com`、`logincert.microsoftonline.com`、`loginex.microsoftonline.com`、`device.login.microsoftonline.com`、`ccs.login.microsoftonline.com`、`passwordreset.microsoftonline.com`、`api.passwordreset.microsoftonline.com`、`*.auth.microsoft.com`、`*.msftidentity.com`、`*.msauth.net`、`*.msauthimages.net`、`*.msftauth.net`、`*.msftauthimages.net` |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `www.microsoft365.com`、`officecdn.microsoft.com`、`*.officeapps.live.com`、`*.online.office.com`、`office.live.com`、`officeclient.microsoft.com`、`office15client.microsoft.com`、`appsforoffice.microsoft.com` |
| [Microsoft/Teams](Surge/Microsoft/Teams.list) | `*.teams.microsoft.com`、`*.teams.cloud.microsoft` |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `outlook.office.com`、`outlook.office365.com`、`smtp.office365.com`、`outlook.cloud.microsoft`、`www.outlook.com`、`*.outlookmobile.com` |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `oneclient.sfx.ms` |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `*.onenote.com` |
| [Microsoft/SharePoint](Surge/Microsoft/SharePoint.list) | `*.sharepoint.com`、`*.sharepointonline.com`、`spoprod-a.akamaihd.net` |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `graph.microsoft.com`、`graph.windows.net` |
| [Microsoft/PowerPlatform](Surge/Microsoft/PowerPlatform.list) | `*.flow.microsoft.com`、`*.powerapps.com`、`*.powerautomate.com` |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `sway.com`、`www.sway.com`、`eus-www.sway-cdn.com`、`wus-www.sway-cdn.com`、`eus-www.sway-extensions.com`、`wus-www.sway-extensions.com` |

## 第一阶段补充依据

一行对应一条匹配条件。部分页面因地区而异，客户端静态资源的版本链接可能随发布变更。

### AI

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [AI/Anthropic](Surge/AI/Anthropic.list) | `anthropic.com` | [anthropic.com](https://anthropic.com) | anthropic.com → www.anthropic.com |
| [AI/Anthropic](Surge/AI/Anthropic.list) | `docs.anthropic.com` | [docs.anthropic.com](https://docs.anthropic.com) | docs.anthropic.com → platform.claude.com |
| [AI/Anthropic](Surge/AI/Anthropic.list) | `www.anthropic.com` | [www.anthropic.com](https://www.anthropic.com) | 官方入口 www.anthropic.com |
| [AI/Anthropic-API](Surge/AI/Anthropic-API.list) | `console.anthropic.com` | [console.anthropic.com](https://console.anthropic.com) | console.anthropic.com → platform.claude.com |
| [AI/Claude](Surge/AI/Claude.list) | `*.claude.ai` | [claude.ai](https://claude.ai) | 官方入口 claude.ai |
| [AI/Claude](Surge/AI/Claude.list) | `*.claudeusercontent.com` | [docs.anthropic.com](https://docs.anthropic.com) | 资料或网页引用 www.claudeusercontent.com |
| [AI/Cursor](Surge/AI/Cursor.list) | `*.cursor.com` | [cursor.com](https://cursor.com) | 官方入口 cursor.com |
| [AI/Cursor](Surge/AI/Cursor.list) | `*.cursor.sh` | [cursor.sh](https://cursor.sh) | cursor.sh → cursor.com |
| [深度求索 · DeepSeek](Surge/AI/DeepSeek.list) | `*.deepseek.com` | [deepseek.com](https://deepseek.com) | 官方入口 deepseek.com |
| [豆包 · Doubao](Surge/AI/Doubao.list) | `*.doubao.com` | [www.doubao.com](https://www.doubao.com) | 官方入口 www.doubao.com |
| [AI/Gemini](Surge/AI/Gemini.list) | `aistudio.google.com` | [aistudio.google.com](https://aistudio.google.com) | 官方入口 aistudio.google.com |
| [AI/Gemini](Surge/AI/Gemini.list) | `gemini.google.com` | [gemini.google.com](https://gemini.google.com) | 官方入口 gemini.google.com |
| [AI/Gemini](Surge/AI/Gemini.list) | `generativelanguage.googleapis.com` | [generativelanguage.googleapis.com](https://generativelanguage.googleapis.com/$discovery/rest?version=v1beta) | 官方入口 generativelanguage.googleapis.com |
| [AI/Grok](Surge/AI/Grok.list) | `*.grok.com` | [grok.com](https://grok.com) | 官方入口 grok.com |
| [AI/HuggingFace](Surge/AI/HuggingFace.list) | `*.hf.co` | [hf.co](https://hf.co) | hf.co → huggingface.co |
| [AI/HuggingFace](Surge/AI/HuggingFace.list) | `*.hf.space` | [huggingface.co](https://huggingface.co/docs/hub/spaces-embed) | 资料或网页引用 hf.space |
| [AI/HuggingFace](Surge/AI/HuggingFace.list) | `*.huggingface.co` | [huggingface.co](https://huggingface.co) | 官方入口 huggingface.co |
| [Kimi 智能助手 · Kimi](Surge/AI/Kimi.list) | `*.kimi.com` | [www.kimi.com](https://www.kimi.com) | 官方入口 www.kimi.com |
| [AI/Kimi](Surge/AI/Kimi.list) | `kimi.moonshot.cn` | [kimi.moonshot.cn](https://kimi.moonshot.cn) | kimi.moonshot.cn → www.kimi.com |
| [AI/Midjourney](Surge/AI/Midjourney.list) | `*.midjourney.com` | [www.midjourney.com](https://www.midjourney.com) | 官方入口 www.midjourney.com |
| [AI/Mistral](Surge/AI/Mistral.list) | `*.mistral.ai` | [mistral.ai](https://mistral.ai) | 官方入口 mistral.ai |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `help.openai.com` | [help.openai.com](https://help.openai.com) | 官方入口 help.openai.com |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `openai.com` | [openai.com](https://openai.com) | 官方入口 openai.com |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `status.openai.com` | [status.openai.com](https://status.openai.com) | 官方入口 status.openai.com |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `www.openai.com` | [www.openai.com](https://www.openai.com) | www.openai.com → openai.com |
| [AI/OpenAI-API](Surge/AI/OpenAI-API.list) | `platform.openai.com` | [platform.openai.com](https://platform.openai.com) | 官方入口 platform.openai.com |
| [AI/Perplexity](Surge/AI/Perplexity.list) | `*.perplexity.ai` | [www.perplexity.ai](https://www.perplexity.ai) | 官方入口 www.perplexity.ai |
| [AI/Poe](Surge/AI/Poe.list) | `*.poe.com` | [poe.com](https://poe.com) | 官方入口 poe.com |
| [通义千问 · Qwen](Surge/AI/Qwen.list) | `*.qwen.ai` | [qwen.ai](https://qwen.ai) | 官方入口 qwen.ai |
| [AI/Qwen](Surge/AI/Qwen.list) | `tongyi.aliyun.com` | [tongyi.aliyun.com](https://tongyi.aliyun.com) | 仅确认跳转目标 qianwen.aliyun.com |

### Apple

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `appleid.apple.com` | [developer.apple.com](https://developer.apple.com/tutorials/data/documentation/signinwithapplerestapi/generate-and-validate-tokens.json) | 资料或网页引用 appleid.apple.com |
| [Apple/AppleMaps](Surge/Apple/AppleMaps.list) | `maps.apple.com` | [maps.apple.com](https://maps.apple.com) | 官方入口 maps.apple.com |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `api.music.apple.com` | [developer.apple.com](https://developer.apple.com/tutorials/data/documentation/applemusicapi/generating-developer-tokens.json) | 资料或网页引用 api.music.apple.com |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `music.apple.com` | [music.apple.com](https://music.apple.com) | 官方入口 music.apple.com |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `podcasts.apple.com` | [podcasts.apple.com](https://podcasts.apple.com) | 官方入口 podcasts.apple.com |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `podcastsconnect.apple.com` | [podcastsconnect.apple.com](https://podcastsconnect.apple.com) | podcastsconnect.apple.com → idmsa.apple.com |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `checkcoverage.apple.com` | [checkcoverage.apple.com](https://checkcoverage.apple.com) | 官方入口 checkcoverage.apple.com |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `getsupport.apple.com` | [getsupport.apple.com](https://getsupport.apple.com) | 官方入口 getsupport.apple.com |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `*.support.apple.com` | [support.apple.com](https://support.apple.com) | 官方入口 support.apple.com |
| [Apple/AppleTV](Surge/Apple/AppleTV.list) | `tv.apple.com` | [tv.apple.com](https://tv.apple.com) | 官方入口 tv.apple.com |
| [Apple/AppleTV](Surge/Apple/AppleTV.list) | `uts-api.itunes.apple.com` | [tv.apple.com](https://tv.apple.com) | 资料或网页引用 uts-api.itunes.apple.com |
| [Apple/Developer](Surge/Apple/Developer.list) | `appstoreconnect.apple.com` | [appstoreconnect.apple.com](https://appstoreconnect.apple.com) | 官方入口 appstoreconnect.apple.com |
| [Apple/Developer](Surge/Apple/Developer.list) | `*.developer.apple.com` | [developer.apple.com](https://developer.apple.com) | 官方入口 developer.apple.com |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `testflight.apple.com` | [testflight.apple.com](https://testflight.apple.com) | 官方入口 testflight.apple.com |

### Developer

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Developer/Bitbucket](Surge/Developer/Bitbucket.list) | `*.bitbucket.io` | [support.atlassian.com](https://support.atlassian.com/bitbucket-cloud/docs/publishing-a-website-on-bitbucket-cloud/) | 资料或网页引用 bitbucket.io |
| [Developer/Bitbucket](Surge/Developer/Bitbucket.list) | `*.bitbucket.org` | [bitbucket.org](https://bitbucket.org) | 官方入口 bitbucket.org |
| [Developer/Codeberg](Surge/Developer/Codeberg.list) | `*.codeberg.org` | [codeberg.org](https://codeberg.org) | 官方入口 codeberg.org |
| [Developer/Crates](Surge/Developer/Crates.list) | `*.crates.io` | [doc.rust-lang.org](https://doc.rust-lang.org/cargo/guide/dependencies.html) | 资料或网页引用 crates.io |
| [Developer/Docker](Surge/Developer/Docker.list) | `*.docker.com` | [www.docker.com](https://www.docker.com) | 官方入口 www.docker.com |
| [Developer/Docker](Surge/Developer/Docker.list) | `*.docker.io` | [docs.docker.com](https://docs.docker.com/desktop/setup/allow-list/) | 资料或网页引用 auth.docker.io |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `camo.githubusercontent.com` | [docs.github.com](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls) | 资料或网页引用 camo.githubusercontent.com |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `raw.githubusercontent.com` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | VS Code 官方文档明确列为 GitHub 原始内容主机 |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `user-images.githubusercontent.com` | [docs.npmjs.com](https://docs.npmjs.com/cli/v11/using-npm/registry) | npm 官方文档引用 GitHub 用户图片，属于跨站引用 |
| [Developer/GitLab](Surge/Developer/GitLab.list) | `*.gitlab-static.net` | [docs.gitlab.com](https://docs.gitlab.com/user/gitlab_com/) | 资料或网页引用 cdn.registry.gitlab-static.net |
| [Developer/GitLab](Surge/Developer/GitLab.list) | `*.gitlab.com` | [www.gitlab.com](https://www.gitlab.com) | www.gitlab.com → about.gitlab.com |
| [Developer/Gitee](Surge/Developer/Gitee.list) | `*.gitee.com` | [gitee.com](https://gitee.com) | 官方入口 gitee.com |
| [Developer/Go](Surge/Developer/Go.list) | `*.go.dev` | [go.dev](https://go.dev) | 官方入口 go.dev |
| [Developer/Go](Surge/Developer/Go.list) | `*.golang.org` | [golang.org](https://golang.org) | golang.org → go.dev |
| [Developer/Homebrew](Surge/Developer/Homebrew.list) | `*.brew.sh` | [brew.sh](https://brew.sh) | 官方入口 brew.sh |
| [Developer/JetBrains](Surge/Developer/JetBrains.list) | `*.jetbrains.com` | [www.jetbrains.com](https://www.jetbrains.com) | 官方入口 www.jetbrains.com |
| [Developer/Maven](Surge/Developer/Maven.list) | `central.sonatype.com` | [central.sonatype.com](https://central.sonatype.com) | 官方入口 central.sonatype.com |
| [Developer/Maven](Surge/Developer/Maven.list) | `repo.maven.apache.org` | [repo.maven.apache.org](https://repo.maven.apache.org/maven2/) | 官方入口 repo.maven.apache.org |
| [Developer/Maven](Surge/Developer/Maven.list) | `repo1.maven.org` | [repo1.maven.org](https://repo1.maven.org/maven2/) | 官方入口 repo1.maven.org |
| [Developer/Maven](Surge/Developer/Maven.list) | `search.maven.org` | [search.maven.org](https://search.maven.org) | 官方入口 search.maven.org |
| [Developer/NPM](Surge/Developer/NPM.list) | `*.npmjs.com` | [docs.npmjs.com](https://docs.npmjs.com/cli/v11/using-npm/registry) | 官方入口 docs.npmjs.com |
| [Developer/NPM](Surge/Developer/NPM.list) | `*.npmjs.org` | [docs.npmjs.com](https://docs.npmjs.com/cli/v11/using-npm/registry) | 资料或网页引用 registry.npmjs.org |
| [Developer/NuGet](Surge/Developer/NuGet.list) | `*.nuget.org` | [www.nuget.org](https://www.nuget.org) | 官方入口 www.nuget.org |
| [Developer/PyPI](Surge/Developer/PyPI.list) | `files.pythonhosted.org` | [pypi.org](https://pypi.org/simple/pip/) | 资料或网页引用 files.pythonhosted.org |
| [Developer/PyPI](Surge/Developer/PyPI.list) | `*.pypi.org` | [pypi.org](https://pypi.org) | 官方入口 pypi.org |
| [Developer/PyPI](Surge/Developer/PyPI.list) | `pypi.python.org` | [pypi.python.org](https://pypi.python.org) | pypi.python.org → pypi.org |
| [Developer/Rust](Surge/Developer/Rust.list) | `*.rust-lang.org` | [www.rust-lang.org](https://www.rust-lang.org) | www.rust-lang.org → rust-lang.org |
| [Developer/Rust](Surge/Developer/Rust.list) | `*.rustup.rs` | [rustup.rs](https://rustup.rs) | 官方入口 rustup.rs |
| [Developer/StackOverflow](Surge/Developer/StackOverflow.list) | `*.stackoverflow.com` | [stackoverflow.com](https://stackoverflow.com) | 官方入口 stackoverflow.com |
| [Developer/Unity](Surge/Developer/Unity.list) | `*.unity.com` | [unity.com](https://unity.com) | 官方入口 unity.com |
| [Developer/Unity](Surge/Developer/Unity.list) | `*.unity3d.com` | [unity3d.com](https://unity3d.com) | unity3d.com → unity.com |
| [Developer/UnrealEngine](Surge/Developer/UnrealEngine.list) | `*.unrealengine.com` | [www.unrealengine.com](https://www.unrealengine.com) | 官方入口 www.unrealengine.com |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `code.visualstudio.com` | [code.visualstudio.com](https://code.visualstudio.com) | 官方入口 code.visualstudio.com |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `update.code.visualstudio.com` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | 资料或网页引用 update.code.visualstudio.com |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `*.vscode-cdn.net` | [vscode.dev](https://vscode.dev) | 资料或网页引用 main.vscode-cdn.net |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `vscode.dev` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | 资料或网页引用 vscode.dev |

### Game

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [暴雪战网 · Blizzard](Surge/Game/Blizzard.list) | `*.battle.net` | [www.blizzard.com](https://www.blizzard.com) | 资料或网页引用 battle.net |
| [Game/Blizzard](Surge/Game/Blizzard.list) | `*.blizzard.com` | [www.blizzard.com](https://www.blizzard.com) | 官方入口 www.blizzard.com |
| [Game/EA](Surge/Game/EA.list) | `*.ea.com` | [www.ea.com](https://www.ea.com) | 官方入口 www.ea.com |
| [Game/EpicGames](Surge/Game/EpicGames.list) | `*.epicgames.com` | [www.epicgames.com](https://www.epicgames.com) | www.epicgames.com → store.epicgames.com |
| [Game/EpicGames](Surge/Game/EpicGames.list) | `*.epicgames.dev` | [dev.epicgames.com](https://dev.epicgames.com/docs/web-api-ref/authentication) | 资料或网页引用 api.epicgames.dev |
| [Game/Minecraft](Surge/Game/Minecraft.list) | `*.minecraft.net` | [www.minecraft.net](https://www.minecraft.net) | 官方入口 www.minecraft.net |
| [Game/Minecraft](Surge/Game/Minecraft.list) | `*.minecraftservices.com` | [www.minecraft.net](https://www.minecraft.net/etc.clientlibs/minecraftnet/clientlibs/clientlib-site.min.10102820261204114323000096736291796712607346.js) | 官网客户端引用 api.minecraftservices.com |
| [Game/Minecraft](Surge/Game/Minecraft.list) | `*.mojang.com` | [mojang.com](https://mojang.com) | mojang.com → www.minecraft.net |
| [任天堂 · Nintendo](Surge/Game/Nintendo.list) | `*.nintendo.co.jp` | [www.nintendo.co.jp](https://www.nintendo.co.jp) | www.nintendo.co.jp → www.nintendo.com |
| [Game/Nintendo](Surge/Game/Nintendo.list) | `*.nintendo.com` | [www.nintendo.com](https://www.nintendo.com) | 官方入口 www.nintendo.com |
| [Game/Nintendo](Surge/Game/Nintendo.list) | `*.nintendo.net` | [www.nintendo.com](https://www.nintendo.com) | 资料或网页引用 atum-img-lp1.cdn.nintendo.net |
| [索尼 PlayStation · PlayStation](Surge/Game/PlayStation.list) | `*.playstation.com` | [www.playstation.com](https://www.playstation.com) | 官方入口 www.playstation.com |
| [Game/PlayStation](Surge/Game/PlayStation.list) | `*.playstation.net` | [www.playstation.com](https://www.playstation.com) | 资料或网页引用 partners.playstation.net |
| [Game/RiotGames](Surge/Game/RiotGames.list) | `*.leagueoflegends.com` | [www.leagueoflegends.com](https://www.leagueoflegends.com) | 官方入口 www.leagueoflegends.com |
| [Game/RiotGames](Surge/Game/RiotGames.list) | `*.playvalorant.com` | [playvalorant.com](https://playvalorant.com) | 官方入口 playvalorant.com |
| [Game/RiotGames](Surge/Game/RiotGames.list) | `*.riotcdn.net` | [playvalorant.com](https://playvalorant.com/en-us/download/) | 资料或网页引用 valorant.secure.dyn.riotcdn.net |
| [Game/RiotGames](Surge/Game/RiotGames.list) | `*.riotgames.com` | [www.riotgames.com](https://www.riotgames.com) | 官方入口 www.riotgames.com |
| [Game/Roblox](Surge/Game/Roblox.list) | `*.rbxcdn.com` | [www.roblox.com](https://www.roblox.com) | 资料或网页引用 js.rbxcdn.com |
| [Game/Roblox](Surge/Game/Roblox.list) | `*.roblox.com` | [www.roblox.com](https://www.roblox.com) | 官方入口 www.roblox.com |
| [Steam 社区 · SteamCommunity](Surge/Game/SteamCommunity.list) | `avatars.fastly.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 资料或网页引用 avatars.fastly.steamstatic.com |
| [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `clan.fastly.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 资料或网页引用 clan.fastly.steamstatic.com |
| [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `community.fastly.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 资料或网页引用 community.fastly.steamstatic.com |
| [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `*.steamcommunity.com` | [steamcommunity.com](https://steamcommunity.com) | 官方入口 steamcommunity.com |
| [Steam 下载 · SteamDownload](Surge/Game/SteamDownload.list) | `*.steamcontent.com` | [help.steampowered.com](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB) | 资料或网页引用 steamcontent.com |
| [Steam 共享资源 · SteamShared](Surge/Game/SteamShared.list) | `api.steampowered.com` | [partner.steamgames.com](https://partner.steamgames.com/doc/webapi_overview) | 资料或网页引用 api.steampowered.com |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `cdn.fastly.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 资料或网页引用 cdn.fastly.steamstatic.com |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `help.steampowered.com` | [help.steampowered.com](https://help.steampowered.com) | 官方入口 help.steampowered.com |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `login.steampowered.com` | [store.steampowered.com](https://store.steampowered.com) | 资料或网页引用 login.steampowered.com |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `shared.fastly.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 资料或网页引用 shared.fastly.steamstatic.com |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `video.fastly.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 资料或网页引用 video.fastly.steamstatic.com |
| [Steam 商店 · SteamStore](Surge/Game/SteamStore.list) | `checkout.steampowered.com` | [store.steampowered.com](https://store.steampowered.com) | 资料或网页引用 checkout.steampowered.com |
| [Game/SteamStore](Surge/Game/SteamStore.list) | `store.fastly.steamstatic.com` | [store.steampowered.com](https://store.steampowered.com) | 资料或网页引用 store.fastly.steamstatic.com |
| [Game/SteamStore](Surge/Game/SteamStore.list) | `store.steampowered.com` | [store.steampowered.com](https://store.steampowered.com) | 官方入口 store.steampowered.com |
| [Game/Ubisoft](Surge/Game/Ubisoft.list) | `*.ubi.com` | [www.ubi.com](https://www.ubi.com) | www.ubi.com → www.ubisoft.com |
| [Game/Ubisoft](Surge/Game/Ubisoft.list) | `*.ubisoft.com` | [www.ubisoft.com](https://www.ubisoft.com) | 官方入口 www.ubisoft.com |
| [Game/Ubisoft](Surge/Game/Ubisoft.list) | `*.ubisoftconnect.com` | [ubisoftconnect.com](https://ubisoftconnect.com) | ubisoftconnect.com → www.ubisoft.com |
| [Game/Xbox](Surge/Game/Xbox.list) | `*.xbox.com` | [www.xbox.com](https://www.xbox.com) | 官方入口 www.xbox.com |
| [Game/Xbox](Surge/Game/Xbox.list) | `*.xboxlive.com` | [www.minecraft.net](https://www.minecraft.net) | 资料或网页引用 sisu.xboxlive.com |
| [Game/Xbox](Surge/Game/Xbox.list) | `*.xboxservices.com` | [www.xbox.com](https://www.xbox.com) | 资料或网页引用 assets.xboxservices.com |

### Google

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Google/Accounts](Surge/Google/Accounts.list) | `oauth2.googleapis.com` | [developers.google.com](https://developers.google.com/identity/protocols/oauth2/web-server) | 资料或网页引用 oauth2.googleapis.com |
| [Google/Calendar](Surge/Google/Calendar.list) | `calendar-json.googleapis.com` | [calendar-json.googleapis.com](https://calendar-json.googleapis.com/$discovery/rest?version=v3) | 官方入口 calendar-json.googleapis.com |
| [Google/Calendar](Surge/Google/Calendar.list) | `calendar.google.com` | [calendar.google.com](https://calendar.google.com) | 官方入口 calendar.google.com |
| [Google/Cloud](Surge/Google/Cloud.list) | `cloud.google.com` | [cloud.google.com](https://cloud.google.com) | 官方入口 cloud.google.com |
| [Google/Cloud](Surge/Google/Cloud.list) | `console.cloud.google.com` | [console.cloud.google.com](https://console.cloud.google.com) | console.cloud.google.com → accounts.google.com |
| [Google/Docs](Surge/Google/Docs.list) | `docs.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 资料或网页引用 docs.googleapis.com |
| [Google/Docs](Surge/Google/Docs.list) | `forms.gle` | [gemini.google.com](https://gemini.google.com) | Gemini 官网页面引用 Google 表单短链 |
| [Google/Docs](Surge/Google/Docs.list) | `forms.google.com` | [forms.google.com](https://forms.google.com) | forms.google.com → accounts.google.com |
| [Google/Docs](Surge/Google/Docs.list) | `sheets.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 资料或网页引用 sheets.googleapis.com |
| [Google/Docs](Surge/Google/Docs.list) | `slides.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 资料或网页引用 slides.googleapis.com |
| [Google/FCM](Surge/Google/FCM.list) | `fcmregistrations.googleapis.com` | [firebase.google.com](https://firebase.google.com/docs/cloud-messaging/js/client) | 资料或网页引用 fcmregistrations.googleapis.com |
| [Google/Fonts](Surge/Google/Fonts.list) | `fonts.google.com` | [fonts.google.com](https://fonts.google.com) | 官方入口 fonts.google.com |
| [Google/Fonts](Surge/Google/Fonts.list) | `fonts.googleapis.com` | [fonts.google.com](https://fonts.google.com) | 资料或网页引用 fonts.googleapis.com |
| [Google/Fonts](Surge/Google/Fonts.list) | `fonts.gstatic.com` | [fonts.google.com](https://fonts.google.com) | 资料或网页引用 fonts.gstatic.com |
| [Google/Gmail](Surge/Google/Gmail.list) | `*.gmail.com` | [gmail.com](https://gmail.com) | gmail.com → accounts.google.com |
| [Google/Gmail](Surge/Google/Gmail.list) | `gmail.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 资料或网页引用 gmail.googleapis.com |
| [Google/Gmail](Surge/Google/Gmail.list) | `mail.google.com` | [mail.google.com](https://mail.google.com) | mail.google.com → accounts.google.com |
| [Google/Maps](Surge/Google/Maps.list) | `maps.app.goo.gl` | [about.google](https://about.google/company-info/locations/) | 资料或网页引用 maps.app.goo.gl |
| [Google/Maps](Surge/Google/Maps.list) | `maps.google.com` | [support.google.com](https://support.google.com/maps/answer/144349?hl=en) | 资料或网页引用 maps.google.com |
| [Google/Maps](Surge/Google/Maps.list) | `maps.googleapis.com` | [developers.google.com](https://developers.google.com/maps/documentation/javascript/load-maps-js-api) | 资料或网页引用 maps.googleapis.com |
| [Google/Maps](Surge/Google/Maps.list) | `maps.gstatic.com` | [developers.google.com](https://developers.google.com/maps/domains) | 资料或网页引用 maps.gstatic.com |
| [Google/Photos](Surge/Google/Photos.list) | `photos.app.goo.gl` | [photos.google.com](https://photos.google.com) | 资料或网页引用 photos.app.goo.gl |
| [Google/Photos](Surge/Google/Photos.list) | `photos.google.com` | [photos.google.com](https://photos.google.com) | photos.google.com → www.google.com |
| [Google/Photos](Surge/Google/Photos.list) | `photoslibrary.googleapis.com` | [developers.google.com](https://developers.google.com/photos/library/reference/rest) | 资料或网页引用 photoslibrary.googleapis.com |
| [Google/Play](Surge/Google/Play.list) | `play-lh.googleusercontent.com` | [play.google.com](https://play.google.com) | 资料或网页引用 play-lh.googleusercontent.com |
| [Google/Play](Surge/Google/Play.list) | `play.google.com` | [play.google.com](https://play.google.com) | 官方入口 play.google.com |
| [Google/Play](Surge/Google/Play.list) | `play.googleapis.com` | [support.google.com](https://support.google.com/chrome/a/answer/6334001?hl=en) | Chrome 网络清单列出的连接检测端点，非 Play 独占 |
| [Google/Scholar](Surge/Google/Scholar.list) | `scholar.google.com` | [scholar.google.com](https://scholar.google.com) | 官方入口 scholar.google.com |
| [Google/Scholar](Surge/Google/Scholar.list) | `scholar.google.com.hk` | [scholar.google.com.hk](https://scholar.google.com.hk) | 官方入口 scholar.google.com.hk |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.jp` | [www.google.co.jp](https://www.google.co.jp) | www.google.co.jp → www.google.com |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.uk` | [www.google.co.uk](https://www.google.co.uk) | www.google.co.uk → www.google.com |
| [Google/Search](Surge/Google/Search.list) | `www.google.com` | [www.google.com](https://www.google.com) | 搜索入口，亦承载其他产品路径 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.hk` | [www.google.com.hk](https://www.google.com.hk) | 官方入口 www.google.com.hk |
| [Google/Translate](Surge/Google/Translate.list) | `translate.google.com` | [translate.google.com](https://translate.google.com) | 官方入口 translate.google.com |
| [Google/Translate](Surge/Google/Translate.list) | `translate.googleapis.com` | [docs.cloud.google.com](https://docs.cloud.google.com/translate/docs/reference/rest) | 资料或网页引用 translate.googleapis.com |

### Knowledge

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Knowledge/Arxiv](Surge/Knowledge/Arxiv.list) | `*.arxiv.org` | [arxiv.org](https://arxiv.org) | 官方入口 arxiv.org |
| [Knowledge/Coursera](Surge/Knowledge/Coursera.list) | `*.coursera.org` | [www.coursera.org](https://www.coursera.org) | 官方入口 www.coursera.org |
| [Knowledge/Duolingo](Surge/Knowledge/Duolingo.list) | `*.duolingo.com` | [www.duolingo.com](https://www.duolingo.com) | 官方入口 www.duolingo.com |
| [Knowledge/InternetArchive](Surge/Knowledge/InternetArchive.list) | `*.archive.org` | [archive.org](https://archive.org) | 官方入口 archive.org |
| [Knowledge/KhanAcademy](Surge/Knowledge/KhanAcademy.list) | `*.kastatic.org` | [support.khanacademy.org](https://support.khanacademy.org/hc/en-us) | 资料或网页引用 cdn.kastatic.org |
| [Knowledge/KhanAcademy](Surge/Knowledge/KhanAcademy.list) | `*.khanacademy.org` | [support.khanacademy.org](https://support.khanacademy.org/hc/en-us) | 官方入口 support.khanacademy.org |
| [Knowledge/Wikimedia](Surge/Knowledge/Wikimedia.list) | `*.mediawiki.org` | [www.mediawiki.org](https://www.mediawiki.org) | 官方入口 www.mediawiki.org |
| [Knowledge/Wikimedia](Surge/Knowledge/Wikimedia.list) | `*.wikidata.org` | [www.wikidata.org](https://www.wikidata.org) | 官方入口 www.wikidata.org |
| [Knowledge/Wikimedia](Surge/Knowledge/Wikimedia.list) | `*.wikimedia.org` | [www.wikimedia.org](https://www.wikimedia.org) | 官方入口 www.wikimedia.org |
| [Knowledge/Wikipedia](Surge/Knowledge/Wikipedia.list) | `*.wikipedia.org` | [www.wikipedia.org](https://www.wikipedia.org) | 官方入口 www.wikipedia.org |
| [Knowledge/Wikisource](Surge/Knowledge/Wikisource.list) | `*.wikisource.org` | [www.wikisource.org](https://www.wikisource.org) | www.wikisource.org → wikisource.org |

### Media

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Media/Abema](Surge/Media/Abema.list) | `*.abema.tv` | [abema.tv](https://abema.tv) | 官方入口 abema.tv |
| [Media/Abema](Surge/Media/Abema.list) | `api.p-c3-e.abema-tv.com` | [abema.tv](https://abema.tv) | 资料或网页引用 api.p-c3-e.abema-tv.com |
| [Media/Abema](Surge/Media/Abema.list) | `image.p-c2-x.abema-tv.com` | [abema.tv](https://abema.tv) | 资料或网页引用 image.p-c2-x.abema-tv.com |
| [Media/Abema](Surge/Media/Abema.list) | `upload.abema.io` | [abema.tv](https://abema.tv/assets/compat/de85a66f1d6676b3.6143.js) | 网页客户端引用上传主机 |
| [哔哩哔哩 · Bilibili](Surge/Media/Bilibili.list) | `*.bilibili.com` | [www.bilibili.com](https://www.bilibili.com/blackboard/aboutUs.html) | 官方入口 www.bilibili.com |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.bilibili.tv` | [www.bilibili.tv](https://www.bilibili.tv) | 官方入口 www.bilibili.tv |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.hdslb.com` | [www.bilibili.tv](https://www.bilibili.tv) | 资料或网页引用 s1.hdslb.com |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `p.bstarstatic.com` | [www.bilibili.tv](https://www.bilibili.tv) | 资料或网页引用 p.bstarstatic.com |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `pic.bstarstatic.com` | [www.bilibili.tv](https://www.bilibili.tv) | 资料或网页引用 pic.bstarstatic.com |
| [Media/Crunchyroll](Surge/Media/Crunchyroll.list) | `*.crunchyroll.com` | [www.crunchyroll.com](https://www.crunchyroll.com) | 官方入口 www.crunchyroll.com |
| [Media/Deezer](Surge/Media/Deezer.list) | `*.deezer.com` | [apps.apple.com](https://apps.apple.com/us/app/deezer-music-podcast-player/id292738169) | 应用商店内开发者提供的链接 |
| [Media/Deezer](Surge/Media/Deezer.list) | `*.dzcdn.net` | [en.deezercommunity.com](https://en.deezercommunity.com/) | 资料或网页引用 cdn-files.dzcdn.net |
| [迪士尼+ · DisneyPlus](Surge/Media/DisneyPlus.list) | `*.disneyplus.com` | [www.disneyplus.com](https://www.disneyplus.com) | 官方入口 www.disneyplus.com |
| [Media/DisneyShared](Surge/Media/DisneyShared.list) | `*.disney-plus.net` | [help.hulu.com](https://help.hulu.com/) | Hulu 引用 prod-static.disney-plus.net，跨服务共享 |
| [抖音 · Douyin](Surge/Media/Douyin.list) | `*.douyin.com` | [open.douyin.com](https://open.douyin.com/) | 官方入口 open.douyin.com |
| [Media/HBO](Surge/Media/HBO.list) | `*.hbomax.com` | [apps.apple.com](https://apps.apple.com/us/app/hbo-max-stream-tv-movies/id1666653815) | 应用商店内开发者提供的链接 |
| [Media/HBO](Surge/Media/HBO.list) | `*.max.com` | [play.google.com](https://play.google.com/store/apps/details?id=com.wbd.stream) | 应用商店内开发者提供的链接 |
| [Media/Hulu](Surge/Media/Hulu.list) | `*.hulu.com` | [help.hulu.com](https://help.hulu.com/) | 官方入口 help.hulu.com |
| [爱奇艺 · IQIYI](Surge/Media/IQIYI.list) | `*.iq.com` | [www.iq.com](https://www.iq.com) | 官方入口 www.iq.com |
| [Media/IQIYI](Surge/Media/IQIYI.list) | `*.iqiyi.com` | [www.iqiyi.com](https://www.iqiyi.com) | 官方入口 www.iqiyi.com |
| [Media/IQIYI](Surge/Media/IQIYI.list) | `*.iqiyipic.com` | [www.iq.com](https://www.iq.com) | 资料或网页引用 u0.iqiyipic.com |
| [Media/IQIYI](Surge/Media/IQIYI.list) | `*.qiyi.com` | [www.qiyi.com](https://www.qiyi.com/) | 仅确认跳转目标 www.iqiyi.com |
| [芒果 TV · MangoTV](Surge/Media/MangoTV.list) | `*.hitv.com` | [www.mgtv.com](https://www.mgtv.com) | 资料或网页引用 s1.hitv.com |
| [Media/MangoTV](Surge/Media/MangoTV.list) | `*.mgtv.com` | [www.mgtv.com](https://www.mgtv.com) | 官方入口 www.mgtv.com |
| [网易云音乐 · NetEaseMusic](Surge/Media/NetEaseMusic.list) | `*.music.126.net` | [music.163.com](https://music.163.com) | 资料或网页引用 p1.music.126.net |
| [Media/NetEaseMusic](Surge/Media/NetEaseMusic.list) | `*.music.163.com` | [music.163.com](https://music.163.com) | 官方入口 music.163.com |
| [网飞 · Netflix](Surge/Media/Netflix.list) | `*.netflix.com` | [www.netflix.com](https://www.netflix.com) | 官方入口 www.netflix.com |
| [Media/Netflix](Surge/Media/Netflix.list) | `*.netflix.net` | [partnerhelp.netflixstudios.com](https://partnerhelp.netflixstudios.com/hc/en-us) | 资料或网页引用 knowledge.netflix.net |
| [Media/Netflix](Surge/Media/Netflix.list) | `*.nflxext.com` | [www.netflix.com](https://www.netflix.com) | 资料或网页引用 help.nflxext.com |
| [Media/Netflix](Surge/Media/Netflix.list) | `*.nflximg.net` | [www.netflix.com](https://www.netflix.com) | 页面引用 ae.nflximg.net，未验证全部子域用途 |
| [Media/Netflix](Surge/Media/Netflix.list) | `*.nflxso.net` | [www.netflix.com](https://www.netflix.com) | 资料或网页引用 occ.a.nflxso.net |
| [Media/Niconico](Surge/Media/Niconico.list) | `*.nicovideo.jp` | [www.nicovideo.jp](https://www.nicovideo.jp) | 官方入口 www.nicovideo.jp |
| [Media/Niconico](Surge/Media/Niconico.list) | `*.nimg.jp` | [www.nicovideo.jp](https://www.nicovideo.jp) | 资料或网页引用 wktk.nimg.jp |
| [Media/PrimeVideo](Surge/Media/PrimeVideo.list) | `*.primevideo.com` | [www.primevideo.com](https://www.primevideo.com) | 官方入口 www.primevideo.com |
| [QQ 音乐 · QQMusic](Surge/Media/QQMusic.list) | `*.music.qq.com` | [music.qq.com](https://music.qq.com) | 页面跳转至 y.qq.com |
| [Media/QQMusic](Surge/Media/QQMusic.list) | `*.y.qq.com` | [y.qq.com](https://y.qq.com/portal/player.html) | 官方入口 y.qq.com |
| [Media/SoundCloud](Surge/Media/SoundCloud.list) | `*.sndcdn.com` | [soundcloud.com](https://soundcloud.com) | 资料或网页引用 i1.sndcdn.com |
| [Media/SoundCloud](Surge/Media/SoundCloud.list) | `*.soundcloud.com` | [soundcloud.com](https://soundcloud.com) | 官方入口 soundcloud.com |
| [Media/Spotify](Surge/Media/Spotify.list) | `*.scdn.co` | [open.spotify.com](https://open.spotify.com) | 资料或网页引用 i.scdn.co |
| [Media/Spotify](Surge/Media/Spotify.list) | `*.spotify.com` | [www.spotify.com](https://www.spotify.com) | www.spotify.com → open.spotify.com |
| [Media/Spotify](Surge/Media/Spotify.list) | `*.spotify.link` | [spotify.link](https://spotify.link/) | 应用链接指向 com.spotify.music |
| [Media/Spotify](Surge/Media/Spotify.list) | `*.spotifycdn.com` | [open.spotify.com](https://open.spotify.com) | 资料或网页引用 open.spotifycdn.com |
| [腾讯视频 · TencentVideo](Surge/Media/TencentVideo.list) | `*.v.qq.com` | [v.qq.com](https://v.qq.com) | 官方入口 v.qq.com |
| [Media/TencentVideo](Surge/Media/TencentVideo.list) | `*.video.qq.com` | [video.qq.com](https://video.qq.com) | video.qq.com → v.qq.com |
| [Media/Tidal](Surge/Media/Tidal.list) | `*.tidal.com` | [tidal.com](https://tidal.com) | 官方入口 tidal.com |
| [Media/TikTok](Surge/Media/TikTok.list) | `*.tiktok.com` | [www.tiktok.com](https://www.tiktok.com) | 官方入口 www.tiktok.com |
| [Media/TikTok](Surge/Media/TikTok.list) | `*.tiktokcdn-us.com` | [www.tiktok.com](https://www.tiktok.com) | 资料或网页引用 lf16-config.tiktokcdn-us.com |
| [Media/TikTok](Surge/Media/TikTok.list) | `*.tiktokcdn.com` | [www.tiktok.com](https://www.tiktok.com) | 资料或网页引用 sf16-sg.tiktokcdn.com |
| [Media/TikTok](Surge/Media/TikTok.list) | `*.tiktokv.com` | [developers.tiktok.com](https://developers.tiktok.com/doc/display-api-overview/) | 开发者页面引用 mon-sg.tiktokv.com，未验证视频播放 |
| [Media/Twitch](Surge/Media/Twitch.list) | `*.jtvnw.net` | [www.twitch.tv](https://www.twitch.tv) | 资料或网页引用 static-cdn.jtvnw.net |
| [Media/Twitch](Surge/Media/Twitch.list) | `*.ttvnw.net` | [www.twitch.tv](https://www.twitch.tv) | 资料或网页引用 usher.ttvnw.net |
| [Media/Twitch](Surge/Media/Twitch.list) | `*.twitch.tv` | [www.twitch.tv](https://www.twitch.tv) | 官方入口 www.twitch.tv |
| [Media/YouTube](Surge/Media/YouTube.list) | `*.youtu.be` | [support.google.com](https://support.google.com/a/answer/6214622?hl=en) | 资料或网页引用 youtu.be |
| [Media/YouTube](Surge/Media/YouTube.list) | `*.youtube-nocookie.com` | [support.google.com](https://support.google.com/youtube/answer/171780?hl=en) | 资料或网页引用 youtube-nocookie.com |
| [Media/YouTube](Surge/Media/YouTube.list) | `*.youtube.com` | [support.google.com](https://support.google.com/a/answer/6214622?hl=en) | 资料或网页引用 youtube.com |
| [Media/YouTube](Surge/Media/YouTube.list) | `youtube.googleapis.com` | [developers.google.com](https://developers.google.com/youtube/v3/docs/videos/list) | 资料或网页引用 youtube.googleapis.com |
| [Media/YouTube](Surge/Media/YouTube.list) | `youtubei.googleapis.com` | [support.google.com](https://support.google.com/a/answer/6214622?hl=en) | 资料或网页引用 youtubei.googleapis.com |
| [Media/YouTube](Surge/Media/YouTube.list) | `*.ytimg.com` | [support.google.com](https://support.google.com/youtube/answer/171780?hl=en) | 资料或网页引用 i.ytimg.com |
| [Media/YouTube](Surge/Media/YouTube.list) | `yt3.googleusercontent.com` | [youtube.com/@Google](https://www.youtube.com/@Google) | YouTube 官方频道页加载的频道头像与横幅资源域（DoH 已核验） |
| [优酷 · Youku](Surge/Media/Youku.list) | `*.ykimg.com` | [www.youku.com](https://www.youku.com) | 资料或网页引用 m.ykimg.com |
| [Media/Youku](Surge/Media/Youku.list) | `*.youku.com` | [www.youku.com](https://www.youku.com) | 官方入口 www.youku.com |

### Microsoft

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `account.microsoft.com` | [account.microsoft.com](https://account.microsoft.com) | 官方入口 account.microsoft.com |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `azure.microsoft.com` | [azure.microsoft.com](https://azure.microsoft.com) | 官方入口 azure.microsoft.com |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `management.azure.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/rest/api/resources/subscriptions/list) | 资料或网页引用 management.azure.com |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `portal.azure.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/azure-portal/azure-portal-overview) | 资料或网页引用 portal.azure.com |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `bing.com` | [bing.com](https://bing.com) | bing.com → www.bing.com |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `cn.bing.com` | [cn.bing.com](https://cn.bing.com) | cn.bing.com → www.bing.com |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `images.bing.com` | [images.bing.com](https://images.bing.com) | images.bing.com → www.bing.com |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `www.bing.com` | [www.bing.com](https://www.bing.com) | 官方入口 www.bing.com |
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `copilot.cloud.microsoft` | [copilot.cloud.microsoft](https://copilot.cloud.microsoft) | 官方入口 copilot.cloud.microsoft |
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `copilot.com` | [copilot.microsoft.com](https://copilot.microsoft.com) | 微软 Copilot 入口跳转目标 |
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `copilot.microsoft.com` | [copilot.microsoft.com](https://copilot.microsoft.com) | copilot.microsoft.com → copilot.com |
| [Microsoft/Edge](Surge/Microsoft/Edge.list) | `edge.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) | 资料或网页引用 edge.microsoft.com |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `config.office.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/overview) | 资料或网页引用 config.office.com |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `office.com` | [office.com](https://office.com) | office.com → m365.cloud.microsoft |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `www.office.com` | [www.office.com](https://www.office.com) | www.office.com → m365.cloud.microsoft |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `*.1drv.ms` | [support.microsoft.com](https://support.microsoft.com/en-us/office/share-onedrive-files-and-folders-9fcc2f7d-de0c-4cec-93b0-a82024800c07) | 微软支持文档明确列为 OneDrive 短链 |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `*.files.1drv.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) | 微软文档列出 *.files.1drv.com |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `*.onedrive.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) | 资料或网页引用 onedrive.com |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `onedrive.live.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) | 资料或网页引用 onedrive.live.com |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `outlook.com` | [outlook.com](https://outlook.com) | outlook.com → outlook.live.com |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `outlook.live.com` | [outlook.live.com](https://outlook.live.com) | 官方入口 outlook.live.com |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `smtp-mail.outlook.com` | [support.microsoft.com](https://support.microsoft.com/en-us/office/pop-imap-and-smtp-settings-for-outlook-com-d088b986-291d-42b8-9564-9c414e2aa040) | 资料或网页引用 smtp-mail.outlook.com |
| [Microsoft/Teams](Surge/Microsoft/Teams.list) | `*.teams.live.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 资料或网页引用 teams.live.com |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `*.delivery.mp.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/deployment/update/windows-update-troubleshooting) | 更新分发域，Edge 等软件也可能使用 |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `*.update.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 资料或网页引用 update.microsoft.com |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `*.windowsupdate.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 资料或网页引用 ctldl.windowsupdate.com |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `*.windowsupdate.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus) | 资料或网页引用 windowsupdate.microsoft.com |

### Productivity

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [阿里云盘 · AliyunDrive](Surge/Productivity/AliyunDrive.list) | `*.alipan.com` | [www.alipan.com](https://www.alipan.com) | 官方入口 www.alipan.com |
| [Productivity/AliyunDrive](Surge/Productivity/AliyunDrive.list) | `*.aliyundrive.com` | [www.aliyundrive.com](https://www.aliyundrive.com) | 官方入口 www.aliyundrive.com |
| [Productivity/Canva](Surge/Productivity/Canva.list) | `*.canva.com` | [www.canva.com](https://www.canva.com) | 官方入口 www.canva.com |
| [Productivity/Canva](Surge/Productivity/Canva.list) | `*.canva.site` | [www.canva.com](https://www.canva.com/newsroom/news/canva-websites/) | 资料或网页引用 public.canva.site |
| [钉钉 · DingTalk](Surge/Productivity/DingTalk.list) | `*.dingtalk.com` | [www.dingtalk.com](https://www.dingtalk.com) | 官方入口 www.dingtalk.com |
| [Productivity/Dropbox](Surge/Productivity/Dropbox.list) | `*.dropbox.com` | [www.dropbox.com](https://www.dropbox.com) | 官方入口 www.dropbox.com |
| [Productivity/Dropbox](Surge/Productivity/Dropbox.list) | `*.dropboxapi.com` | [help.dropbox.com](https://help.dropbox.com/security/official-domains) | 资料或网页引用 dropboxapi.com |
| [Productivity/Dropbox](Surge/Productivity/Dropbox.list) | `*.dropboxstatic.com` | [help.dropbox.com](https://help.dropbox.com/security/official-domains) | 资料或网页引用 dropboxstatic.com |
| [Productivity/Dropbox](Surge/Productivity/Dropbox.list) | `*.dropboxusercontent.com` | [help.dropbox.com](https://help.dropbox.com/security/official-domains) | 资料或网页引用 dl.dropboxusercontent.com |
| [飞书 · Feishu](Surge/Productivity/Feishu.list) | `*.feishu.cn` | [www.feishu.cn](https://www.feishu.cn/hc/zh-CN/) | 官方入口 www.feishu.cn |
| [Productivity/Feishu](Surge/Productivity/Feishu.list) | `*.feishucdn.com` | [www.feishu.cn](https://www.feishu.cn/hc/zh-CN/) | 资料或网页引用 sf3-cn.feishucdn.com |
| [Productivity/Figma](Surge/Productivity/Figma.list) | `*.figma.com` | [apps.apple.com](https://apps.apple.com/us/app/figma/id1152747299) | 应用商店内开发者提供的链接 |
| [Productivity/Notion](Surge/Productivity/Notion.list) | `*.notion-static.com` | [www.notion.com](https://www.notion.com/help/allowlist-ip) | 资料或网页引用 secure.notion-static.com |
| [Productivity/Notion](Surge/Productivity/Notion.list) | `*.notion.com` | [www.notion.com](https://www.notion.com) | 官方入口 www.notion.com |
| [Productivity/Notion](Surge/Productivity/Notion.list) | `*.notion.site` | [www.notion.com](https://www.notion.com/help/allowlist-ip) | 资料或网页引用 notion.site |
| [Productivity/Notion](Surge/Productivity/Notion.list) | `*.notion.so` | [www.notion.so](https://www.notion.so) | www.notion.so → www.notion.com |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `mail.proton.me` | [mail.proton.me](https://mail.proton.me) | 官方入口 mail.proton.me |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `mail.protonmail.com` | [mail.protonmail.com](https://mail.protonmail.com) | mail.protonmail.com → mail.proton.me |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `*.protonmail.ch` | [proton.me](https://proton.me/support/what-is-difference-between-proton-domains) | 资料或网页引用 protonmail.ch |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `*.slack-edge.com` | [slack.com](https://slack.com) | 资料或网页引用 a.slack-edge.com |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `*.slack-files.com` | [docs.slack.dev](https://docs.slack.dev/reference/methods/files.sharedPublicURL/) | 资料或网页引用 slack-files.com |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `*.slack.com` | [slack.com](https://slack.com) | 官方入口 slack.com |
| [Productivity/Zoom](Surge/Productivity/Zoom.list) | `*.zoom.com` | [www.zoom.com](https://www.zoom.com) | 官方入口 www.zoom.com |
| [Productivity/Zoom](Surge/Productivity/Zoom.list) | `*.zoom.us` | [zoom.us](https://zoom.us) | zoom.us → www.zoom.com |

### Social

| 规则文件 | 匹配范围 | 出处 | 观察结果 |
| --- | --- | --- | --- |
| [Social/Bluesky](Surge/Social/Bluesky.list) | `*.bsky.app` | [bsky.app](https://bsky.app) | 官方入口 bsky.app |
| [Social/Bluesky](Surge/Social/Bluesky.list) | `*.bsky.network` | [bsky.network](https://bsky.network/docs/api-directory) | 官方入口 bsky.network |
| [Social/Bluesky](Surge/Social/Bluesky.list) | `*.bsky.social` | [bsky.social](https://bsky.social) | 官方入口 bsky.social |
| [Social/Discord](Surge/Social/Discord.list) | `*.discord.com` | [discord.com](https://discord.com) | 官方入口 discord.com |
| [Social/Discord](Surge/Social/Discord.list) | `*.discord.gg` | [discord.gg](https://discord.gg) | discord.gg → discord.com |
| [Social/Discord](Surge/Social/Discord.list) | `*.discord.media` | [docs.discord.com](https://docs.discord.com/developers/topics/voice-connections) | 资料或网页引用 sweetwater-12345.discord.media |
| [Social/Discord](Surge/Social/Discord.list) | `*.discordapp.com` | [discordapp.com](https://discordapp.com) | discordapp.com → discord.com |
| [Social/Discord](Surge/Social/Discord.list) | `*.discordapp.net` | [docs.discord.com](https://docs.discord.com/developers/reference) | 资料或网页引用 media.discordapp.net |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.facebook.com` | [www.facebook.com](https://www.facebook.com) | 官方入口 www.facebook.com |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.facebook.net` | [connect.facebook.net](https://connect.facebook.net/en_US/sdk.js) | 官方 SDK 主机 connect.facebook.net |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.fb.com` | [fb.com](https://fb.com) | fb.com → www.facebook.com |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.fb.me` | [fb.me](https://fb.me) | fb.me → www.facebook.com |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.fbcdn.net` | [www.facebook.com](https://www.facebook.com) | 资料或网页引用 static.xx.fbcdn.net |
| [Social/Instagram](Surge/Social/Instagram.list) | `*.cdninstagram.com` | [www.instagram.com](https://www.instagram.com) | 资料或网页引用 static.cdninstagram.com |
| [Social/Instagram](Surge/Social/Instagram.list) | `*.instagr.am` | [instagr.am](https://instagr.am) | instagr.am → www.instagram.com |
| [Social/Instagram](Surge/Social/Instagram.list) | `*.instagram.com` | [www.instagram.com](https://www.instagram.com) | 官方入口 www.instagram.com |
| [Social/LinkedIn](Surge/Social/LinkedIn.list) | `*.licdn.com` | [www.linkedin.com](https://www.linkedin.com) | 资料或网页引用 static.licdn.com |
| [Social/LinkedIn](Surge/Social/LinkedIn.list) | `*.linkedin.com` | [www.linkedin.com](https://www.linkedin.com) | 官方入口 www.linkedin.com |
| [Social/LinkedIn](Surge/Social/LinkedIn.list) | `*.lnkd.in` | [lnkd.in](https://lnkd.in/) | lnkd.in → www.linkedin.com |
| [Social/Messenger](Surge/Social/Messenger.list) | `*.m.me` | [m.me](https://m.me) | m.me → www.messenger.com |
| [Social/Messenger](Surge/Social/Messenger.list) | `*.messenger.com` | [www.messenger.com](https://www.messenger.com) | 官方入口 www.messenger.com |
| [Social/Pinterest](Surge/Social/Pinterest.list) | `*.pin.it` | [pin.it](https://pin.it/) | pin.it → www.pinterest.com |
| [Social/Pinterest](Surge/Social/Pinterest.list) | `*.pinimg.com` | [www.pinterest.com](https://www.pinterest.com) | 资料或网页引用 i.pinimg.com |
| [Social/Pinterest](Surge/Social/Pinterest.list) | `*.pinterest.com` | [www.pinterest.com](https://www.pinterest.com) | 官方入口 www.pinterest.com |
| [Social/Reddit](Surge/Social/Reddit.list) | `*.redd.it` | [redd.it](https://redd.it) | redd.it → www.reddit.com |
| [Social/Reddit](Surge/Social/Reddit.list) | `*.reddit.com` | [www.reddit.com](https://www.reddit.com) | 官方入口 www.reddit.com |
| [Social/Reddit](Surge/Social/Reddit.list) | `*.redditmedia.com` | [www.reddit.com](https://www.reddit.com/dev/api/) | 资料或网页引用 www.redditmedia.com |
| [Social/Reddit](Surge/Social/Reddit.list) | `*.redditstatic.com` | [www.reddit.com](https://www.reddit.com) | 资料或网页引用 www.redditstatic.com |
| [Social/Signal](Surge/Social/Signal.list) | `*.signal.art` | [support.signal.org](https://support.signal.org/hc/en-us/articles/360007320291-Firewall-and-Internet-settings) | 资料或网页引用 signal.art |
| [Social/Signal](Surge/Social/Signal.list) | `*.signal.group` | [support.signal.org](https://support.signal.org/hc/en-us/articles/360007320291-Firewall-and-Internet-settings) | 资料或网页引用 signal.group |
| [Social/Signal](Surge/Social/Signal.list) | `*.signal.me` | [support.signal.org](https://support.signal.org/hc/en-us/articles/360007320291-Firewall-and-Internet-settings) | 资料或网页引用 signal.me |
| [Social/Signal](Surge/Social/Signal.list) | `*.signal.org` | [signal.org](https://signal.org) | 官方入口 signal.org |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.t.me` | [t.me](https://t.me) | t.me → telegram.org |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.telegra.ph` | [telegra.ph](https://telegra.ph) | 官方入口 telegra.ph |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.telegram.me` | [telegram.me](https://telegram.me) | telegram.me → telegram.org |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.telegram.org` | [telegram.org](https://telegram.org) | 官方入口 telegram.org |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.cdn-telegram.org`、`*.telesco.pe` | [telesco.pe](https://telesco.pe/) | Telegram 官方媒体与 Telescope 节点（cdn1.cdn-telegram.org CNAME 至 cdn1.telesco.pe，解析至官方 DC 网段 149.154.160.0/20） |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.tx.me` | [tx.me](https://tx.me/) | Telegram Messenger 官方备用短链入口 |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.tg.dev` | [tg.dev](https://tg.dev/) | HTTPS 302 跳转至 core.telegram.org（解析至官方 DC 网段） |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.tdesktop.com` | [tdesktop.com](https://tdesktop.com/) | Telegram Desktop 官方域（HTTPS 302 跳转至 desktop.telegram.org，updates.tdesktop.com 解析至官方 DC 网段） |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.comments.app` | [comments.app](https://comments.app/) | Telegram 官方 DiscussBot 评论平台（解析至官方 DC 网段） |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.fragment.com` | [fragment.com](https://fragment.com/) | Telegram 官方 Fragment 用户名与匿名号平台 |
| [Social/Threads](Surge/Social/Threads.list) | `*.threads.com` | [www.threads.com](https://www.threads.com) | 官方入口 www.threads.com |
| [Social/Threads](Surge/Social/Threads.list) | `*.threads.net` | [www.threads.net](https://www.threads.net) | www.threads.net → www.threads.com |
| [微信 · WeChat](Surge/Social/WeChat.list) | `*.wechat.com` | [apps.apple.com](https://apps.apple.com/us/app/wechat/id414478124) | 应用商店内开发者提供的链接 |
| [Social/WeChat](Surge/Social/WeChat.list) | `*.weixin.com` | [weixin.com](https://weixin.com) | 仅确认跳转目标 weixin.qq.com |
| [Social/WeChat](Surge/Social/WeChat.list) | `*.weixin.qq.com` | [meeting.tencent.com](https://meeting.tencent.com) | 资料或网页引用 doc.weixin.qq.com |
| [Social/WeChat](Surge/Social/WeChat.list) | `*.wx.qq.com` | [www.feishu.cn](https://www.feishu.cn/hc/zh-CN/) | 飞书帮助页使用微信 JS SDK，引用 res.wx.qq.com |
| [微博 · Weibo](Surge/Social/Weibo.list) | `*.weibo.cn` | [weibo.cn](https://weibo.cn) | 官方入口 weibo.cn |
| [Social/Weibo](Surge/Social/Weibo.list) | `*.weibo.com` | [weibo.cn](https://weibo.cn) | 资料或网页引用 kf.weibo.com |
| [Social/WhatsApp](Surge/Social/WhatsApp.list) | `*.wa.me` | [wa.me](https://wa.me) | wa.me → api.whatsapp.com |
| [Social/WhatsApp](Surge/Social/WhatsApp.list) | `*.whatsapp.com` | [www.whatsapp.com](https://www.whatsapp.com) | 官方入口 www.whatsapp.com |
| [Social/WhatsApp](Surge/Social/WhatsApp.list) | `*.whatsapp.net` | [www.whatsapp.com](https://www.whatsapp.com) | 资料或网页引用 static.whatsapp.net |
| [Social/X](Surge/Social/X.list) | `*.t.co` | [t.co](https://t.co) | 官方入口 t.co |
| [Social/X](Surge/Social/X.list) | `*.twimg.com` | [help.x.com](https://help.x.com/en/using-x/url-shortener) | 资料或网页引用 ton.twimg.com |
| [Social/X](Surge/Social/X.list) | `*.twitter.com` | [about.x.com](https://about.x.com/en) | X 官网引用 careers.twitter.com，旧入口也指向 x.com |
| [Social/X](Surge/Social/X.list) | `*.x.com` | [about.x.com](https://about.x.com/en) | 官方入口 about.x.com |
| [小红书 · Xiaohongshu](Surge/Social/Xiaohongshu.list) | `*.xhscdn.com` | [creator.xiaohongshu.com](https://creator.xiaohongshu.com/) | 资料或网页引用 fe-static.xhscdn.com |
| [Social/Xiaohongshu](Surge/Social/Xiaohongshu.list) | `*.xhslink.com` | [xhslink.com](https://xhslink.com/) | 仅确认跳转目标 www.xiaohongshu.com |
| [Social/Xiaohongshu](Surge/Social/Xiaohongshu.list) | `*.xiaohongshu.com` | [open.xiaohongshu.com](https://open.xiaohongshu.com/) | 官方入口 open.xiaohongshu.com |
| [知乎 · Zhihu](Surge/Social/Zhihu.list) | `*.zhihu.com` | [www.zhihu.com](https://www.zhihu.com) | 官方入口 www.zhihu.com |
| [Social/Zhihu](Surge/Social/Zhihu.list) | `*.zhimg.com` | [www.zhihu.com](https://www.zhihu.com) | 资料或网页引用 pic1.zhimg.com |

## 第三阶段复核

| 规则文件 | 精确主机 | 依据 | 处理说明 |
| --- | --- | --- | --- |
| [Developer/JetBrains](Surge/Developer/JetBrains.list) | `www.jetbrains.net` | [www.jetbrains.net](https://www.jetbrains.net/) | www.jetbrains.net 跳转到 www.jetbrains.com。只匹配已观察到的入口。 |
| [Media/Tidal](Surge/Media/Tidal.list) | `tidalhifi.com` | [tidalhifi.com](https://tidalhifi.com/) | 旧站跳转至 tidal.com。未确认所有子域的用途。 |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `b23.tv` | [b23.tv](https://b23.tv/.well-known/assetlinks.json) | Android 应用关联文件声明 tv.danmaku.bili。另见 [Apple 应用关联](https://b23.tv/.well-known/apple-app-site-association)。 |

## 第三阶段扩充

以下主机均使用精确匹配。引用来源可为官网入口、厂商文档、应用商店开发者链接或官网引用的资源。部分链接会随地区或客户端版本跳转。

### 国内服务

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [百度 · Baidu](Surge/China/Baidu.list) | `baike.baidu.com` | [baike.baidu.com](https://baike.baidu.com) | 官网入口 |
| [China/Baidu](Surge/China/Baidu.list) | `fanyi.baidu.com` | [fanyi.baidu.com](https://fanyi.baidu.com) | 官网入口 |
| [China/Baidu](Surge/China/Baidu.list) | `image.baidu.com` | [image.baidu.com](https://image.baidu.com) | 官网入口 |
| [China/Baidu](Surge/China/Baidu.list) | `m.baidu.com` | [m.baidu.com](https://m.baidu.com) | 官网入口 |
| [China/Baidu](Surge/China/Baidu.list) | `news.baidu.com` | [news.baidu.com](https://news.baidu.com) | 官网入口 |
| [China/Baidu](Surge/China/Baidu.list) | `api.fanyi.baidu.com` | [developer.baidu.com](https://developer.baidu.com/) | 官网或文档列出的主机 |
| [China/Baidu](Surge/China/Baidu.list) | `wenku.baidu.com` | [wenku.baidu.com](https://wenku.baidu.com) | 官网入口 |
| [China/Baidu](Surge/China/Baidu.list) | `www.baidu.com`、`tieba.baidu.com` | [www.baidu.com](https://www.baidu.com) | 官网或文档列出的主机 |
| [China/Baidu](Surge/China/Baidu.list) | `zhidao.baidu.com` | [zhidao.baidu.com](https://zhidao.baidu.com) | 官网入口 |
| [百度地图 · BaiduMaps](Surge/China/BaiduMaps.list) | `lbsyun.baidu.com` | [lbsyun.baidu.com](https://lbsyun.baidu.com) | 官网入口 |
| [China/BaiduMaps](Surge/China/BaiduMaps.list) | `map.baidu.com` | [map.baidu.com](https://map.baidu.com) | 官网入口 |
| [中国移动 · ChinaMobile](Surge/China/ChinaMobile.list) | `www.10086.cn`、`shop.10086.cn` | [www.10086.cn](https://www.10086.cn) | 官网或文档列出的主机 |
| [中国联通 · ChinaUnicom](Surge/China/ChinaUnicom.list) | `m.10010.com` | [m.10010.com](https://m.10010.com/) | 官网入口 |
| [China/ChinaUnicom](Surge/China/ChinaUnicom.list) | `www.10010.com`、`m.client.10010.com` | [apps.apple.com](https://apps.apple.com/cn/app/id416457422) | 开发者提供的链接 |
| [豆瓣 · Douban](Surge/China/Douban.list) | `book.douban.com` | [book.douban.com](https://book.douban.com) | 官网入口 |
| [China/Douban](Surge/China/Douban.list) | `movie.douban.com` | [movie.douban.com](https://movie.douban.com) | 官网入口 |
| [China/Douban](Surge/China/Douban.list) | `music.douban.com` | [music.douban.com](https://music.douban.com) | 官网入口 |
| [China/Douban](Surge/China/Douban.list) | `www.douban.com`、`asset.doubanio.com`、`img2.doubanio.com`、`img3.doubanio.com`、`img9.doubanio.com` | [www.douban.com](https://www.douban.com) | 官网或文档列出的主机 |
| [华为云空间 · HuaweiCloudDrive](Surge/China/HuaweiCloudDrive.list) | `cloud.huawei.com` | [cloud.huawei.com](https://cloud.huawei.com) | 官网入口 |
| [快手 · Kuaishou](Surge/China/Kuaishou.list) | `live.kuaishou.com` | [live.kuaishou.com](https://live.kuaishou.com) | 官网入口 |
| [China/Kuaishou](Surge/China/Kuaishou.list) | `www.kuaishou.com` | [www.kuaishou.com](https://www.kuaishou.com) | 官网入口 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `email.163.com` | [email.163.com](https://email.163.com) | 官网入口 |
| [China/NetEaseMail](Surge/China/NetEaseMail.list) | `mail.126.com` | [mail.126.com](https://mail.126.com) | 官网入口 |
| [China/NetEaseMail](Surge/China/NetEaseMail.list) | `mail.163.com` | [mail.163.com](https://mail.163.com) | 官网入口 |
| [China/NetEaseMail](Surge/China/NetEaseMail.list) | `mail.yeah.net` | [mail.yeah.net](https://mail.yeah.net) | 官网入口 |
| [网易新闻 · NetEaseNews](Surge/China/NetEaseNews.list) | `m.163.com`、`3g.163.com`、`channel.m.163.com` | [m.163.com](https://m.163.com/) | 官网或文档列出的主机 |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `im.qq.com` | [im.qq.com](https://im.qq.com/index) | 官网入口 |
| [China/QQ](Surge/China/QQ.list) | `qzone.qq.com` | [qzone.qq.com](https://qzone.qq.com) | 官网入口 |
| [QQ 邮箱 · QQMail](Surge/China/QQMail.list) | `exmail.qq.com` | [exmail.qq.com](https://exmail.qq.com) | 官网入口 |
| [China/QQMail](Surge/China/QQMail.list) | `mail.qq.com` | [mail.qq.com](https://mail.qq.com) | 官网入口 |
| [顺丰速运 · SFExpress](Surge/China/SFExpress.list) | `www.sf-express.com` | [www.sf-express.com](https://www.sf-express.com/chn/sc) | 官网入口 |
| [新浪新闻 · SinaNews](Surge/China/SinaNews.list) | `finance.sina.com.cn` | [finance.sina.com.cn](https://finance.sina.com.cn) | 官网入口 |
| [China/SinaNews](Surge/China/SinaNews.list) | `news.sina.com.cn` | [news.sina.com.cn](https://news.sina.com.cn) | 官网入口 |
| [China/SinaNews](Surge/China/SinaNews.list) | `sports.sina.com.cn` | [sports.sina.com.cn](https://sports.sina.com.cn) | 官网入口 |
| [腾讯文档 · TencentDocs](Surge/China/TencentDocs.list) | `docs.qq.com` | [docs.qq.com](https://docs.qq.com/) | 官网入口 |
| [腾讯地图 · TencentMaps](Surge/China/TencentMaps.list) | `lbs.qq.com` | [lbs.qq.com](https://lbs.qq.com) | 官网入口 |
| [China/TencentMaps](Surge/China/TencentMaps.list) | `map.qq.com`、`apis.map.qq.com` | [map.qq.com](https://map.qq.com) | 官网或文档列出的主机 |
| [China/TencentMaps](Surge/China/TencentMaps.list) | `mapapi.qq.com` | [lbs.qq.com](https://lbs.qq.com/webApi/javascriptGL/glGuide/glBasic) | 官网或文档列出的主机 |
| [腾讯新闻 · TencentNews](Surge/China/TencentNews.list) | `news.qq.com` | [apps.apple.com](https://apps.apple.com/cn/app/id399363156) | 开发者提供的链接 |
| [小米云服务 · XiaomiCloud](Surge/China/XiaomiCloud.list) | `i.mi.com` | [i.mi.com](https://i.mi.com) | 官网入口 |
| [迅雷 · Xunlei](Surge/China/Xunlei.list) | `www.xunlei.com` | [www.xunlei.com](https://www.xunlei.com/) | 官网入口 |

### 金融与支付

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [中国农业银行 · ABC](Surge/Finance/ABC.list) | `www.abchina.com`、`app.abchina.com`、`ebank.abchina.com.cn` | [www.abchina.com](https://www.abchina.com/cn/) | 官网或文档列出的主机 |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `ca-live.adyen.com`、`ca-test.adyen.com` | [docs.adyen.com](https://docs.adyen.com/development-resources/live-endpoints/) | 官网或文档列出的主机 |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `docs.adyen.com` | [docs.adyen.com](https://docs.adyen.com) | 官网入口 |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `www.adyen.com` | [www.adyen.com](https://www.adyen.com) | 官网入口 |
| [Finance/Airwallex](Surge/Finance/Airwallex.list) | `www.airwallex.com`、`help.airwallex.com`、`status.airwallex.com` | [www.airwallex.com](https://www.airwallex.com) | 官网或文档列出的主机 |
| [支付宝香港 · AlipayHK](Surge/Finance/AlipayHK.list) | `www.alipayhk.com`、`docs.alipay.hk`、`render.alipay.hk` | [www.alipayhk.com](https://www.alipayhk.com) | 官网或文档列出的主机 |
| [Finance/AlipayPlus](Surge/Finance/AlipayPlus.list) | `www.alipayplus.com` | [www.alipayplus.com](https://www.alipayplus.com/) | 官网入口 |
| [Finance/Amex](Surge/Finance/Amex.list) | `www.americanexpress.com` | [www.americanexpress.com](https://www.americanexpress.com) | 官网入口 |
| [中国银行 · BankOfChina](Surge/Finance/BankOfChina.list) | `www.bankofchina.com` | [www.bankofchina.com](https://www.bankofchina.com) | 官网入口 |
| [Finance/BankOfChina](Surge/Finance/BankOfChina.list) | `www.boc.cn`、`95566.boc.cn` | [www.boc.cn](https://www.boc.cn) | 官网或文档列出的主机 |
| [交通银行 · BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `www.bankcomm.com`、`m.bankcomm.com`、`ebank.bankcomm.cn`、`pbank.bankcomm.cn`、`pbank.95559.com.cn`、`ebank.95559.com.cn` | [www.bankcomm.com](https://www.bankcomm.com/BankCommSite/default.shtml) | 官网或文档列出的主机 |
| [中国建设银行 · CCB](Surge/Finance/CCB.list) | `www.ccb.com`、`ebank.ccb.com`、`ibsbjstar.ccb.com.cn`、`ebanking1.ccb.com.cn` | [www.ccb.com](https://www.ccb.com/cn/home/indexv3.html) | 官网或文档列出的主机 |
| [中信银行 · CITIC](Surge/Finance/CITIC.list) | `www.citicbank.com` | [www.citicbank.com](https://www.citicbank.com/) | 官网入口 |
| [中国民生银行 · CMBC](Surge/Finance/CMBC.list) | `www.cmbc.com.cn` | [www.cmbc.com.cn](https://www.cmbc.com.cn/) | 官网入口 |
| [招商银行 · ChinaMerchantsBank](Surge/Finance/ChinaMerchantsBank.list) | `www.cmbchina.com`、`m.cmbchina.com`、`pbsz.ebank.cmbchina.com`、`cc.cmbchina.com` | [www.cmbchina.com](https://www.cmbchina.com) | 官网或文档列出的主机 |
| [中国工商银行 · ICBC](Surge/Finance/ICBC.list) | `www.icbc.com.cn`、`mybank.icbc.com.cn` | [www.icbc.com.cn](https://www.icbc.com.cn) | 官网或文档列出的主机 |
| [Finance/Mastercard](Surge/Finance/Mastercard.list) | `www.mastercard.com` | [www.mastercard.com](https://www.mastercard.com) | 官网入口 |
| [中国邮政储蓄银行 · PSBC](Surge/Finance/PSBC.list) | `www.psbc.com` | [www.psbc.com](https://www.psbc.com/cn/) | 官网入口 |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `developer.paypal.com` | [developer.paypal.com](https://developer.paypal.com) | 官网入口 |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `api-m.paypal.com`、`api-m.sandbox.paypal.com` | [developer.paypal.com](https://developer.paypal.com/api/rest/requests/) | 官网或文档列出的主机 |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `paypal.me` | [paypal.me](https://paypal.me/) | 入口跳转至 www.paypal.com |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `www.paypal.com` | [www.paypal.com](https://www.paypal.com) | 官网入口 |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `www.paypal.me` | [www.paypal.me](https://www.paypal.me) | 入口跳转至 www.paypal.com |
| [Finance/Payoneer](Surge/Finance/Payoneer.list) | `www.payoneer.com` | [www.payoneer.com](https://www.payoneer.com) | 官网入口 |
| [浦发银行 · SPDB](Surge/Finance/SPDB.list) | `www.spdb.com.cn` | [www.spdb.com.cn](https://www.spdb.com.cn/) | 官网入口 |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `dashboard.stripe.com` | [dashboard.stripe.com](https://dashboard.stripe.com) | 官网入口 |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `docs.stripe.com` | [docs.stripe.com](https://docs.stripe.com) | 官网入口 |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `api.stripe.com`、`js.stripe.com`、`checkout.stripe.com`、`buy.stripe.com`、`connect.stripe.com`、`billing.stripe.com`、`invoice.stripe.com`、`hooks.stripe.com`、`files.stripe.com` | [docs.stripe.com](https://docs.stripe.com/ips) | 官网或文档列出的主机 |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `stripe.com` | [stripe.com](https://stripe.com) | 官网入口 |
| [财付通 · Tenpay](Surge/Finance/Tenpay.list) | `www.tenpay.com` | [www.tenpay.com](https://www.tenpay.com/v4/index.html) | 官网入口 |
| [中国银联 · UnionPay](Surge/Finance/UnionPay.list) | `www.unionpay.com`、`cn.unionpay.com` | [www.unionpay.com](https://www.unionpay.com) | 官网或文档列出的主机 |
| [Finance/UnionPay](Surge/Finance/UnionPay.list) | `www.unionpayintl.com`、`m.unionpayintl.com` | [www.unionpayintl.com](https://www.unionpayintl.com) | 官网或文档列出的主机 |
| [Finance/Visa](Surge/Finance/Visa.list) | `usa.visa.com` | [usa.visa.com](https://usa.visa.com) | 入口跳转至 www.visa.com |
| [Finance/Visa](Surge/Finance/Visa.list) | `www.visa.com` | [www.visa.com](https://www.visa.com) | 官网入口 |
| [Visa 中国 · VisaCN](Surge/Finance/VisaCN.list) | `www.visa.com.cn`、`www.visa.cn` | [www.visa.com.cn](https://www.visa.com.cn) | 官网或文档列出的主机 |
| [微信支付 · WeChatPay](Surge/Finance/WeChatPay.list) | `pay.wechatpay.cn`、`gtimg.wechatpay.cn` | [pay.wechatpay.cn](https://pay.wechatpay.cn/) | 官网或文档列出的主机 |
| [Finance/Wise](Surge/Finance/Wise.list) | `api.wise.com`、`api.wise-sandbox.com` | [docs.wise.com](https://docs.wise.com/api-reference) | 官网或文档列出的主机 |
| [Finance/Wise](Surge/Finance/Wise.list) | `wise.com` | [wise.com](https://wise.com) | 官网入口 |

### 购物

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [速卖通 · AliExpress](Surge/Shopping/AliExpress.list) | `www.aliexpress.com` | [help.aliyun.com](https://help.aliyun.com) | 官网或文档列出的主机 |
| [亚马逊 · Amazon](Surge/Shopping/Amazon.list) | `www.amazon.com`、`www.amazon.co.jp`、`www.amazon.co.uk`、`www.amazon.ca`、`www.amazon.de`、`www.amazon.com.au`、`www.amazon.fr`、`www.amazon.in`、`www.amazon.sg`、`www.amazon.es`、`www.amazon.it` | [www.aboutamazon.ca](https://www.aboutamazon.ca/) | 官网或文档列出的主机 |
| [Shopping/Amazon](Surge/Shopping/Amazon.list) | `m.media-amazon.com` | [www.amazon.cn](https://www.amazon.cn) | 官网或文档列出的主机 |
| [Apple 官方商城 · AppleStore](Surge/Shopping/AppleStore.list) | `store.apple.com`、`secure.store.apple.com`、`store.storeimages.cdn-apple.com`、`store.storevideos.cdn-apple.com` | [www.apple.com](https://www.apple.com/store) | 官网或文档列出的主机 |
| [Shopping/BestBuy](Surge/Shopping/BestBuy.list) | `www.bestbuy.com` | [www.bestbuy.com](https://www.bestbuy.com) | 官网入口 |
| [Shopping/Costco](Surge/Shopping/Costco.list) | `www.costco.com` | [www.costco.com](https://www.costco.com) | 官网入口 |
| [当当网 · Dangdang](Surge/Shopping/Dangdang.list) | `www.dangdang.com`、`book.dangdang.com`、`login.dangdang.com`、`order.dangdang.com`、`search.dangdang.com`、`shopping.dangdang.com` | [www.dangdang.com](https://www.dangdang.com) | 官网或文档列出的主机 |
| [Shopping/Etsy](Surge/Shopping/Etsy.list) | `www.etsy.com`、`img0.etsystatic.com`、`img1.etsystatic.com` | [www.etsy.com](https://www.etsy.com) | 官网或文档列出的主机 |
| [华为商城 · HuaweiStore](Surge/Shopping/HuaweiStore.list) | `www.vmall.com`、`m.vmall.com`、`openapi.vmall.com`、`res.vmallres.com` | [www.vmall.com](https://www.vmall.com) | 官网或文档列出的主机 |
| [Shopping/JD](Surge/Shopping/JD.list) | `*.360buyimg.com` | [www.jd.com](https://www.jd.com) | 官网页面引用多组 360buyimg 静态资源分片 |
| [Shopping/Lazada](Surge/Shopping/Lazada.list) | `www.lazada.co.th` | [www.lazada.co.th](https://www.lazada.co.th) | 官网入口 |
| [Shopping/Lazada](Surge/Shopping/Lazada.list) | `www.lazada.sg` | [www.lazada.sg](https://www.lazada.sg) | 官网入口 |
| [Shopping/Mercari](Surge/Shopping/Mercari.list) | `www.mercari.com` | [www.mercari.com](https://www.mercari.com/) | 官网入口 |
| [Shopping/Mercari](Surge/Shopping/Mercari.list) | `jp.mercari.com` | [jp.mercari.com](https://jp.mercari.com/) | 官网入口 |
| [Shopping/Rakuten](Surge/Shopping/Rakuten.list) | `www.rakuten.co.jp` | [www.rakuten.co.jp](https://www.rakuten.co.jp) | 官网入口 |
| [什么值得买 · SMZDM](Surge/Shopping/SMZDM.list) | `www.smzdm.com` | [www.smzdm.com](https://www.smzdm.com) | 官网入口 |
| [Shopping/Shein](Surge/Shopping/Shein.list) | `www.shein.com`、`us.shein.com` | [www.shein.com](https://www.shein.com) | 官网或文档列出的主机 |
| [苏宁易购 · Suning](Surge/Shopping/Suning.list) | `www.suning.com`、`m.suning.com`、`product.suning.com`、`list.suning.com`、`order.suning.com`、`passport.suning.com`、`my.suning.com` | [www.suning.com](https://www.suning.com) | 官网或文档列出的主机 |
| [Shopping/Temu](Surge/Shopping/Temu.list) | `www.temu.com` | [www.temu.com](https://www.temu.com) | 官网入口 |
| [唯品会 · Vipshop](Surge/Shopping/Vipshop.list) | `m.vip.com` | [m.vip.com](https://m.vip.com) | 官网入口 |
| [Shopping/Vipshop](Surge/Shopping/Vipshop.list) | `www.vip.com` | [www.vip.com](https://www.vip.com) | 官网入口 |
| [Shopping/Walmart](Surge/Shopping/Walmart.list) | `www.walmart.com` | [www.walmart.com](https://www.walmart.com) | 官网入口 |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `www.ebay.co.uk` | [www.ebay.co.uk](https://www.ebay.co.uk) | 官网入口 |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `www.ebay.com`、`cart.ebay.com`、`signin.ebay.com`、`i.ebayimg.com` | [www.ebay.com](https://www.ebay.com) | 官网或文档列出的主机 |

### 云计算

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `aws.amazon.com`、`*.console.aws.amazon.com`、`docs.aws.amazon.com`、`signin.aws.amazon.com` | [aws.amazon.com](https://aws.amazon.com/console/) | 官网控制台与区域子域文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `ec2.amazonaws.com`、`ec2.us-east-1.amazonaws.com`、`ec2.ap-northeast-1.amazonaws.com`、`ec2.ap-southeast-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ec2-service.html) | 官网或文档列出的主机 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `iam.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/iam-service.html) | 官网或文档列出的主机 |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `ecs.aliyuncs.com`、`ecs.cn-hangzhou.aliyuncs.com`、`ecs.cn-shanghai.aliyuncs.com`、`ecs.cn-beijing.aliyuncs.com`、`ecs.cn-hongkong.aliyuncs.com`、`ecs.ap-southeast-1.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/ecs/developer-reference/api-ecs-2014-05-26-endpoint) | 官网或文档列出的主机 |
| [Cloud/Aliyun](Surge/Cloud/Aliyun.list) | `api.aliyun.com` | [api.aliyun.com](https://api.aliyun.com) | 官网入口 |
| [Cloud/Aliyun](Surge/Cloud/Aliyun.list) | `account.aliyun.com` | [console.aliyun.com](https://console.aliyun.com) | 官网或文档列出的主机 |
| [Cloud/Aliyun](Surge/Cloud/Aliyun.list) | `help.aliyun.com`、`www.aliyun.com` | [help.aliyun.com](https://help.aliyun.com) | 官网或文档列出的主机 |
| [百度智能云 · BaiduCloud](Surge/Cloud/BaiduCloud.list) | `cloud.baidu.com` | [cloud.baidu.com](https://cloud.baidu.com) | 官网入口 |
| [Cloud/BaiduCloud](Surge/Cloud/BaiduCloud.list) | `console.bce.baidu.com` | [console.bce.baidu.com](https://console.bce.baidu.com) | 官网入口 |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `api.cloudflare.com` | [developers.cloudflare.com](https://developers.cloudflare.com/api/) | 官网或文档列出的主机 |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `dash.cloudflare.com` | [dash.cloudflare.com](https://dash.cloudflare.com) | 官网入口 |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `developers.cloudflare.com` | [developers.cloudflare.com](https://developers.cloudflare.com) | 官网入口 |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `www.cloudflare.com` | [www.cloudflare.com](https://www.cloudflare.com) | 官网入口 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `cloud.digitalocean.com` | [cloud.digitalocean.com](https://cloud.digitalocean.com) | 官网入口 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `api.digitalocean.com` | [docs.digitalocean.com](https://docs.digitalocean.com/products/droplets/how-to/create/) | 官网或文档列出的主机 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `docs.digitalocean.com` | [docs.digitalocean.com](https://docs.digitalocean.com) | 官网入口 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `www.digitalocean.com` | [www.digitalocean.com](https://www.digitalocean.com) | 官网入口 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `console.firebase.google.com` | [console.firebase.google.com](https://console.firebase.google.com) | 入口跳转至 accounts.google.com |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebase.google.com` | [firebase.google.com](https://firebase.google.com) | 官网入口 |
| [Cloud/FlyIO](Surge/Cloud/FlyIO.list) | `fly.io` | [fly.io](https://fly.io) | 官网入口 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `dashboard.heroku.com` | [dashboard.heroku.com](https://dashboard.heroku.com) | 官网入口 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `devcenter.heroku.com` | [devcenter.heroku.com](https://devcenter.heroku.com) | 官网入口 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `api.heroku.com` | [devcenter.heroku.com](https://devcenter.heroku.com/articles/platform-api-reference) | 官网或文档列出的主机 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `www.heroku.com` | [www.heroku.com](https://www.heroku.com) | 官网入口 |
| [Cloud/Hetzner](Surge/Cloud/Hetzner.list) | `console.hetzner.cloud` | [console.hetzner.cloud](https://console.hetzner.cloud) | 入口跳转至 console.hetzner.com |
| [Cloud/Hetzner](Surge/Cloud/Hetzner.list) | `www.hetzner.com`、`console.hetzner.com`、`accounts.hetzner.com`、`docs.hetzner.cloud` | [www.hetzner.com](https://www.hetzner.com) | 官网或文档列出的主机 |
| [华为云 · HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `support.huaweicloud.com` | [support.huaweicloud.com](https://support.huaweicloud.com) | 官网入口 |
| [Cloud/HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `www.huaweicloud.com`、`console.huaweicloud.com`、`portal.huaweicloud.com` | [www.huaweicloud.com](https://www.huaweicloud.com) | 官网或文档列出的主机 |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `cloud.linode.com` | [cloud.linode.com](https://cloud.linode.com) | 官网入口 |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `api.linode.com` | [techdocs.akamai.com](https://techdocs.akamai.com/linode-api/reference/get-started) | 官网或文档列出的主机 |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `www.linode.com` | [www.linode.com](https://www.linode.com) | 官网入口 |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `app.netlify.com` | [app.netlify.com](https://app.netlify.com) | 官网入口 |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `docs.netlify.com` | [docs.netlify.com](https://docs.netlify.com) | 官网入口 |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `api.netlify.com` | [docs.netlify.com](https://docs.netlify.com/api-and-cli-guides/api-guides/get-started-with-api/) | 官网或文档列出的主机 |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `www.netlify.com` | [www.netlify.com](https://www.netlify.com) | 官网入口 |
| [Cloud/OVH](Surge/Cloud/OVH.list) | `www.ovhcloud.com`、`us.ovhcloud.com` | [www.ovhcloud.com](https://www.ovhcloud.com) | 官网或文档列出的主机 |
| [Cloud/OracleCloud](Surge/Cloud/OracleCloud.list) | `cloud.oracle.com` | [cloud.oracle.com](https://cloud.oracle.com) | 官网入口 |
| [七牛云 · Qiniu](Surge/Cloud/Qiniu.list) | `api.qiniuapi.com` | [developer.qiniu.com](https://developer.qiniu.com/kodo/1671/region-endpoint-fq) | 官网或文档列出的主机 |
| [Cloud/Qiniu](Surge/Cloud/Qiniu.list) | `www.qiniu.com`、`portal.qiniu.com`、`developer.qiniu.com`、`status.qiniu.com`、`sso.qiniu.com` | [www.qiniu.com](https://www.qiniu.com) | 官网或文档列出的主机 |
| [Cloud/Railway](Surge/Cloud/Railway.list) | `railway.com` | [railway.com](https://railway.com) | 官网入口 |
| [Cloud/Render](Surge/Cloud/Render.list) | `dashboard.render.com` | [dashboard.render.com](https://dashboard.render.com) | 官网入口 |
| [Cloud/Render](Surge/Cloud/Render.list) | `api.render.com` | [render.com](https://render.com/docs/api) | 官网或文档列出的主机 |
| [Cloud/Render](Surge/Cloud/Render.list) | `render.com` | [render.com](https://render.com) | 官网入口 |
| [Cloud/Supabase](Surge/Cloud/Supabase.list) | `api.supabase.com` | [supabase.com](https://supabase.com/docs/reference/api/introduction) | 官网或文档列出的主机 |
| [Cloud/Supabase](Surge/Cloud/Supabase.list) | `supabase.com` | [supabase.com](https://supabase.com) | 官网入口 |
| [又拍云 · Upyun](Surge/Cloud/Upyun.list) | `console.upyun.com` | [console.upyun.com](https://console.upyun.com) | 官网入口 |
| [Cloud/Upyun](Surge/Cloud/Upyun.list) | `www.upyun.com` | [www.upyun.com](https://www.upyun.com) | 官网入口 |
| [Cloud/Vercel](Surge/Cloud/Vercel.list) | `vercel.com` | [vercel.com](https://vercel.com) | 官网入口 |
| [Cloud/Vercel](Surge/Cloud/Vercel.list) | `api.vercel.com` | [vercel.com](https://vercel.com/docs/cli/api) | 官网或文档列出的主机 |
| [火山引擎 · Volcengine](Surge/Cloud/Volcengine.list) | `www.volcengine.com`、`console.volcengine.com`、`portal.volccdn.com` | [www.volcengine.com](https://www.volcengine.com) | 官网或文档列出的主机 |

### 网络测速

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [SpeedTest/Cloudflare](Surge/SpeedTest/Cloudflare.list) | `speed.cloudflare.com` | [speed.cloudflare.com](https://speed.cloudflare.com) | 官网入口 |
| [SpeedTest/Fast](Surge/SpeedTest/Fast.list) | `fast.com` | [fast.com](https://fast.com) | 官网入口 |
| [SpeedTest/Fast](Surge/SpeedTest/Fast.list) | `api.fast.com` | [fast.com](https://fast.com/app-0bffe1.js) | 测速网页客户端引用 |
| [SpeedTest/GoogleFiber](Surge/SpeedTest/GoogleFiber.list) | `speedtest.googlefiber.net` | [speedtest.googlefiber.net](https://speedtest.googlefiber.net) | 入口跳转至 gfiber.com |
| [SpeedTest/LibreSpeed](Surge/SpeedTest/LibreSpeed.list) | `librespeed.org` | [librespeed.org](https://librespeed.org) | 官网入口 |
| [SpeedTest/MLab](Surge/SpeedTest/MLab.list) | `locate.measurementlab.net` | [www.measurementlab.net](https://www.measurementlab.net/develop/locate-v2/) | 官网或文档列出的主机 |
| [SpeedTest/MLab](Surge/SpeedTest/MLab.list) | `speed.measurementlab.net` | [speed.measurementlab.net](https://speed.measurementlab.net) | 官网入口 |
| [SpeedTest/MSpeed](Surge/SpeedTest/MSpeed.list) | `speedtest.im` | [speedtest.im](https://speedtest.im) | 官网入口 |
| [SpeedTest/Meter](Surge/SpeedTest/Meter.list) | `meter.net` | [meter.net](https://meter.net) | 入口跳转至 www.meter.net |
| [SpeedTest/Meter](Surge/SpeedTest/Meter.list) | `www.meter.net` | [www.meter.net](https://www.meter.net) | 官网入口 |
| [SpeedTest/NPerf](Surge/SpeedTest/NPerf.list) | `www.nperf.com`、`cdn.nperf.com`、`ws.nperf.com`、`stats.nperf.com` | [www.nperf.com](https://www.nperf.com) | 官网或文档列出的主机 |
| [SpeedTest/Ookla](Surge/SpeedTest/Ookla.list) | `ipv6-api.speedtest.net` | [r.cdnst.net](https://r.cdnst.net/assets/index-CdAqUtCa.js) | 测速网页客户端引用 |
| [SpeedTest/Ookla](Surge/SpeedTest/Ookla.list) | `speedtest.net`、`www.speedtest.net`、`results.speedtest.net`、`speedtest-univ-results-api.speedtest.net`、`r.cdnst.net` | [www.speedtest.net](https://www.speedtest.net) | 官网或文档列出的主机 |
| [SpeedTest/SpeedOfMe](Surge/SpeedTest/SpeedOfMe.list) | `speedof.me`、`api.speedof.me`、`cdn3.speedof.me`、`s.speedof.me` | [speedof.me](https://speedof.me) | 官网或文档列出的主机 |
| [SpeedTest/SpeedtestCN](Surge/SpeedTest/SpeedtestCN.list) | `www.speedtest.cn`、`speedtest.cn`、`m.speedtest.cn`、`api-v3.speedtest.cn`、`api-v3-ipv6.speedtest.cn`、`nodes-api.speedtest.cn`、`file2.speedtest.cn` | [www.speedtest.cn](https://www.speedtest.cn) | 官网或文档列出的主机 |
| [SpeedTest/TestMy](Surge/SpeedTest/TestMy.list) | `testmy.net` | [testmy.net](https://testmy.net) | 官网入口 |

## 第四阶段

本批只收录精确主机。已由旧后缀覆盖的主机另列在[服务细分规则](SPECIFIC.md)。

### AI

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [AI/Cohere](Surge/AI/Cohere.list) | `cohere.com` | [cohere.com](https://cohere.com) |
| [AI/Cohere](Surge/AI/Cohere.list) | `dashboard.cohere.com` | [dashboard.cohere.com](https://dashboard.cohere.com) |
| [AI/Cohere](Surge/AI/Cohere.list) | `api.cohere.com` | [docs.cohere.com](https://docs.cohere.com/reference/chat) |
| [AI/Coze](Surge/AI/Coze.list) | `www.coze.com` | [www.coze.com](https://www.coze.com) |
| [AI/DeepMind](Surge/AI/DeepMind.list) | `www.deepmind.google`、`deepmind.google` | [www.deepmind.google](https://www.deepmind.google) |
| [AI/Dify](Surge/AI/Dify.list) | `dify.ai` | [dify.ai](https://dify.ai) |
| [AI/Dify](Surge/AI/Dify.list) | `cloud.dify.ai` | [cloud.dify.ai](https://cloud.dify.ai) |
| [AI/Dify](Surge/AI/Dify.list) | `api.dify.ai` | [docs.dify.ai](https://docs.dify.ai/api-reference/chat/send-chat-message) |
| [AI/ElevenLabs](Surge/AI/ElevenLabs.list) | `elevenlabs.io` | [elevenlabs.io](https://elevenlabs.io) |
| [AI/ElevenLabs](Surge/AI/ElevenLabs.list) | `api.elevenlabs.io`、`api.us.elevenlabs.io`、`api.eu.residency.elevenlabs.io`、`api.in.residency.elevenlabs.io`、`api.sg.residency.elevenlabs.io` | [elevenlabs.io](https://elevenlabs.io/docs/api-reference/text-to-speech/convert) |
| [AI/Fireworks](Surge/AI/Fireworks.list) | `fireworks.ai` | [fireworks.ai](https://fireworks.ai) |
| [AI/Fireworks](Surge/AI/Fireworks.list) | `app.fireworks.ai` | [app.fireworks.ai](https://app.fireworks.ai/) |
| [AI/Fireworks](Surge/AI/Fireworks.list) | `api.fireworks.ai` | [docs.fireworks.ai](https://docs.fireworks.ai/getting-started/quickstart) |
| [AI/GoogleLabs](Surge/AI/GoogleLabs.list) | `labs.google` | [labs.google](https://labs.google) |
| [AI/Grok-Platform](Surge/AI/Grok-Platform.list) | `*.x.ai` | [docs.x.ai](https://docs.x.ai/) | xAI 官方主站、控制台、文档与开放 API（x.ai、www.x.ai、api.x.ai、console.x.ai、docs.x.ai、accounts.x.ai 均通过 DoH 核验） |
| [AI/Groq](Surge/AI/Groq.list) | `groq.com` | [groq.com](https://groq.com) |
| [AI/Groq](Surge/AI/Groq.list) | `console.groq.com` | [console.groq.com](https://console.groq.com) |
| [AI/Groq](Surge/AI/Groq.list) | `api.groq.com` | [console.groq.com](https://console.groq.com/docs/quickstart) |
| [月之暗面开放平台 · Kimi-API](Surge/AI/Kimi-API.list) | `api.moonshot.cn` | [platform.kimi.com](https://platform.kimi.com/docs/guide/start-using-kimi-api) |
| [AI/Kimi-API](Surge/AI/Kimi-API.list) | `api.moonshot.ai`、`platform.kimi.ai` | [platform.moonshot.ai](https://platform.moonshot.ai/docs/guide/start-using-kimi-api) |
| [AI/Kimi-API](Surge/AI/Kimi-API.list) | `platform.moonshot.ai` | [platform.moonshot.ai](https://platform.moonshot.ai) |
| [AI/Kimi-API](Surge/AI/Kimi-API.list) | `platform.moonshot.cn` | [platform.moonshot.cn](https://platform.moonshot.cn) |
| [AI/MiniMax-API](Surge/AI/MiniMax-API.list) | `api.minimax.io`、`api-us.minimax.io`、`platform.minimax.io` | [platform.minimax.io](https://platform.minimax.io/docs/api-reference/text-openai-api) |
| [MiniMax 国内 · MiniMaxCN](Surge/AI/MiniMaxCN.list) | `www.minimaxi.com`、`www.minimax.cn` | [www.minimaxi.com](https://www.minimaxi.com) |
| [AI/MiniMax](Surge/AI/MiniMax.list) | `www.minimax.io` | [www.minimax.io](https://www.minimax.io) |
| [AI/NotebookLM](Surge/AI/NotebookLM.list) | `notebooklm.google.com`、`notebook.google.com` | [notebooklm.google.com](https://notebooklm.google.com) |
| [AI/OpenRouter](Surge/AI/OpenRouter.list) | `openrouter.ai`、`mcp.openrouter.ai` | [openrouter.ai](https://openrouter.ai/docs/quickstart) |
| [通义千问网页版 · Qianwen](Surge/AI/Qianwen.list) | `www.qianwen.com`、`api.qianwen.com`、`chat2-api.qianwen.com` | [www.qianwen.com](https://www.qianwen.com) |
| [阿里云百炼接口 · Qwen-API](Surge/AI/Qwen-API.list) | `dashscope-intl.aliyuncs.com`、`dashscope.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/model-studio/compatibility-of-openai-with-dashscope) |
| [AI/Replicate](Surge/AI/Replicate.list) | `replicate.com`、`api.replicate.com` | [replicate.com](https://replicate.com/docs/reference/http) |
| [AI/Runway](Surge/AI/Runway.list) | `runwayml.com`、`runway.com` | [runwayml.com](https://runwayml.com) |
| [AI/Runway](Surge/AI/Runway.list) | `app.runwayml.com` | [app.runwayml.com](https://app.runwayml.com) |
| [AI/Stability](Surge/AI/Stability.list) | `stability.ai` | [stability.ai](https://stability.ai) |
| [AI/Stability](Surge/AI/Stability.list) | `platform.stability.ai` | [platform.stability.ai](https://platform.stability.ai) |
| [AI/Suno](Surge/AI/Suno.list) | `suno.com` | [suno.com](https://suno.com) |
| [AI/Suno](Surge/AI/Suno.list) | `www.suno.com` | [www.suno.com](https://www.suno.com) |
| [AI/Together](Surge/AI/Together.list) | `www.together.ai` | [www.together.ai](https://www.together.ai) |
| [AI/Together](Surge/AI/Together.list) | `api.together.ai` | [docs.together.ai](https://docs.together.ai/docs/quickstart) |
| [文心一言 · Wenxin](Surge/AI/Wenxin.list) | `yiyan.baidu.com`、`wenxin.baidu.com` | [yiyan.baidu.com](https://yiyan.baidu.com) |
| [智谱清言 · Zhipu](Surge/AI/Zhipu.list) | `open.bigmodel.cn` | [open.bigmodel.cn](https://open.bigmodel.cn) |
| [AI/Zhipu](Surge/AI/Zhipu.list) | `chatglm.cn` | [chatglm.cn](https://chatglm.cn) |
| [AI/Zhipu](Surge/AI/Zhipu.list) | `z.ai`、`chat.z.ai` | [z.ai](https://z.ai) |
| [AI/Zhipu](Surge/AI/Zhipu.list) | `docs.z.ai` | [docs.z.ai](https://docs.z.ai) |
| [AI/Zhipu](Surge/AI/Zhipu.list) | `api.z.ai` | [docs.z.ai](https://docs.z.ai/guides/overview/quick-start) |

### 游戏

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Game/Bungie](Surge/Game/Bungie.list) | `www.bungie.net` | [www.bungie.net](https://www.bungie.net) |
| [Game/Faceit](Surge/Game/Faceit.list) | `www.faceit.com`、`cdn-frontend.faceit-cdn.net` | [www.faceit.com](https://www.faceit.com) |
| [Game/FinalFantasyXIV](Surge/Game/FinalFantasyXIV.list) | `www.finalfantasyxiv.com`、`na.finalfantasyxiv.com` | [www.finalfantasyxiv.com](https://www.finalfantasyxiv.com) |
| [Game/GeForceNow](Surge/Game/GeForceNow.list) | `play.geforcenow.com` | [play.geforcenow.com](https://play.geforcenow.com) |
| [Game/GOG](Surge/Game/GOG.list) | `www.gog.com`、`login.gog.com`、`api.gog.com`、`images.gog.com` | [www.gog.com](https://www.gog.com) |
| [Game/GOGDownload](Surge/Game/GOGDownload.list) | `webinstallers.gog-statics.com` | [www.gog.com](https://www.gog.com) |
| [Game/GOGGalaxy](Surge/Game/GOGGalaxy.list) | `auth.gog.com`、`content-system.gog.com`、`gogalaxy.gog-statics.com` | [www.gog.com](https://www.gog.com/galaxy) |
| [Game/GuildWars2](Surge/Game/GuildWars2.list) | `www.guildwars2.com` | [www.guildwars2.com](https://www.guildwars2.com) |
| [Game/GuildWars2](Surge/Game/GuildWars2.list) | `account.arena.net` | [account.arena.net](https://account.arena.net/welcome) |
| [王者荣耀 · HonorOfKings](Surge/Game/HonorOfKings.list) | `pvp.qq.com` | [pvp.qq.com](https://pvp.qq.com) |
| [Game/HumbleBundle](Surge/Game/HumbleBundle.list) | `www.humblebundle.com`、`cdn.humblebundle.com` | [www.humblebundle.com](https://www.humblebundle.com) |
| [Game/Itch](Surge/Game/Itch.list) | `itch.io`、`static.itch.io` | [itch.io](https://itch.io) |
| [英雄联盟国服 · LoLCN](Surge/Game/LoLCN.list) | `lol.qq.com` | [lol.qq.com](https://lol.qq.com) |
| [Game/Luna](Surge/Game/Luna.list) | `gaming.amazon.com` | [gaming.amazon.com](https://gaming.amazon.com) |
| [Game/Luna](Surge/Game/Luna.list) | `luna.amazon.com` | [luna.amazon.com](https://luna.amazon.com) |
| [Game/PUBG](Surge/Game/PUBG.list) | `www.pubg.com` | [www.pubg.com](https://www.pubg.com) |
| [绝地求生国服 · PUBGCN](Surge/Game/PUBGCN.list) | `pubg.qq.com` | [pubg.qq.com](https://pubg.qq.com) |
| [Game/Rockstar](Surge/Game/Rockstar.list) | `www.rockstargames.com` | [www.rockstargames.com](https://www.rockstargames.com) |
| [Game/Rockstar](Surge/Game/Rockstar.list) | `socialclub.rockstargames.com` | [socialclub.rockstargames.com](https://socialclub.rockstargames.com) |
| [Game/SquareEnix](Surge/Game/SquareEnix.list) | `www.square-enix-games.com` | [www.square-enix-games.com](https://www.square-enix-games.com) |
| [腾讯游戏 · TencentGames](Surge/Game/TencentGames.list) | `game.qq.com` | [game.qq.com](https://game.qq.com) |
| [无畏契约国服 · ValorantCN](Surge/Game/ValorantCN.list) | `val.qq.com` | [val.qq.com](https://val.qq.com) |
| [Game/Warframe](Surge/Game/Warframe.list) | `www.warframe.com`、`store.warframe.com` | [www.warframe.com](https://www.warframe.com/download) |
| [Game/WarframeDownload](Surge/Game/WarframeDownload.list) | `content.warframe.com` | [www.warframe.com](https://www.warframe.com/download) |
| [Game/WeGame](Surge/Game/WeGame.list) | `www.wegame.com.cn` | [www.wegame.com.cn](https://www.wegame.com.cn) |

### 流媒体

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [AcFun 弹幕视频网 · AcFun](Surge/Media/AcFun.list) | `www.acfun.cn`、`live.acfun.cn`、`m.acfun.cn`、`cdn.aixifan.com`、`cdnfile.aixifan.com` | [www.acfun.cn](https://www.acfun.cn) |
| [Media/BBCiPlayer](Surge/Media/BBCiPlayer.list) | `ibl.api.bbc.co.uk`、`iplayer-web.files.bbci.co.uk` | [www.bbc.co.uk](https://www.bbc.co.uk/iplayer) |
| [Media/BritBox](Surge/Media/BritBox.list) | `www.britbox.com` | [www.britbox.com](https://www.britbox.com) |
| [Media/Catchplay](Surge/Media/Catchplay.list) | `www.catchplay.com` | [www.catchplay.com](https://www.catchplay.com) |
| [央视网 · CCTV](Surge/Media/CCTV.list) | `tv.cctv.com`、`tv.cctv.cn`、`r.img.cctvpic.com` | [tv.cctv.com](https://tv.cctv.com) |
| [Media/Channel4](Surge/Media/Channel4.list) | `www.channel4.com`、`static.c4assets.com`、`static.channel4.com` | [www.channel4.com](https://www.channel4.com) |
| [Media/DAZN](Surge/Media/DAZN.list) | `www.dazn.com`、`cdn.dazn.com`、`static.dazndn.com` | [www.dazn.com](https://www.dazn.com) |
| [Media/DiscoveryPlus](Surge/Media/DiscoveryPlus.list) | `www.discoveryplus.com` | [www.discoveryplus.com](https://www.discoveryplus.com) |
| [Media/FOD](Surge/Media/FOD.list) | `fod.fujitv.co.jp` | [fod.fujitv.co.jp](https://fod.fujitv.co.jp) |
| [Media/Hotstar](Surge/Media/Hotstar.list) | `www.hotstar.com` | [www.hotstar.com](https://www.hotstar.com) |
| [虎牙直播 · Huya](Surge/Media/Huya.list) | `www.huya.com` | [www.huya.com](https://www.huya.com) |
| [虎牙开播与分发 · HuyaLive](Surge/Media/HuyaLive.list) | `al.flv.huya.com`、`al.hls.huya.com`、`hs.flv.huya.com`、`hs.hls.huya.com`、`tx.flv.huya.com`、`tx.hls.huya.com` | [www.huya.com](https://www.huya.com) |
| [Media/ITVX](Surge/Media/ITVX.list) | `www.itv.com`、`stream-starter.fastly.ottstream.itv.com` | [www.itv.com](https://www.itv.com) |
| [Media/JioCinema](Surge/Media/JioCinema.list) | `www.jiocinema.com` | [www.jiocinema.com](https://www.jiocinema.com) |
| [Media/LineTV](Surge/Media/LineTV.list) | `www.linetv.tw`、`web-static.linetv.tw`、`static-img.linetv.tw` | [www.linetv.tw](https://www.linetv.tw) |
| [Media/MyTVSuper](Surge/Media/MyTVSuper.list) | `www.mytvsuper.com` | [www.mytvsuper.com](https://www.mytvsuper.com) |
| [Media/ParamountPlus](Surge/Media/ParamountPlus.list) | `www.paramountplus.com`、`player-services.paramountplus.com` | [www.paramountplus.com](https://www.paramountplus.com) |
| [Media/Peacock](Surge/Media/Peacock.list) | `www.peacocktv.com`、`oauth.id.peacocktv.com`、`imageservice.disco.peacocktv.com` | [www.peacocktv.com](https://www.peacocktv.com) |
| [Media/Plex](Surge/Media/Plex.list) | `www.plex.tv`、`watch.plex.tv`、`api.plex.tv`、`images.plex.tv` | [www.plex.tv](https://www.plex.tv) |
| [Media/Plex](Surge/Media/Plex.list) | `app.plex.tv` | [app.plex.tv](https://app.plex.tv) |
| [Media/Pluto](Surge/Media/Pluto.list) | `pluto.tv`、`player-services.pluto.tv` | [pluto.tv](https://pluto.tv) |
| [Media/Roku](Surge/Media/Roku.list) | `therokuchannel.roku.com`、`app.roku.com` | [therokuchannel.roku.com](https://therokuchannel.roku.com) |
| [Media/Tubi](Surge/Media/Tubi.list) | `tubitv.com` | [tubitv.com](https://tubitv.com) |
| [Media/Tubi](Surge/Media/Tubi.list) | `www.tubitv.com` | [www.tubitv.com](https://www.tubitv.com) |
| [土豆视频 · Tudou](Surge/Media/Tudou.list) | `www.tudou.com` | [www.tudou.com](https://www.tudou.com) |
| [Media/TVer](Surge/Media/TVer.list) | `tver.jp`、`s.tver.jp` | [tver.jp](https://tver.jp) |
| [Media/UNext](Surge/Media/UNext.list) | `www.unext.jp`、`video.unext.jp`、`video-static.unext.jp`、`account.unext.jp` | [www.unext.jp](https://www.unext.jp) |
| [Media/Viki](Surge/Media/Viki.list) | `www.viki.com` | [www.viki.com](https://www.viki.com) |
| [Media/Viu](Surge/Media/Viu.list) | `www.viu.com` | [www.viu.com](https://www.viu.com) |
| [Media/Wowow](Surge/Media/Wowow.list) | `www.wowow.co.jp` | [www.wowow.co.jp](https://www.wowow.co.jp) |
| [央视频 · Yangshipin](Surge/Media/Yangshipin.list) | `www.yangshipin.cn`、`m.yangshipin.cn`、`s.yangshipin.cn` | [www.yangshipin.cn](https://www.yangshipin.cn) |

### 音乐与音频

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Music/AmazonMusic](Surge/Music/AmazonMusic.list) | `music.amazon.com` | [music.amazon.com](https://music.amazon.com) |
| [Music/Audible](Surge/Music/Audible.list) | `www.audible.com`、`api.audible.com`、`www.audible.co.jp`、`www.audible.co.uk`、`www.audible.de` | [www.audible.com](https://www.audible.com) |
| [Music/Audiomack](Surge/Music/Audiomack.list) | `audiomack.com` | [audiomack.com](https://audiomack.com) |
| [Music/Bandcamp](Surge/Music/Bandcamp.list) | `bandcamp.com`、`daily.bandcamp.com`、`store.bandcamp.com`、`f4.bcbits.com`、`s4.bcbits.com` | [bandcamp.com](https://bandcamp.com) |
| [Music/Castbox](Surge/Music/Castbox.list) | `castbox.fm` | [castbox.fm](https://castbox.fm) |
| [Music/Genie](Surge/Music/Genie.list) | `www.genie.co.kr`、`image.genie.co.kr` | [www.genie.co.kr](https://www.genie.co.kr) |
| [Music/IHeart](Surge/Music/IHeart.list) | `www.iheart.com`、`image.iheart.com`、`account.iheart.com` | [www.iheart.com](https://www.iheart.com) |
| [Music/Joox](Surge/Music/Joox.list) | `www.joox.com`、`api.joox.com`、`cache.api.joox.com`、`static.joox.com`、`cdn.i-joox.com` | [www.joox.com](https://www.joox.com) |
| [Music/Kugou](Surge/Music/Kugou.list) | `www.kugou.com`、`m.kugou.com`、`login-user.kugou.com`、`imgessl.kugou.com`、`staticssl.kugou.com` | [www.kugou.com](https://www.kugou.com) |
| [Music/LineMusic](Surge/Music/LineMusic.list) | `music.line.me` | [music.line.me](https://music.line.me) |
| [Music/Lizhi](Surge/Music/Lizhi.list) | `www.lizhi.fm` | [www.lizhi.fm](https://www.lizhi.fm) |
| [Music/Melon](Surge/Music/Melon.list) | `www.melon.com`、`musicwave.melon.com`、`accounts.melon.com`、`cdnimg.melon.co.kr` | [www.melon.com](https://www.melon.com) |
| [Music/Migu](Surge/Music/Migu.list) | `music.migu.cn` | [music.migu.cn](https://music.migu.cn) |
| [Music/Mixcloud](Surge/Music/Mixcloud.list) | `www.mixcloud.com`、`app.mixcloud.com`、`live.mixcloud.com`、`audio-previews.mixcloud.com` | [www.mixcloud.com](https://www.mixcloud.com) |
| [Music/Mixcloud](Surge/Music/Mixcloud.list) | `api.mixcloud.com` | [www.mixcloud.com](https://www.mixcloud.com/developers/) |
| [Music/Pandora](Surge/Music/Pandora.list) | `www.pandora.com`、`web-cdn.pandora.com` | [www.pandora.com](https://www.pandora.com) |
| [Music/PocketCasts](Surge/Music/PocketCasts.list) | `pocketcasts.com`、`static.pocketcasts.com` | [pocketcasts.com](https://pocketcasts.com) |
| [Music/PocketCasts](Surge/Music/PocketCasts.list) | `play.pocketcasts.com` | [play.pocketcasts.com](https://play.pocketcasts.com/) |
| [Music/Qobuz](Surge/Music/Qobuz.list) | `www.qobuz.com`、`play.qobuz.com`、`open.qobuz.com`、`static.qobuz.com` | [www.qobuz.com](https://www.qobuz.com) |
| [Music/Shazam](Surge/Music/Shazam.list) | `www.shazam.com`、`assets.shazam.com` | [www.shazam.com](https://www.shazam.com) |
| [Music/Xiaoyuzhou](Surge/Music/Xiaoyuzhou.list) | `www.xiaoyuzhoufm.com`、`static.xiaoyuzhoufm.com` | [www.xiaoyuzhoufm.com](https://www.xiaoyuzhoufm.com) |
| [Music/Ximalaya](Surge/Music/Ximalaya.list) | `www.ximalaya.com`、`m.ximalaya.com`、`passport.ximalaya.com`、`imagev2.xmcdn.com` | [www.ximalaya.com](https://www.ximalaya.com) |

### DNS 与时间服务

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Network/AliDNS](Surge/Network/AliDNS.list) | `dns.alidns.com` | [www.alidns.com](https://www.alidns.com) |
| [Network/AWSTime](Surge/Network/AWSTime.list) | `time.aws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/set-time.html) |
| [Network/CloudflareDNS](Surge/Network/CloudflareDNS.list) | `cloudflare-dns.com` | [developers.cloudflare.com](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/) |
| [Network/CloudflareTime](Surge/Network/CloudflareTime.list) | `time.cloudflare.com` | [developers.cloudflare.com](https://developers.cloudflare.com/time-services/ntp/usage/) |
| [Network/GoogleDNS](Surge/Network/GoogleDNS.list) | `dns.google` | [developers.google.com](https://developers.google.com/speed/public-dns/docs/using) |
| [Network/GoogleTime](Surge/Network/GoogleTime.list) | `time.google.com`、`time1.google.com`、`time2.google.com`、`time3.google.com`、`time4.google.com` | [developers.google.com](https://developers.google.com/time/guides) |
| [Network/NIST](Surge/Network/NIST.list) | `time.nist.gov` | [www.nist.gov](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/internet-time-service-its) |
| [Network/NIST](Surge/Network/NIST.list) | `time-a-b.nist.gov`、`time-b-b.nist.gov`、`time-a-g.nist.gov`、`time-a-wwv.nist.gov` | [tf.nist.gov](https://tf.nist.gov/tf-cgi/servers.cgi) |
| [Network/NTPPool](Surge/Network/NTPPool.list) | `pool.ntp.org`、`0.pool.ntp.org`、`1.pool.ntp.org`、`2.pool.ntp.org`、`3.pool.ntp.org` | [www.ntppool.org](https://www.ntppool.org/en/use.html) |
| [Network/Quad9](Surge/Network/Quad9.list) | `dns.quad9.net`、`dns10.quad9.net`、`dns11.quad9.net` | [www.quad9.net](https://www.quad9.net/service/service-addresses-and-features/) |
| [Network/Quad9](Surge/Network/Quad9.list) | `dns12.quad9.net` | [docs.quad9.net](https://docs.quad9.net/services/) |
| [Network/UbuntuTime](Surge/Network/UbuntuTime.list) | `ntp.ubuntu.com`、`1.ntp.ubuntu.com`、`2.ntp.ubuntu.com`、`3.ntp.ubuntu.com`、`4.ntp.ubuntu.com`、`ntp-bootstrap.ubuntu.com`、`ipv6.ntp.ubuntu.com` | [documentation.ubuntu.com](https://documentation.ubuntu.com/server/how-to/networking/chrony-client/) |
| [Network/WindowsTime](Surge/Network/WindowsTime.list) | `time.windows.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows-server/networking/windows-time-service/windows-time-service-tools-and-settings) |

## 第五阶段复核

以下依据只证明记录中的关联。对照资源通过逐字节比较。播放器脚本的版本路径和页面响应头可能变化，后续复查可从入口重新定位。DNS 别名记录来自域名管理方，经 Google Public DNS 查询。详见[复核结果](docs/audits/AUDIT.md)。

| 规则文件 | 匹配范围 | 依据 | 核对结果 |
| --- | --- | --- | --- |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.bilivideo.com` | [哔哩哔哩外链播放器](https://player.bilibili.com/player.html?bvid=BV1xx411c7mD)、[播放器脚本](https://s1.hdslb.com/bfs/static/player/main/core.6dcbfdb4.js) | 脚本引用 bvc-drm.bilivideo.com，确认播放授权服务，不代表所有视频分片都在该域。 |
| [Media/Douyin](Surge/Media/Douyin.list) | `*.douyincdn.com` | [抖音直播](https://live.douyin.com/)、[抖音开放平台](https://developer.open-douyin.com/) | 响应头 Content-Security-Policy 的 connect-src 明列允许访问的通配域。 |
| [Media/Douyin](Surge/Media/Douyin.list) | `*.douyinvod.com` | [抖音直播](https://live.douyin.com/)、[抖音开放平台](https://open.douyin.com/) | 响应头 connect-src 明列该通配域，另有独立的 idouyinvod.com。许可范围不说明实际请求频率。 |
| [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `avatars.steamstatic.com` | [原主机](https://avatars.steamstatic.com/1d0167575d746dadea7706685c0f3c01c8aeb6d8_full.jpg)、[对照资源](https://avatars.fastly.steamstatic.com/1d0167575d746dadea7706685c0f3c01c8aeb6d8_full.jpg) | Steam 社区头像与 avatars.fastly.steamstatic.com 的同路径内容一致。 |
| [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `community.steamstatic.com` | [原主机](https://community.steamstatic.com/public/javascript/global.js)、[对照资源](https://community.fastly.steamstatic.com/public/javascript/global.js) | Steam 社区公共脚本与 community.fastly.steamstatic.com 的同路径内容一致。 |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `steamcdn-a.akamaihd.net` | [Steamworks 用户接口](https://partner.steamgames.com/doc/webapi/ISteamUser)、[原主机](https://steamcdn-a.akamaihd.net/steam/apps/570/header.jpg)、[对照资源](https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/570/header.jpg) | 官方接口示例列出该主机，应用 570 的图片与 Steam 当前分发文件一致。 |
| [Game/SteamStore](Surge/Game/SteamStore.list) | `store.steamstatic.com` | [原主机](https://store.steamstatic.com/public/images/v6/logo_steam_footer.png)、[对照资源](https://store.fastly.steamstatic.com/public/images/v6/logo_steam_footer.png) | Steam 商店页脚图标与 store.fastly.steamstatic.com 的同路径内容一致。 |
| [Google/Search](Surge/Google/Search.list) | `suggestqueries.google.com` | [Google 自动补全响应](https://suggestqueries.google.com/complete/search?client=firefox&q=google) | 返回查询词和建议列表。其他产品也可能使用该主机。 |
| [Media/YouTube](Surge/Media/YouTube.list) | `yt3.ggpht.com` | [YouTube 官方播放器](https://www.youtube-nocookie.com/s/player/32ecd6ef/player_embed_tcl.vflset/en_US/base.js) | 图片地址匹配表达式包含 yt[3-4] 与 ggpht.com 的组合，仅确认已有的 yt3 主机。 |
| [Media/YouTube](Surge/Media/YouTube.list) | `*.googlevideo.com` | [YouTube 嵌入页](https://www.youtube-nocookie.com/embed/jNQXAC9IVRw)、[官方播放器](https://www.youtube-nocookie.com/s/player/32ecd6ef/player_embed_tcl.vflset/en_US/base.js)、[官方博客](https://blog.youtube/) | 播放器明确匹配该后缀并使用 redirector.googlevideo.com。官方博客的内容安全策略也列出通配域。 |
| [Media/QQMusic](Surge/Media/QQMusic.list) | `qqmusic.qq.com` | [腾讯域名的公开 CNAME 记录](https://dns.google/resolve?name=qqmusic.qq.com&type=CNAME)、[QQ 音乐](https://y.qq.com/portal/player.html) | 该主机指向 common.y.qq.com。只保留这一别名，未推断其子域用途。 |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `slack-imgs.com` | [原主机](https://slack-imgs.com/?url=https%3A%2F%2Fslack.com%2Ffavicon.ico)、[对照资源](https://slack.com/favicon.ico) | Slack 图片服务与官网图标内容一致。仅保留已核实的主机。 |

## 第六阶段

以下主机来自此前核对的厂商页面、文档及其跳转记录。只匹配列出的主机。原有文件内的业务拆分另见[细分目录](SPECIFIC.md)。

| 文件 | 精确主机 | 依据 | 范围 |
| --- | --- | --- | --- |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `www.apple.com` | [www.apple.com](https://www.apple.com/store) | Apple 官网，多个产品和商店共用。 |
| [Google/Cloud](Surge/Google/Cloud.list) | `docs.cloud.google.com` | [docs.cloud.google.com](https://docs.cloud.google.com/translate/docs/reference/rest) | Google Cloud 文档。 |
| [Google/Developers](Surge/Google/Developers.list) | `developers.google.com` | [developers.google.com](https://developers.google.com/identity/protocols/oauth2/web-server) | Google 开发者文档。 |
| [Google/Developers](Surge/Google/Developers.list) | `developers.google.cn` | [developers.google.cn](https://developers.google.cn/identity/protocols/oauth2/web-server?hl=zh-cn) | Google 开发者文档中国站。 |
| [Google/Search](Surge/Google/Search.list) | `support.google.com` | [support.google.com](https://support.google.com/a/answer/1279090?hl=en) | 多个 Google 产品共用的帮助中心。 |
| [Microsoft/Support](Surge/Microsoft/Support.list) | `learn.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/rest/api/resources/subscriptions/list) | Microsoft Learn 产品文档。 |
| [Microsoft/Support](Surge/Microsoft/Support.list) | `support.microsoft.com` | [support.microsoft.com](https://support.microsoft.com/en-us/office/pop-imap-and-smtp-settings-for-outlook-com-d088b986-291d-42b8-9564-9c414e2aa040) | 微软产品支持站点。 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `m365.cloud.microsoft` | [www.office.com](https://www.office.com) | Office 门户跳转目标，覆盖该主机的所有路径。 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `endpoints.office.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | Microsoft 365 服务端点清单接口。 |

## 第七阶段

本批按精确主机收录。每行按同一条核对链接分组。入口表示官网或服务页面本身，跳转表示页面的目标主机，引用表示页面链接、静态资源、脚本配置或公开服务文档列出的主机。少数入口以相关主管部门、母公司或合作方网页上的明确链接为依据。主机可解析不代表所有地区或客户端都能使用。

### 公共交通与用车

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [美铁 · Amtrak](Surge/Transit/Amtrak.list) | `www.amtrak.com`、`login.amtrak.com` | [www.amtrak.com](https://www.amtrak.com/) | 入口、引用 |
| [安飞士 · Avis](Surge/Transit/Avis.list) | `www.avis.com`、`images.avis.com` | [www.avis.com](https://www.avis.com/) | 入口、引用 |
| [湾区捷运 · BART](Surge/Transit/BART.list) | `www.bart.gov` | [www.bart.gov](https://www.bart.gov/) | 入口 |
| [北京公交 · BeijingBus](Surge/Transit/BeijingBus.list) | `www.bjbus.com` | [www.bjbus.com](https://www.bjbus.com/) | 入口 |
| [北京市交通委 · BeijingTransport](Surge/Transit/BeijingTransport.list) | `jtw.beijing.gov.cn`、`service.jtw.beijing.gov.cn` | [jtw.beijing.gov.cn](https://jtw.beijing.gov.cn/) | 入口、引用 |
| [京港地铁 · BJMTR](Surge/Transit/BJMTR.list) | `www.mtr.bj.cn` | [www.mtr.bj.cn](https://www.mtr.bj.cn/) | 入口 |
| [Bolt](Surge/Transit/Bolt.list) | `bolt.eu`、`assets.homepage.bolt.eu` | [bolt.eu](https://bolt.eu/) | 入口、引用 |
| [曹操出行 · Caocao](Surge/Transit/Caocao.list) | `www.caocaokeji.cn`、`www.caocao.com.cn`、`mobile.caocaokeji.cn`、`cdncc-frontend.caocaokeji.cn` | [www.caocaokeji.cn](https://www.caocaokeji.cn/) | 入口、跳转、引用 |
| [Citymapper](Surge/Transit/Citymapper.list) | `citymapper.com` | [citymapper.com](https://citymapper.com/) | 入口 |
| [德铁 · DeutscheBahn](Surge/Transit/DeutscheBahn.list) | `www.bahn.de`、`int.bahn.de`、`accounts.bahn.de`、`id.bahn.de` | [www.bahn.de](https://www.bahn.de/) | 入口、引用 |
| [一嗨租车 · EHi](Surge/Transit/EHi.list) | `www.1hai.cn`、`booking.1hai.cn`、`ehilogin.1hai.cn`、`m.1hai.cn`、`my.1hai.cn` | [www.1hai.cn](https://www.1hai.cn/) | 入口、引用 |
| [日本铁路订票 · EkiNet](Surge/Transit/EkiNet.list) | `www.eki-net.com` | [www.eki-net.com](https://www.eki-net.com/) | 入口 |
| [Enterprise](Surge/Transit/Enterprise.list) | `www.enterprise.com`、`enterpriseplus.enterprise.com`、`prd-west.webapi.enterprise.com` | [www.enterprise.com](https://www.enterprise.com/) | 入口、引用 |
| [Gojek](Surge/Transit/Gojek.list) | `www.gojek.com`、`cdn-site.gojek.com` | [www.gojek.com](https://www.gojek.com/) | 入口、引用 |
| [日本GO出租车 · GoTaxi](Surge/Transit/GoTaxi.list) | `go.goinc.jp`、`support.go.goinc.jp` | [go.goinc.jp](https://go.goinc.jp/) | 入口、引用 |
| [Grab](Surge/Transit/Grab.list) | `www.grab.com`、`assets.grab.com`、`grabmaps.grab.com`、`help.grab.com` | [www.grab.com](https://www.grab.com/) | 入口、引用 |
| [赫兹 · Hertz](Surge/Transit/Hertz.list) | `www.hertz.com` | [www.hertz.com](https://www.hertz.com/) | 入口 |
| [意大利Italo · Italo](Surge/Transit/Italo.list) | `www.italotreno.com`、`biglietti.italotreno.com` | [www.italotreno.com](https://www.italotreno.com/) | 入口、引用 |
| [日本铁路通票 · JapanRailPass](Surge/Transit/JapanRailPass.list) | `www.japanrailpass-reservation.net` | [www.japanrailpass-reservation.net](https://www.japanrailpass-reservation.net/) | 入口 |
| [JR 东海 · JRCentral](Surge/Transit/JRCentral.list) | `jr-central.co.jp`、`railway.jr-central.co.jp`、`traininfo.jr-central.co.jp` | [jr-central.co.jp](https://jr-central.co.jp/) | 入口、引用 |
| [JR 东日本 · JREast](Surge/Transit/JREast.list) | `www.jreast.co.jp`、`timetables.jreast.co.jp`、`traininfo.jreast.co.jp` | [www.jreast.co.jp](https://www.jreast.co.jp/) | 入口、引用 |
| [JR 西日本 · JRWest](Surge/Transit/JRWest.list) | `www.westjr.co.jp`、`trafficinfo.westjr.co.jp`、`delay.trafficinfo.westjr.co.jp` | [www.westjr.co.jp](https://www.westjr.co.jp/) | 入口、引用 |
| [香港九巴 · KMB](Surge/Transit/KMB.list) | `www.kmb.hk` | [www.kmb.hk](https://www.kmb.hk/) | 入口 |
| [香港九巴 · KMB](Surge/Transit/KMB.list) | `data.etabus.gov.hk` | [data.etabus.gov.hk](https://data.etabus.gov.hk/v1/transport/kmb/route/) | 香港政府公开的九巴路线数据 |
| [货拉拉 · Huolala](Surge/Transit/Huolala.list) | `www.huolala.cn`、`uappweb.huolala.cn`、`dappweb.huolala.cn`、`static.huolala.cn` | [www.huolala.cn](https://www.huolala.cn/) | 入口、引用 |
| [Lalamove](Surge/Transit/Lalamove.list) | `www.lalamove.com` | [www.lalamove.com](https://www.lalamove.com/) | 入口 |
| [Lyft](Surge/Transit/Lyft.list) | `www.lyft.com`、`cdn.lyft.com`、`help.lyft.com` | [www.lyft.com](https://www.lyft.com/) | 入口、引用 |
| [Lyft](Surge/Transit/Lyft.list) | `ride.lyft.com` | [ride.lyft.com](https://ride.lyft.com/) | 入口 |
| [澳门交通事务局 · MacauTransport](Surge/Transit/MacauTransport.list) | `www.dsat.gov.mo`、`appvics.dsat.gov.mo` | [www.dsat.gov.mo](https://www.dsat.gov.mo/) | 入口、引用 |
| [杭州地铁 · MetroHZ](Surge/Transit/MetroHZ.list) | `www.hzmetro.com` | [www.hzmetro.com](https://www.hzmetro.com/) | 入口 |
| [纽约大都会运输署 · MTA](Surge/Transit/MTA.list) | `www.mta.info`、`files.mta.info`、`new.mta.info` | [www.mta.info](https://www.mta.info/) | 入口、引用 |
| [港铁 · MTR](Surge/Transit/MTR.list) | `www.mtr.com.hk` | [www.mtr.com.hk](https://www.mtr.com.hk/) | 入口 |
| [港铁 · MTR](Surge/Transit/MTR.list) | `www.highspeed.mtr.com.hk`、`airport-express-ticket.mtr.com.hk` | [www.mtr.com.hk](https://www.mtr.com.hk/ch/customer/main/index.html) | 引用 |
| [英国国家铁路 · NationalRail](Surge/Transit/NationalRail.list) | `www.nationalrail.co.uk`、`jpservices.nationalrail.co.uk`、`stationpicker.nationalrail.co.uk` | [www.nationalrail.co.uk](https://www.nationalrail.co.uk/) | 入口、引用 |
| [荷兰铁路 · NS](Surge/Transit/NS.list) | `www.ns.nl` | [www.ns.nl](https://www.ns.nl/) | 入口 |
| [奥地利联邦铁路 · OeBB](Surge/Transit/OeBB.list) | `www.oebb.at`、`fahrplan.oebb.at`、`shop.oebbtickets.at` | [www.oebb.at](https://www.oebb.at/) | 入口、引用 |
| [巴黎公交 · RATP](Surge/Transit/RATP.list) | `www.ratp.fr`、`maratp.ratp.fr` | [www.ratp.fr](https://www.ratp.fr/) | 入口、引用 |
| [西班牙国家铁路 · Renfe](Surge/Transit/Renfe.list) | `www.renfe.com`、`venta.renfe.com`、`api.rsv.renfe.com` | [www.renfe.com](https://www.renfe.com/) | 入口、引用 |
| [上海市交通委 · ShanghaiTransport](Surge/Transit/ShanghaiTransport.list) | `jtw.sh.gov.cn`、`cx.jtw.sh.gov.cn` | [jtw.sh.gov.cn](https://jtw.sh.gov.cn/) | 入口、引用 |
| [神州租车 · Shenzhou](Surge/Transit/Shenzhou.list) | `www.zuche.com`、`cars.zuchecdn.com`、`s.zuchecdn.com` | [www.zuche.com](https://www.zuche.com/) | 入口、引用 |
| [新加坡SimplyGo · SimplyGo](Surge/Transit/SimplyGo.list) | `www.simplygo.com.sg`、`portal.simplygo.com.sg`、`concportal.simplygo.com.sg` | [www.simplygo.com.sg](https://www.simplygo.com.sg/) | 入口、引用 |
| [Sixt租车 · Sixt](Surge/Transit/Sixt.list) | `www.sixt.com`、`img.sixt.com` | [www.sixt.com](https://www.sixt.com/) | 入口、引用 |
| [新干线SmartEX · SmartEX](Surge/Transit/SmartEX.list) | `smart-ex.jp` | [smart-ex.jp](https://smart-ex.jp/en/) | 入口 |
| [新加坡SMRT · SMRT](Surge/Transit/SMRT.list) | `www.smrt.com.sg`、`journey.smrt.com.sg` | [www.smrt.com.sg](https://www.smrt.com.sg/) | 入口、引用 |
| [移动Suica · SuicaMobile](Surge/Transit/SuicaMobile.list) | `www.mobilesuica.com`、`msfaq.mobilesuica.com` | [www.jreast.co.jp](https://www.jreast.co.jp/mobilesuica/) | 引用 |
| [台北捷运 · TaipeiMetro](Surge/Transit/TaipeiMetro.list) | `www.metro.taipei`、`m.metro.taipei`、`web.metro.taipei`、`english.metro.taipei` | [www.metro.taipei](https://www.metro.taipei/) | 入口、引用 |
| [台湾铁路 · TaiwanRail](Surge/Transit/TaiwanRail.list) | `www.railway.gov.tw` | [www.railway.gov.tw](https://www.railway.gov.tw/) | 入口 |
| [伦敦交通局 · TfL](Surge/Transit/TfL.list) | `tfl.gov.uk`、`api.tfl.gov.uk`、`api-portal.tfl.gov.uk` | [api.tfl.gov.uk](https://api.tfl.gov.uk/) | 引用、入口、跳转 |
| [伦敦交通局 · TfL](Surge/Transit/TfL.list) | `oyster.tfl.gov.uk` | [oyster.tfl.gov.uk](https://oyster.tfl.gov.uk/) | 入口 |
| [台湾高铁 · THSR](Surge/Transit/THSR.list) | `www.thsrc.com.tw`、`irs.thsrc.com.tw`、`en.thsrc.com.tw`、`tgo.thsrc.com.tw` | [www.thsrc.com.tw](https://www.thsrc.com.tw/) | 入口、引用 |
| [东京地铁 · TokyoMetro](Surge/Transit/TokyoMetro.list) | `www.tokyometro.jp`、`ssl.tokyometro.jp` | [www.tokyometro.jp](https://www.tokyometro.jp/) | 入口、引用 |
| [Trainline](Surge/Transit/Trainline.list) | `www.thetrainline.com`、`api.thetrainline.com`、`support.thetrainline.com` | [www.thetrainline.com](https://www.thetrainline.com/) | 入口、引用 |
| [优步 · Uber](Surge/Transit/Uber.list) | `www.uber.com`、`auth.uber.com`、`help.uber.com`、`m.uber.com`、`riders.uber.com` | [www.ubereats.com](https://www.ubereats.com/) | Uber Eats 页面及账号配置引用，部分主机为多项业务共用 |
| [Zipcar](Surge/Transit/Zipcar.list) | `www.zipcar.com`、`my.zipcar.com`、`support.zipcar.com` | [www.zipcar.com](https://www.zipcar.com/) | 入口、引用 |

### 航空与航班

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [亚洲航空 · AirAsia](Surge/Airlines/AirAsia.list) | `www.airasia.com`、`static.airasia.com`、`support.airasia.com` | [www.airasia.com](https://www.airasia.com/) | 入口、引用 |
| [加拿大航空 · AirCanada](Surge/Airlines/AirCanada.list) | `www.aircanada.com` | [www.aircanada.com](https://www.aircanada.com/) | 入口 |
| [中国国航 · AirChina](Surge/Airlines/AirChina.list) | `www.airchina.com.cn`、`ffp.airchina.com.cn` | [www.shenzhenair.com](https://www.shenzhenair.com/) | 深圳航空官网链接 |
| [新西兰航空 · AirNewZealand](Surge/Airlines/AirNewZealand.list) | `www.airnewzealand.com`、`flightbookings.airnewzealand.com` | [www.airnewzealand.com](https://www.airnewzealand.com/) | 入口、引用 |
| [美国航空 · AmericanAir](Surge/Airlines/AmericanAir.list) | `www.aa.com`、`cdn.aa.com` | [www.aa.com](https://www.aa.com/) | 入口、引用 |
| [全日空 · ANA](Surge/Airlines/ANA.list) | `www.ana.co.jp`、`aswbe.ana.co.jp`、`search.ana.co.jp` | [www.ana.co.jp](https://www.ana.co.jp/) | 入口、引用 |
| [英国航空 · BritishAirways](Surge/Airlines/BritishAirways.list) | `www.britishairways.com` | [www.britishairways.com](https://www.britishairways.com/) | 入口 |
| [国泰航空 · Cathay](Surge/Airlines/Cathay.list) | `www.cathaypacific.com`、`api.cathaypacific.com`、`book.cathaypacific.com`、`flights.cathaypacific.com`、`assets.cathaypacific.com` | [www.cathaypacific.com](https://www.cathaypacific.com/) | 入口、引用 |
| [中华航空 · ChinaAirlines](Surge/Airlines/ChinaAirlines.list) | `www.china-airlines.com`、`flights.china-airlines.com`、`booking.china-airlines.com`、`bookingportal.china-airlines.com`、`members.china-airlines.com` | [www.china-airlines.com](https://www.china-airlines.com/) | 入口、引用 |
| [东方航空 · ChinaEastern](Surge/Airlines/ChinaEastern.list) | `www.ceair.com`、`sso.ceair.com`、`static.ceair.com` | [www.ceair.com](https://www.ceair.com/) | 入口、引用 |
| [南方航空 · ChinaSouthern](Surge/Airlines/ChinaSouthern.list) | `www.csair.com`、`m.csair.com` | [www.csair.com](https://www.csair.com/) | 入口、引用 |
| [达美航空 · Delta](Surge/Airlines/Delta.list) | `www.delta.com`、`signin.delta.com` | [www.delta.com](https://www.delta.com/) | 入口、引用 |
| [易捷航空 · EasyJet](Surge/Airlines/EasyJet.list) | `www.easyjet.com`、`identity.easyjet.com` | [www.easyjet.com](https://www.easyjet.com/) | 入口、引用 |
| [阿联酋航空 · Emirates](Surge/Airlines/Emirates.list) | `www.emirates.com`、`accounts.emirates.com`、`auth.emirates.com` | [www.emirates.com](https://www.emirates.com/) | 入口、引用 |
| [长荣航空 · EVA](Surge/Airlines/EVA.list) | `www.evaair.com`、`booking.evaair.com`、`flights.evaair.com`、`eservice.evaair.com` | [www.evaair.com](https://www.evaair.com/) | 入口、引用 |
| [FlightAware](Surge/Airlines/FlightAware.list) | `www.flightaware.com`、`login.flightaware.com` | [www.flightaware.com](https://www.flightaware.com/) | 入口、引用 |
| [Flightradar24](Surge/Airlines/Flightradar24.list) | `www.flightradar24.com`、`my.flightradar24.com`、`images.flightradar24.com` | [www.flightradar24.com](https://www.flightradar24.com/) | 入口、引用 |
| [海南航空 · HainanAir](Surge/Airlines/HainanAir.list) | `www.hnair.com`、`m.hnair.com`、`ffp.hnair.com`、`search.hnair.com`、`www.hainanairlines.com` | [www.hnair.com](https://www.hnair.com/) | 入口、引用 |
| [香港航空 · HongKongAirlines](Surge/Airlines/HongKongAirlines.list) | `www.hongkongairlines.com` | [www.hnair.com](https://www.hnair.com/) | 引用 |
| [日本航空 · JAL](Surge/Airlines/JAL.list) | `www.jal.co.jp`、`booking.jal.co.jp`、`book-i.jal.co.jp` | [www.jal.co.jp](https://www.jal.co.jp/) | 入口、引用 |
| [汉莎航空 · Lufthansa](Surge/Airlines/Lufthansa.list) | `www.lufthansa.com`、`api.travelid.lufthansa.com` | [www.lufthansa.com](https://www.lufthansa.com/) | 入口、引用 |
| [乐桃航空 · Peach](Surge/Airlines/Peach.list) | `www.flypeach.com`、`booking.flypeach.com`、`manage.flypeach.com`、`myaccount.flypeach.com` | [www.flypeach.com](https://www.flypeach.com/) | 入口、引用 |
| [瑞安航空 · Ryanair](Surge/Airlines/Ryanair.list) | `www.ryanair.com`、`assets.ryanair.com` | [www.ryanair.com](https://www.ryanair.com/) | 入口、引用 |
| [酷航 · Scoot](Surge/Airlines/Scoot.list) | `www.flyscoot.com`、`cdn.flyscoot.com` | [www.flyscoot.com](https://www.flyscoot.com/) | 入口、引用 |
| [深圳航空 · ShenzhenAir](Surge/Airlines/ShenzhenAir.list) | `www.shenzhenair.com`、`m.shenzhenair.com`、`global.shenzhenair.com` | [www.shenzhenair.com](https://www.shenzhenair.com/) | 入口、引用 |
| [四川航空 · SichuanAir](Surge/Airlines/SichuanAir.list) | `www.sichuanair.com`、`flights.sichuanair.com`、`m.sichuanair.com`、`vip.sichuanair.com` | [www.sichuanair.com](https://www.sichuanair.com/) | 入口、引用 |
| [新加坡航空 · SingaporeAir](Surge/Airlines/SingaporeAir.list) | `www.singaporeair.com`、`assets.singaporeair.com` | [www.singaporeair.com](https://www.singaporeair.com/) | 入口、引用 |
| [西南航空 · Southwest](Surge/Airlines/Southwest.list) | `www.southwest.com`、`mobile.southwest.com` | [www.southwest.com](https://www.southwest.com/) | 入口、引用 |
| [春秋航空 · SpringAir](Surge/Airlines/SpringAir.list) | `www.ch.com`、`flights.ch.com`、`account.ch.com`、`passport.ch.com`、`ajax.springairlines.com` | [www.ch.com](https://www.ch.com/) | 入口、引用 |
| [土耳其航空 · TurkishAirlines](Surge/Airlines/TurkishAirlines.list) | `www.turkishairlines.com` | [www.turkishairlines.com](https://www.turkishairlines.com/) | 入口 |
| [航旅纵横 · Umetrip](Surge/Airlines/Umetrip.list) | `www.umetrip.com` | [www.umetrip.com](https://www.umetrip.com/) | 入口 |
| [航旅纵横 · Umetrip](Surge/Airlines/Umetrip.list) | `www.umetrip.com.cn` | [www.umetrip.com.cn](https://www.umetrip.com.cn/) | 入口 |
| [美联航 · United](Surge/Airlines/United.list) | `www.united.com` | [www.united.com](https://www.united.com/) | 入口 |
| [飞常准 · VariFlight](Surge/Airlines/VariFlight.list) | `www.variflight.com` | [www.variflight.com](https://www.variflight.com/) | 入口 |
| [厦门航空 · XiamenAir](Surge/Airlines/XiamenAir.list) | `www.xiamenair.com`、`flights.xiamenair.com`、`ffp.xiamenair.com`、`int-h5.xiamenair.com` | [www.xiamenair.com](https://www.xiamenair.com/) | 入口、引用 |
| [Zipair](Surge/Airlines/Zipair.list) | `www.zipair.net`、`flights.zipair.net`、`images.zipair.net` | [www.zipair.net](https://www.zipair.net/) | 入口、引用 |

### 旅行与住宿

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [雅高 · Accor](Surge/Travel/Accor.list) | `all.accor.com` | [all.accor.com](https://all.accor.com/) | 入口 |
| [Agoda](Surge/Travel/Agoda.list) | `www.agoda.com`、`my.agoda.com`、`pix6.agoda.net` | [www.agoda.com](https://www.agoda.com/) | 入口、引用 |
| [爱彼迎 · Airbnb](Surge/Travel/Airbnb.list) | `www.airbnb.com`、`a0.muscache.com` | [www.airbnb.com](https://www.airbnb.com/) | 入口、引用 |
| [爱彼迎中国 · AirbnbCN](Surge/Travel/AirbnbCN.list) | `www.airbnb.cn` | [www.airbnb.cn](https://www.airbnb.cn/) | 入口 |
| [Booking.com · Booking](Surge/Travel/Booking.list) | `www.booking.com`、`account.booking.com`、`secure.booking.com` | [www.booking.com](https://www.booking.com/) | 入口、引用 |
| [Expedia](Surge/Travel/Expedia.list) | `www.expedia.com` | [www.expedia.com](https://www.expedia.com/) | 入口 |
| [飞猪 · Fliggy](Surge/Travel/Fliggy.list) | `www.fliggy.com`、`m.fliggy.com`、`hotel.fliggy.com`、`jipiao.fliggy.com`、`ijipiao.fliggy.com` | [www.fliggy.com](https://www.fliggy.com/) | 官网与订单页面配置 |
| [希尔顿 · Hilton](Surge/Travel/Hilton.list) | `www.hilton.com`、`cms.hilton.com` | [www.hilton.com](https://www.hilton.com/) | 入口、引用 |
| [希尔顿中国 · HiltonCN](Surge/Travel/HiltonCN.list) | `www.hilton.com.cn`、`image.hilton.com.cn`、`imgp.hilton.com.cn` | [www.hilton.com.cn](https://www.hilton.com.cn/) | 入口、引用 |
| [首旅如家 · HomeInn](Surge/Travel/HomeInn.list) | `www.bthhotels.com`、`login2.bthhotels.com`、`webimgs.bthhotels.com` | [www.bthhotels.com](https://www.bthhotels.com/) | 入口、引用 |
| [Hostelworld](Surge/Travel/Hostelworld.list) | `www.hostelworld.com`、`api.hostelworld.com` | [www.hostelworld.com](https://www.hostelworld.com/) | 入口、引用 |
| [Hotels.com · Hotels](Surge/Travel/Hotels.list) | `www.hotels.com`、`zh.hotels.com` | [www.hotels.com](https://www.hotels.com/) | 入口、引用 |
| [Hotels.com 中国 · HotelsCN](Surge/Travel/HotelsCN.list) | `www.hotels.cn` | [www.hotels.cn](https://www.hotels.cn/) | 入口 |
| [华住 · HWorld](Surge/Travel/HWorld.list) | `www.hworld.com`、`m.hworld.com`、`signin.hworld.com`、`hweb-personalcenter.hworld.com` | [www.hworld.com](https://www.hworld.com/) | 入口、引用 |
| [华住 · HWorld](Surge/Travel/HWorld.list) | `www.huazhu.com` | [www.huazhu.com](https://www.huazhu.com/) | 入口 |
| [凯悦 · Hyatt](Surge/Travel/Hyatt.list) | `www.hyatt.com`、`world.hyatt.com`、`assets.hyatt.com` | [www.hyatt.com](https://www.hyatt.com/) | 入口、引用 |
| [锦江 · JinJiang](Surge/Travel/JinJiang.list) | `www.jinjianghotels.com` | [www.jinjianghotels.com](https://www.jinjianghotels.com/) | 入口 |
| [KKday](Surge/Travel/KKday.list) | `www.kkday.com`、`m.kkday.com`、`image.kkday.com`、`cdn.kkday.com` | [www.kkday.com](https://www.kkday.com/) | 入口、引用 |
| [客路 · Klook](Surge/Travel/Klook.list) | `www.klook.com`、`cdn.klook.com`、`res.klook.com` | [www.klook.com](https://www.klook.com/) | 入口、引用 |
| [马蜂窝 · Mafengwo](Surge/Travel/Mafengwo.list) | `m.mafengwo.cn` | [m.mafengwo.cn](https://m.mafengwo.cn/) | 入口 |
| [万豪 · Marriott](Surge/Travel/Marriott.list) | `www.marriott.com`、`cache.marriott.com`、`homes-and-villas.marriott.com` | [www.marriott.com](https://www.marriott.com/) | 入口、引用 |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `www.qunar.com`、`common.qunarzz.com`、`source.qunarzz.com` | [www.qunar.com](https://www.qunar.com/) | 入口、引用 |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `touch.qunar.com` | [touch.qunar.com](https://touch.qunar.com/) | 入口 |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `flight.qunar.com` | [flight.qunar.com](https://flight.qunar.com/) | 入口 |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `train.qunar.com` | [train.qunar.com](https://train.qunar.com/) | 入口 |
| [乐天旅行 · RakutenTravel](Surge/Travel/RakutenTravel.list) | `travel.rakuten.co.jp`、`search.travel.rakuten.co.jp`、`bus.travel.rakuten.co.jp`、`cars.travel.rakuten.co.jp`、`mypage.travel.rakuten.co.jp`、`img.travel.rakuten.co.jp` | [travel.rakuten.co.jp](https://travel.rakuten.co.jp/) | 入口、引用 |
| [乐天旅行 · RakutenTravel](Surge/Travel/RakutenTravel.list) | `travel.rakuten.com`、`api.travel.rakuten.com` | [travel.rakuten.com](https://travel.rakuten.com/) | 入口、引用 |
| [天巡 · Skyscanner](Surge/Travel/Skyscanner.list) | `www.skyscanner.net` | [www.skyscanner.net](https://www.skyscanner.net/) | 入口 |
| [天巡 · Skyscanner](Surge/Travel/Skyscanner.list) | `www.skyscanner.com` | [www.skyscanner.com](https://www.skyscanner.com/) | 入口 |
| [同程旅行 · Tongcheng](Surge/Travel/Tongcheng.list) | `www.ly.com`、`ghotel.ly.com`、`bus.ly.com`、`flights.ly.com`、`ship.ly.com`、`m.ly.com`、`passport.ly.com` | [www.ly.com](https://www.ly.com/) | 入口、引用 |
| [Traveloka](Surge/Travel/Traveloka.list) | `www.traveloka.com`、`api-web.traveloka.com`、`img.cnt.traveloka.com` | [www.traveloka.com](https://www.traveloka.com/) | 入口、引用 |
| [Trip.com · TripCom](Surge/Travel/TripCom.list) | `www.trip.com`、`hk.trip.com`、`pages.trip.com` | [www.trip.com](https://www.trip.com/hotels/) | 入口、引用 |
| [途家 · Tujia](Surge/Travel/Tujia.list) | `www.tujia.com`、`m.tujia.com`、`booking.tujia.com`、`order.tujia.com`、`passport.tujia.com`、`api.tujia.com` | [www.tujia.com](https://www.tujia.com/) | 入口、引用 |

### 餐饮与外卖

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [Bolt 外卖 · BoltFood](Surge/Food/BoltFood.list) | `food.bolt.eu` | [food.bolt.eu](https://food.bolt.eu/) | 入口 |
| [Deliveroo](Surge/Food/Deliveroo.list) | `deliveroo.co.uk` | [deliveroo.co.uk](https://deliveroo.co.uk/) | 入口 |
| [叮咚买菜 · Dingdong](Surge/Food/Dingdong.list) | `www.100.me` | [www.100.me](https://www.100.me/) | 入口 |
| [达美乐 · Dominos](Surge/Food/Dominos.list) | `www.dominos.com`、`order.dominos.com` | [www.dominos.com](https://www.dominos.com/) | 入口、引用 |
| [DoorDash](Surge/Food/DoorDash.list) | `www.doordash.com`、`cdn.doordash.com`、`identity.doordash.com`、`help.doordash.com` | [www.doordash.com](https://www.doordash.com/) | 入口、引用 |
| [全家中国 · FamilyMart](Surge/Food/FamilyMart.list) | `www.familymart.com.cn` | [www.familymart.com.cn](https://www.familymart.com.cn/) | 入口 |
| [Foodpanda](Surge/Food/Foodpanda.list) | `www.foodpanda.com`、`www.foodpanda.com.tw`、`www.foodpanda.hk`、`www.foodpanda.sg`、`www.foodpanda.my` | [www.foodpanda.com](https://www.foodpanda.com/) | 入口、引用 |
| [Grab 外卖 · GrabFood](Surge/Food/GrabFood.list) | `food.grab.com` | [food.grab.com](https://food.grab.com/) | 入口 |
| [Grubhub](Surge/Food/Grubhub.list) | `www.grubhub.com`、`assets.grubhub.com`、`media-cdn.grubhub.com` | [www.grubhub.com](https://www.grubhub.com/) | 入口、引用 |
| [海底捞 · Haidilao](Surge/Food/Haidilao.list) | `www.haidilao.com` | [www.haidilao.com](https://www.haidilao.com/) | 入口 |
| [盒马 · Hema](Surge/Food/Hema.list) | `www.freshippo.com` | [www.freshippo.com](https://www.freshippo.com/) | 入口 |
| [喜茶 · HeyTea](Surge/Food/HeyTea.list) | `www.heytea.com`、`www-cos-cdn.heytea.com` | [www.heytea.com](https://www.heytea.com/) | 入口、引用 |
| [JustEat](Surge/Food/JustEat.list) | `www.just-eat.co.uk` | [www.just-eat.co.uk](https://www.just-eat.co.uk/) | 入口 |
| [肯德基中国 · KFCChina](Surge/Food/KFCChina.list) | `www.kfc.com.cn` | [www.kfc.com.cn](https://www.kfc.com.cn/) | 入口 |
| [瑞幸咖啡 · Luckin](Surge/Food/Luckin.list) | `www.lkcoffee.com` | [www.lkcoffee.com](https://www.lkcoffee.com/) | 入口 |
| [麦当劳 · McDonalds](Surge/Food/McDonalds.list) | `www.mcdonalds.com` | [www.mcdonalds.com](https://www.mcdonalds.com/) | 入口 |
| [麦当劳中国 · McDonaldsChina](Surge/Food/McDonaldsChina.list) | `www.mcdonalds.com.cn` | [www.mcdonalds.com.cn](https://www.mcdonalds.com.cn/) | 入口 |
| [OpenTable](Surge/Food/OpenTable.list) | `www.opentable.com`、`www.opentable.co.uk`、`www.opentable.ca` | [www.opentable.com](https://www.opentable.com/) | 入口、引用 |
| [必胜客中国 · PizzaHutChina](Surge/Food/PizzaHutChina.list) | `www.pizzahut.com.cn` | [www.pizzahut.com.cn](https://www.pizzahut.com.cn/) | 入口 |
| [星巴克 · Starbucks](Surge/Food/Starbucks.list) | `www.starbucks.com`、`cloudassets.starbucks.com` | [www.starbucks.com](https://www.starbucks.com/) | 入口、引用 |
| [星巴克中国 · StarbucksChina](Surge/Food/StarbucksChina.list) | `www.starbucks.com.cn`、`auth.starbucks.com.cn`、`order.starbucks.com.cn`、`cards.starbucks.com.cn`、`profile.starbucks.com.cn` | [www.starbucks.com.cn](https://www.starbucks.com.cn/) | 入口、引用 |
| [赛百味 · Subway](Surge/Food/Subway.list) | `www.subway.com` | [www.subway.com](https://www.subway.com/) | 入口 |
| [食べログ · Tabelog](Surge/Food/Tabelog.list) | `tabelog.com`、`s.tabelog.com`、`yoyaku.tabelog.com` | [tabelog.com](https://tabelog.com/) | 入口、引用 |
| [TimHortons](Surge/Food/TimHortons.list) | `www.timhortons.com` | [www.timhortons.com](https://www.timhortons.com/) | 入口 |
| [UberEats](Surge/Food/UberEats.list) | `www.ubereats.com`、`eats.uber.com`、`merchants.ubereats.com` | [www.ubereats.com](https://www.ubereats.com/) | 入口、引用 |

### 快递与物流

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [澳大利亚邮政 · AustraliaPost](Surge/Logistics/AustraliaPost.list) | `auspost.com.au`、`digitalapi.auspost.com.au` | [auspost.com.au](https://auspost.com.au/) | 入口、引用 |
| [加拿大邮政 · CanadaPost](Surge/Logistics/CanadaPost.list) | `www.canadapost-postescanada.ca`、`sso-osu.canadapost-postescanada.ca` | [www.canadapost-postescanada.ca](https://www.canadapost-postescanada.ca/) | 入口、引用 |
| [中国邮政 · ChinaPost](Surge/Logistics/ChinaPost.list) | `www.chinapost.com.cn` | [www.chinapost.com.cn](https://www.chinapost.com.cn/) | 入口 |
| [中华邮政 · ChunghwaPost](Surge/Logistics/ChunghwaPost.list) | `www.post.gov.tw`、`ezpost.post.gov.tw`、`postserv.post.gov.tw` | [www.post.gov.tw](https://www.post.gov.tw/) | 入口、引用 |
| [德邦快递 · Deppon](Surge/Logistics/Deppon.list) | `www.deppon.com` | [www.deppon.com](https://www.deppon.com/) | 入口 |
| [DHL](Surge/Logistics/DHL.list) | `www.dhl.com` | [www.dhl.com](https://www.dhl.com/) | 入口 |
| [DHL](Surge/Logistics/DHL.list) | `mydhl.express.dhl` | [mydhl.express.dhl](https://mydhl.express.dhl/) | 入口 |
| [DPD](Surge/Logistics/DPD.list) | `www.dpd.com` | [www.dpd.com](https://www.dpd.com/) | 入口 |
| [邮政速递 · EMS](Surge/Logistics/EMS.list) | `www.ems.com.cn` | [www.chinapost.com.cn](https://www.chinapost.com.cn/) | 引用 |
| [FedEx](Surge/Logistics/FedEx.list) | `www.fedex.com`、`local.fedex.com` | [www.fedex.com](https://www.fedex.com/en-us/tracking.html) | 入口、引用 |
| [日本邮便 · JapanPost](Surge/Logistics/JapanPost.list) | `www.post.japanpost.jp` | [www.post.japanpost.jp](https://www.post.japanpost.jp/) | 入口 |
| [日本邮便 · JapanPost](Surge/Logistics/JapanPost.list) | `trackings.post.japanpost.jp` | [trackings.post.japanpost.jp](https://trackings.post.japanpost.jp/services/srv/search/input) | 入口 |
| [京东物流 · JDL](Surge/Logistics/JDL.list) | `www.jdl.com`、`api.jdl.com` | [www.jdl.com](https://www.jdl.com/) | 入口、引用 |
| [极兔速递 · JNT](Surge/Logistics/JNT.list) | `www.jtexpress.com` | [www.jtexpress.com](https://www.jtexpress.com/) | 入口 |
| [极兔速递 · JNT](Surge/Logistics/JNT.list) | `www.jtexpress.cn`、`hk.jtexpress.com` | [www.jtexpress.cn](https://www.jtexpress.cn/) | 入口、引用 |
| [韩国邮政 · KoreaPost](Surge/Logistics/KoreaPost.list) | `www.epost.go.kr` | [www.epost.go.kr](https://www.epost.go.kr/) | 入口 |
| [快递100 · Kuaidi100](Surge/Logistics/Kuaidi100.list) | `www.kuaidi100.com`、`m.kuaidi100.com`、`api.kuaidi100.com`、`sso.kuaidi100.com` | [www.kuaidi100.com](https://www.kuaidi100.com/) | 入口、引用 |
| [法国邮政 · LaPoste](Surge/Logistics/LaPoste.list) | `www.laposte.fr`、`moncompte.laposte.fr`、`localiser.laposte.fr` | [www.laposte.fr](https://www.laposte.fr/) | 入口、引用 |
| [皇家邮政 · RoyalMail](Surge/Logistics/RoyalMail.list) | `www.royalmail.com`、`send.royalmail.com`、`parcel.royalmail.com` | [www.royalmail.com](https://www.royalmail.com/) | 入口、引用 |
| [佐川急便 · Sagawa](Surge/Logistics/Sagawa.list) | `www.sagawa-exp.co.jp`、`k2k.sagawa-exp.co.jp`、`search.sagawa-exp.co.jp` | [www.sagawa-exp.co.jp](https://www.sagawa-exp.co.jp/) | 入口、引用 |
| [顺丰香港 · SFHK](Surge/Logistics/SFHK.list) | `htm.sf-express.com`、`hk.sf-express.com` | [htm.sf-express.com](https://htm.sf-express.com/hk/tc/dynamic_function/waybill/) | 入口、引用 |
| [顺丰国际 · SFInternational](Surge/Logistics/SFInternational.list) | `www.sf-international.com` | [www.sf-international.com](https://www.sf-international.com/) | 入口 |
| [新加坡邮政 · SingPost](Surge/Logistics/SingPost.list) | `www.singpost.com` | [www.singpost.com](https://www.singpost.com/) | 入口 |
| [申通快递 · STO](Surge/Logistics/STO.list) | `www.sto.cn` | [www.sto.cn](https://www.sto.cn/) | 入口 |
| [17TRACK · Tracking17](Surge/Logistics/Tracking17.list) | `www.17track.net`、`m.17track.net`、`static.17track.net`、`res.17track.net` | [www.17track.net](https://www.17track.net/) | 入口、引用 |
| [17TRACK · Tracking17](Surge/Logistics/Tracking17.list) | `t.17track.net` | [t.17track.net](https://t.17track.net/) | 入口 |
| [UPS](Surge/Logistics/UPS.list) | `www.ups.com`、`assets.ups.com`、`webapis.ups.com` | [developer.ups.com](https://developer.ups.com/api/reference?loc=en_US) | 引用 |
| [美国邮政 · USPS](Surge/Logistics/USPS.list) | `www.usps.com`、`tools.usps.com`、`postcalc.usps.com`、`reg.usps.com`、`informeddelivery.usps.com` | [www.usps.com](https://www.usps.com/) | 入口、引用 |
| [雅玛多 · Yamato](Surge/Logistics/Yamato.list) | `www.kuronekoyamato.co.jp`、`cmypage.kuronekoyamato.co.jp` | [www.kuronekoyamato.co.jp](https://www.kuronekoyamato.co.jp/) | 入口、引用 |
| [雅玛多 · Yamato](Surge/Logistics/Yamato.list) | `toi.kuronekoyamato.co.jp` | [toi.kuronekoyamato.co.jp](https://toi.kuronekoyamato.co.jp/cgi-bin/tneko) | 入口 |
| [圆通速递 · YTO](Surge/Logistics/YTO.list) | `www.yto.net.cn`、`mec.yto.net.cn`、`ec-rs-cdn.yto56.com.cn` | [www.yto.net.cn](https://www.yto.net.cn/) | 入口、引用 |
| [韵达快递 · Yunda](Surge/Logistics/Yunda.list) | `www.yundaex.com`、`web.yundaex.com` | [www.yundaex.com](https://www.yundaex.com/) | 入口、引用 |
| [中通快递 · ZTO](Surge/Logistics/ZTO.list) | `www.zto.com`、`my.zto.com`、`mapi.zto.com`、`mtoc.zto.com`、`fscdn.zto.com` | [www.zto.com](https://www.zto.com/) | 入口、引用 |

### 政务与公共服务

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [首都之窗 · BeijingGov](Surge/PublicService/BeijingGov.list) | `www.beijing.gov.cn`、`banshi.beijing.gov.cn`、`zhengce.beijing.gov.cn` | [www.beijing.gov.cn](https://www.beijing.gov.cn/) | 入口、引用 |
| [中国气象局 · CMA](Surge/PublicService/CMA.list) | `www.cma.gov.cn`、`data.cma.cn`、`zwfw.cma.gov.cn` | [www.cma.gov.cn](https://www.cma.gov.cn/) | 入口、引用 |
| [台湾气象署 · CWA](Surge/PublicService/CWA.list) | `www.cwa.gov.tw` | [www.cwa.gov.tw](https://www.cwa.gov.tw/) | 入口 |
| [台湾气象署 · CWA](Surge/PublicService/CWA.list) | `opendata.cwa.gov.tw` | [opendata.cwa.gov.tw](https://opendata.cwa.gov.tw/) | 入口 |
| [澳大利亚 myGov · GovAU](Surge/PublicService/GovAU.list) | `www.australia.gov.au`、`my.gov.au`、`login.my.gov.au`、`apigw.my.gov.au` | [www.australia.gov.au](https://www.australia.gov.au/) | 入口、跳转、引用 |
| [加拿大政府 · GovCA](Surge/PublicService/GovCA.list) | `www.canada.ca` | [www.canada.ca](https://www.canada.ca/) | 入口 |
| [中国政府网 · GovCN](Surge/PublicService/GovCN.list) | `www.gov.cn`、`sousuo.www.gov.cn`、`liuyan.www.gov.cn`、`user.www.gov.cn` | [www.gov.cn](https://www.gov.cn/) | 入口、引用 |
| [国家政务服务平台 · GovernmentServices](Surge/PublicService/GovernmentServices.list) | `gjzwfw.www.gov.cn`、`app.gjzwfw.gov.cn`、`www.gjzwfw.gov.cn` | [gjzwfw.www.gov.cn](https://gjzwfw.www.gov.cn/) | 入口、引用 |
| [国家政务服务平台 · GovernmentServices](Surge/PublicService/GovernmentServices.list) | `login.gjzwfw.gov.cn` | [www.12333.gov.cn](https://www.12333.gov.cn/) | 引用 |
| [香港政府一站通 · GovHK](Surge/PublicService/GovHK.list) | `www.gov.hk` | [www.gov.hk](https://www.gov.hk/) | 入口 |
| [澳门政府入口 · GovMO](Surge/PublicService/GovMO.list) | `www.gov.mo`、`app.gov.mo`、`data.gov.mo` | [www.gov.mo](https://www.gov.mo/) | 入口、引用 |
| [新加坡政府 · GovSG](Surge/PublicService/GovSG.list) | `www.gov.sg` | [www.gov.sg](https://www.gov.sg/) | 入口 |
| [我的E政府 · GovTW](Surge/PublicService/GovTW.list) | `www.gov.tw`、`api.www.gov.tw` | [www.gov.tw](https://www.gov.tw/) | 入口、引用 |
| [英国政府 · GovUK](Surge/PublicService/GovUK.list) | `www.gov.uk` | [www.gov.uk](https://www.gov.uk/) | 入口 |
| [美国政府 · GovUS](Surge/PublicService/GovUS.list) | `www.usa.gov`、`search.usa.gov` | [www.usa.gov](https://www.usa.gov/) | 入口、引用 |
| [广东政务服务网 · GuangdongGov](Surge/PublicService/GuangdongGov.list) | `www.gdzwfw.gov.cn`、`apps.gdzwfw.gov.cn`、`static.gdzwfw.gov.cn` | [www.gdzwfw.gov.cn](https://www.gdzwfw.gov.cn/portal/index) | 入口、引用 |
| [国家医疗保障局 · HealthcareCN](Surge/PublicService/HealthcareCN.list) | `www.nhsa.gov.cn`、`fuwu.nhsa.gov.cn`、`code.nhsa.gov.cn` | [www.nhsa.gov.cn](https://www.nhsa.gov.cn/) | 入口、引用 |
| [新加坡HealthHub · HealthHubSG](Surge/PublicService/HealthHubSG.list) | `www.healthhub.sg`、`eservices.healthhub.sg` | [www.healthhub.sg](https://www.healthhub.sg/) | 入口、引用 |
| [香港天文台 · HKO](Surge/PublicService/HKO.list) | `www.hko.gov.hk` | [www.hko.gov.hk](https://www.hko.gov.hk/) | 入口 |
| [香港天文台 · HKO](Surge/PublicService/HKO.list) | `data.weather.gov.hk` | [www.hko.gov.hk](https://www.hko.gov.hk/en/abouthko/opendata_intro.htm) | 引用 |
| [智方便 · IAMSmart](Surge/PublicService/IAMSmart.list) | `www.iamsmart.gov.hk` | [www.iamsmart.gov.hk](https://www.iamsmart.gov.hk/) | 入口 |
| [国家移民管理局 · ImmigrationCN](Surge/PublicService/ImmigrationCN.list) | `www.nia.gov.cn` | [www.nia.gov.cn](https://www.nia.gov.cn/) | 入口 |
| [国家移民管理局 · ImmigrationCN](Surge/PublicService/ImmigrationCN.list) | `s.nia.gov.cn` | [s.nia.gov.cn](https://s.nia.gov.cn/) | 入口 |
| [增值税发票查验 · InvoiceCheck](Surge/PublicService/InvoiceCheck.list) | `inv-veri.chinatax.gov.cn` | [inv-veri.chinatax.gov.cn](https://inv-veri.chinatax.gov.cn/) | 入口 |
| [江苏政务服务 · JiangsuGov](Surge/PublicService/JiangsuGov.list) | `www.jszwfw.gov.cn`、`12345.jszwfw.gov.cn` | [www.jszwfw.gov.cn](https://www.jszwfw.gov.cn/) | 入口、引用 |
| [日本气象厅 · JMA](Surge/PublicService/JMA.list) | `www.jma.go.jp`、`www.data.jma.go.jp` | [www.jma.go.jp](https://www.jma.go.jp/) | 入口、引用 |
| [中国法律服务网 · LegalAid](Surge/PublicService/LegalAid.list) | `www.12348.gov.cn` | [www.12348.gov.cn](https://www.12348.gov.cn/) | 入口 |
| [新加坡LifeSG · LifeSG](Surge/PublicService/LifeSG.list) | `www.life.gov.sg` | [www.life.gov.sg](https://www.life.gov.sg/) | 入口 |
| [澳大利亚气象局 · MeteorologyAU](Surge/PublicService/MeteorologyAU.list) | `www.bom.gov.au`、`api.bom.gov.au` | [www.bom.gov.au](https://www.bom.gov.au/) | 入口、引用 |
| [英国国家医疗服务 · NHS](Surge/PublicService/NHS.list) | `www.nhs.uk`、`111.nhs.uk`、`www.nhsapp.service.nhs.uk` | [www.nhs.uk](https://www.nhs.uk/) | 入口、引用 |
| [中央气象台 · NMC](Surge/PublicService/NMC.list) | `www.nmc.cn` | [www.nmc.cn](https://www.nmc.cn/) | 入口 |
| [上海一网通办 · ShanghaiGov](Surge/PublicService/ShanghaiGov.list) | `www.shanghai.gov.cn` | [www.shanghai.gov.cn](https://www.shanghai.gov.cn/) | 入口 |
| [上海一网通办 · ShanghaiGov](Surge/PublicService/ShanghaiGov.list) | `zwdt.sh.gov.cn` | [zwdt.sh.gov.cn](https://zwdt.sh.gov.cn/) | 入口 |
| [新加坡 Singpass · Singpass](Surge/PublicService/Singpass.list) | `www.singpass.gov.sg`、`app.singpass.gov.sg`、`portal.singpass.gov.sg` | [www.singpass.gov.sg](https://www.singpass.gov.sg/) | 入口、引用 |
| [国家社会保险公共服务平台 · SocialInsurance](Surge/PublicService/SocialInsurance.list) | `si.12333.gov.cn` | [si.12333.gov.cn](https://si.12333.gov.cn/) | 入口 |
| [国家社会保险公共服务平台 · SocialInsurance](Surge/PublicService/SocialInsurance.list) | `www.12333.gov.cn` | [www.12333.gov.cn](https://www.12333.gov.cn/) | 入口 |
| [国家电网 95598 · StateGrid](Surge/PublicService/StateGrid.list) | `www.95598.cn` | [www.95598.cn](https://www.95598.cn/) | 入口 |
| [国家税务总局 · TaxCN](Surge/PublicService/TaxCN.list) | `www.chinatax.gov.cn`、`etax.chinatax.gov.cn`、`12366.chinatax.gov.cn`、`fgk.chinatax.gov.cn` | [www.chinatax.gov.cn](https://www.chinatax.gov.cn/) | 入口、引用 |
| [北京交管服务 · Traffic12123](Surge/PublicService/Traffic12123.list) | `bj.122.gov.cn` | [www.beijing.gov.cn](https://www.beijing.gov.cn/) | 北京市政府车辆违法查询链接 |
| [中国天气网 · WeatherChina](Surge/PublicService/WeatherChina.list) | `www.weather.com.cn`、`typhoon.weather.com.cn`、`i.weather.com.cn` | [www.weather.com.cn](https://www.weather.com.cn/) | 入口、引用 |
| [新加坡气象署 · WeatherSG](Surge/PublicService/WeatherSG.list) | `www.weather.gov.sg` | [www.weather.gov.sg](https://www.weather.gov.sg/) | 入口 |
| [美国天气预报 · WeatherUS](Surge/PublicService/WeatherUS.list) | `forecast.weather.gov` | [www.noaa.gov](https://www.noaa.gov/) | 美国海洋和大气管理局官网链接 |

## 第八阶段

本阶段新增精确主机。各项可选细分的依据另列在[细分目录](SPECIFIC.md)。

### 游戏

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [糖豆人 · FallGuys](Surge/Game/FallGuys.list) | `www.fallguys.com` | [www.fallguys.com](https://www.fallguys.com/) |
| [堡垒之夜 · Fortnite](Surge/Game/Fortnite.list) | `www.fortnite.com`、`watch.fortnite.com` | [www.fortnite.com](https://www.fortnite.com/download) |
| [我的世界中国版 · MinecraftCN](Surge/Game/MinecraftCN.list) | `mc.163.com`、`mc.res.netease.com` | [mc.163.com](https://mc.163.com/) |
| [osu! · Osu](Surge/Game/Osu.list) | `osu.ppy.sh` | [osu.ppy.sh](https://osu.ppy.sh/home/download) |
| [绝地求生手游 · PUBGMobile](Surge/Game/PUBGMobile.list) | `www.pubgmobile.com` | [www.pubgmobile.com](https://www.pubgmobile.com/) |
| [火箭联盟 · RocketLeague](Surge/Game/RocketLeague.list) | `www.rocketleague.com` | [www.rocketleague.com](https://www.rocketleague.com/) |
| [蒸汽平台 · SteamChina](Surge/Game/SteamChina.list) | `store.steamchina.com`、`login.steamchina.com`、`api.steamchina.com`、`checkout.steamchina.com`、`my.steamchina.com` | [store.steamchina.com](https://store.steamchina.com/) |
| [Steamworks](Surge/Game/Steamworks.list) | `partner.steam-api.com`、`partner.steamgames.com`、`partner.steampowered.com` | [partner.steamgames.com](https://partner.steamgames.com/doc/webapi_overview) |
| [TapTap 国内 · TapTapCN](Surge/Game/TapTapCN.list) | `www.taptap.cn` | [www.taptap.cn](https://www.taptap.cn/) |
| [TapTap](Surge/Game/TapTap.list) | `www.taptap.io`、`m.taptap.io`、`accounts.taptap.io` | [www.taptap.io](https://www.taptap.io/) |
| [战舰世界 · WorldOfWarships](Surge/Game/WorldOfWarships.list) | `worldofwarships.com`、`worldofwarships.asia`、`worldofwarships.eu`、`storefront.worldofwarships.com` | [worldofwarships.com](https://worldofwarships.com/en/content/game/) |
| [魔兽世界国服 · WoWCN](Surge/Game/WoWCN.list) | `wow.blizzard.cn`、`wow.res.netease.com` | [wow.blizzard.cn](https://wow.blizzard.cn/) |
| [鸣潮 · WutheringWaves](Surge/Game/WutheringWaves.list) | `wutheringwaves.kurogames.com` | [wutheringwaves.kurogames.com](https://wutheringwaves.kurogames.com/en/) |

### 流媒体

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [BIGO直播 · BigoLive](Surge/Media/BigoLive.list) | `bigo.tv`、`www.bigo.tv` | [www.bigo.tv](https://www.bigo.tv/) |
| [Dailymotion](Surge/Media/Dailymotion.list) | `www.dailymotion.com`、`pro.dailymotion.com`、`static.neon-ssr.dailymotion.com` | [www.dailymotion.com](https://www.dailymotion.com/) |
| [Emby](Surge/Media/Emby.list) | `emby.media` | [emby.media](https://emby.media/) |
| [ESPN](Surge/Media/ESPN.list) | `www.espn.com`、`watch.product.api.espn.com`、`site.web.api.espn.com` | [www.espn.com](https://www.espn.com/watch/) |
| [Vudu · FandangoAtHome](Surge/Media/FandangoAtHome.list) | `www.vudu.com`、`watch.vudu.com`、`api.vudu.com`、`apicache.vudu.com`、`images2.vudu.com` | [athome.fandango.com](https://athome.fandango.com/) |
| [Fubo](Surge/Media/Fubo.list) | `www.fubo.tv`、`images.fubo.tv`、`imgx.fubo.tv` | [www.fubo.tv](https://www.fubo.tv/) |
| [Jellyfin](Surge/Media/Jellyfin.list) | `jellyfin.org`、`repo.jellyfin.org` | [jellyfin.org](https://jellyfin.org/downloads/) |
| [Kick](Surge/Media/Kick.list) | `kick.com`、`player.kick.com` | [help.kick.com](https://help.kick.com/en/articles/8010826-how-to-embed-your-kick-livestream) |
| [Philo](Surge/Media/Philo.list) | `www.philo.com` | [www.philo.com](https://www.philo.com/) |
| [Sling电视 · SlingTV](Surge/Media/SlingTV.list) | `www.sling.com`、`watch.sling.com`、`id.sling.com`、`webapi.p.sling.com` | [www.sling.com](https://www.sling.com/) |
| [Streamable](Surge/Media/Streamable.list) | `streamable.com`、`statics.streamable.com`、`ui-statics-cf.streamable.com` | [streamable.com](https://streamable.com/) |
| [儿童版 · YouTubeKids](Surge/Media/YouTubeKids.list) | `www.youtubekids.com` | [www.youtubekids.com](https://www.youtubekids.com/) |

### 社交通讯

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [Element](Surge/Social/Element.list) | `element.io`、`app.element.io` | [element.io](https://element.io/download) |
| [Jitsi会议 · JitsiMeet](Surge/Social/JitsiMeet.list) | `meet.jit.si`、`api.jitsi.net` | [meet.jit.si](https://meet.jit.si/) |
| [Kakao](Surge/Social/Kakao.list) | `kakao.com`、`accounts.kakao.com`、`kapi.kakao.com`、`kauth.kakao.com` | [developers.kakao.com](https://developers.kakao.com/docs/latest/en/kakaologin/rest-api) |
| [LINE](Surge/Social/LINE.list) | `line.me`、`www.line.me`、`access.line.me`、`liff.line.me`、`store.line.me` | [www.line.me](https://www.line.me/en/) |
| [LINE](Surge/Social/LINE.list) | `*.line-scdn.net`、`*.line-apps.com` | [developers.line.biz](https://developers.line.biz/en/reference/messaging-api/) |
| [Mastodon.social · MastodonSocial](Surge/Social/MastodonSocial.list) | `mastodon.social`、`files.mastodon.social`、`streaming.mastodon.social` | [mastodon.social](https://mastodon.social/) |
| [Matrix](Surge/Social/Matrix.list) | `matrix.org`、`matrix.to` | [matrix.org](https://matrix.org/) |
| [Viber](Surge/Social/Viber.list) | `www.viber.com`、`download.viber.com`、`download.cdn.viber.com` | [www.viber.com](https://www.viber.com/en/download/) |
| [Viber](Surge/Social/Viber.list) | `chatapi.viber.com` | [developers.viber.com](https://developers.viber.com/docs/api/rest-bot-api/) |
| [Webex](Surge/Social/Webex.list) | `www.webex.com`、`signin.webex.com`、`teams.webex.com` | [help.webex.com](https://help.webex.com/en-us/article/WBX000028782/Network-Requirements-for-Webex-Services) |
| [Whereby](Surge/Social/Whereby.list) | `whereby.com` | [whereby.com](https://whereby.com/) |

### AI

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [AssemblyAI](Surge/AI/AssemblyAI.list) | `www.assemblyai.com`、`api.assemblyai.com` | [www.assemblyai.com](https://www.assemblyai.com/docs/getting-started/transcribe-an-audio-file) |
| [FLUX · BlackForestLabs](Surge/AI/BlackForestLabs.list) | `bfl.ai`、`dashboard.bfl.ai`、`api.bfl.ai` | [docs.bfl.ai](https://docs.bfl.ai/quick_start/introduction) |
| [Cerebras](Surge/AI/Cerebras.list) | `www.cerebras.ai`、`cloud.cerebras.ai`、`api.cerebras.ai` | [inference-docs.cerebras.ai](https://inference-docs.cerebras.ai/quickstart) |
| [Civitai](Surge/AI/Civitai.list) | `civitai.com`、`image.civitai.com` | [civitai.com](https://civitai.com/) |
| [Deepgram](Surge/AI/Deepgram.list) | `deepgram.com`、`api.deepgram.com`、`console.deepgram.com`、`playground.deepgram.com` | [developers.deepgram.com](https://developers.deepgram.com/docs/getting-started-with-pre-recorded-audio) |
| [Exa](Surge/AI/Exa.list) | `exa.ai`、`dashboard.exa.ai`、`api.exa.ai`、`mcp.exa.ai` | [docs.exa.ai](https://docs.exa.ai/reference/search) |
| [fal平台 · Fal](Surge/AI/Fal.list) | `fal.ai` | [fal.ai](https://fal.ai/) |
| [fal平台 · Fal](Surge/AI/Fal.list) | `queue.fal.run` | [docs.fal.ai](https://docs.fal.ai/model-apis/model-endpoints/queue) |
| [Fish语音 · FishAudio](Surge/AI/FishAudio.list) | `fish.audio`、`api.fish.audio` | [fish.audio](https://fish.audio/) |
| [Genspark](Surge/AI/Genspark.list) | `www.genspark.ai`、`cdn-static.genspark.ai` | [www.genspark.ai](https://www.genspark.ai/) |
| [腾讯混元 · Hunyuan](Surge/AI/Hunyuan.list) | `hunyuan.tencent.com`、`api.hunyuan.tencent.com` | [hunyuan.tencent.com](https://hunyuan.tencent.com/) |
| [Ideogram](Surge/AI/Ideogram.list) | `ideogram.ai`、`developer.ideogram.ai`、`api.ideogram.ai` | [developer.ideogram.ai](https://developer.ideogram.ai/api-reference/api-reference/generate-v3) |
| [可灵国内 · KlingCN](Surge/AI/KlingCN.list) | `klingai.kuaishou.com` | [klingai.kuaishou.com](https://klingai.kuaishou.com/) |
| [可灵 · Kling](Surge/AI/Kling.list) | `klingai.com` | [klingai.com](https://klingai.com/) |
| [LMStudio](Surge/AI/LMStudio.list) | `lmstudio.ai`、`files.lmstudio.ai` | [lmstudio.ai](https://lmstudio.ai/download) |
| [Lovable](Surge/AI/Lovable.list) | `lovable.dev`、`assets.lovable.dev` | [lovable.dev](https://lovable.dev/) |
| [Luma](Surge/AI/Luma.list) | `lumalabs.ai`、`platform.lumalabs.ai`、`api.lumalabs.ai` | [docs.lumalabs.ai](https://docs.lumalabs.ai/docs/video-generation) |
| [Manus](Surge/AI/Manus.list) | `manus.im`、`api.manus.im`、`download.manus.im` | [manus.im](https://manus.im/) |
| [Ollama](Surge/AI/Ollama.list) | `ollama.com`、`docs.ollama.com` | [docs.ollama.com](https://docs.ollama.com/api/introduction) |
| [OpenWebUI](Surge/AI/OpenWebUI.list) | `openwebui.com`、`docs.openwebui.com` | [openwebui.com](https://openwebui.com/) |
| [Pika](Surge/AI/Pika.list) | `pika.art`、`cdn.pika.art`、`creation-api.pika.art` | [pika.art](https://pika.art/) |
| [Runway开发接口 · RunwayAPI](Surge/AI/RunwayAPI.list) | `api.dev.runwayml.com` | [docs.dev.runwayml.com](https://docs.dev.runwayml.com/api/) |
| [SambaNova](Surge/AI/SambaNova.list) | `sambanova.ai`、`cloud.sambanova.ai` | [docs.sambanova.ai](https://docs.sambanova.ai/cloud/docs/get-started/quickstart) |
| [硅基流动国内 · SiliconFlowCN](Surge/AI/SiliconFlowCN.list) | `www.siliconflow.cn`、`cloud.siliconflow.cn`、`account.siliconflow.cn` | [siliconflow.cn](https://siliconflow.cn/) |
| [硅基流动国内 · SiliconFlowCN](Surge/AI/SiliconFlowCN.list) | `api.siliconflow.cn` | [docs.siliconflow.cn](https://docs.siliconflow.cn/cn/userguide/quickstart) |
| [硅基流动 · SiliconFlow](Surge/AI/SiliconFlow.list) | `www.siliconflow.com`、`cloud.siliconflow.com`、`api.siliconflow.com` | [docs.siliconflow.com](https://docs.siliconflow.com/en/userguide/quickstart) |
| [讯飞星火 · Spark](Surge/AI/Spark.list) | `xinghuo.xfyun.cn` | [www.xfyun.cn](https://www.xfyun.cn/doc/spark/HTTP调用文档.html) |
| [阶跃星辰 · StepFun](Surge/AI/StepFun.list) | `www.stepfun.com`、`platform.stepfun.com`、`api.stepfun.com`、`studio.stepfun.com` | [platform.stepfun.com](https://platform.stepfun.com/) |
| [Tavily](Surge/AI/Tavily.list) | `tavily.com`、`app.tavily.com`、`api.tavily.com`、`mcp.tavily.com` | [docs.tavily.com](https://docs.tavily.com/documentation/quickstart) |
| [V0](Surge/AI/V0.list) | `v0.app` | [v0.app](https://v0.app/) |
| [Windsurf](Surge/AI/Windsurf.list) | `*.windsurf.com`、`*.codeium.com` | [docs.windsurf.com](https://docs.windsurf.com/troubleshooting/windsurf-common-issues) |
| [腾讯元宝 · Yuanbao](Surge/AI/Yuanbao.list) | `yuanbao.tencent.com`、`static.yuanbao.tencent.com` | [yuanbao.tencent.com](https://yuanbao.tencent.com/) |

## 第九阶段复核

证据范围与调整记录见[第九阶段复核](docs/audits/AUDIT-9.md)。图标比对使用原始文件字节。响应头、跳转与 DNS 别名可能随时间或地区变化。

| 规则文件 | 匹配范围 | 依据与核对结果 |
| --- | --- | --- |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `audio-ssl.itunes.apple.com` | [Apple 歌曲查询](https://itunes.apple.com/search?term=apple&entity=song&limit=5)中歌曲的 previewUrl 返回此音频试听主机，trackViewUrl 指向 Apple Music。 |
| [Game/Blizzard](Surge/Game/Blizzard.list) | `*.blzstatic.com` | [战网导航脚本](https://navbar.blizzard.com/static/v1/nav-battlenet.js)的 _detectCDN 识别根域及带点边界的子域。[账号页](https://account.battle.net/)的响应头在 img-src 中允许 catalog.blzstatic.com。 |
| [Media/Netflix](Surge/Media/Netflix.list) | `*.nflxvideo.net` | [Netflix 首页](https://www.netflix.com/)与[测试视频页面](https://www.netflix.com/watch/80018499)的 Via 响应头分别出现 c000.lax009.ix.nflxvideo.net 与 c000.lax001.ix.nflxvideo.net。可确认 Netflix 服务链路关联，不能据此区分播放器和网页请求。 |
| [Media/Netflix](Surge/Media/Netflix.list) | `cdn-0.nflximg.com`、`cdn-1.nflximg.com`、`cdn-2.nflximg.com` | [官网图标](https://assets.nflxext.com/us/ffe/siteui/common/icons/nficon2023.ico)与 [cdn-0](https://cdn-0.nflximg.com/us/ffe/siteui/common/icons/nficon2023.ico)、[cdn-1](https://cdn-1.nflximg.com/us/ffe/siteui/common/icons/nficon2023.ico)、[cdn-2](https://cdn-2.nflximg.com/us/ffe/siteui/common/icons/nficon2023.ico) 对应资源逐字节一致。 |
| [Media/Hulu](Surge/Media/Hulu.list) | `assets.huluim.com`、`assetshuluimcom-a.akamaihd.net` | [登录页](https://auth.hulu.com/web/login)引用的[图标](https://assetshuluimcom-a.akamaihd.net/h3o/icons/favicon.ico.png)、[资源主机图标](https://assets.huluim.com/h3o/icons/favicon.ico.png)和[官网图标](https://www.hulu.com/favicon.ico)逐字节一致。 |
| [Media/Twitch](Surge/Media/Twitch.list) | `jtvnw.twitchcdn.net` | [Twitch 首页](https://www.twitch.tv/)引用 static-cdn.jtvnw.net，其 [CNAME](https://dns.google/resolve?name=static-cdn.jtvnw.net&type=CNAME) 指向此主机。保留原始请求域的匹配，不假定客户端会匹配别名。 |
| [Google/Translate](Surge/Google/Translate.list) | `*.translate.goog` | Google 网页翻译分别将 [Apple 官网](https://translate.google.com/translate?sl=auto&tl=zh-CN&u=https%3A%2F%2Fwww.apple.com%2F)与 [Google 开发者站](https://translate.google.com/translate?sl=auto&tl=zh-CN&u=https%3A%2F%2Fdevelopers.google.com%2F)转到 www-apple-com.translate.goog 和 developers-google-com.translate.goog。按翻译后的请求域归类，原站域名不受影响。 |

## 第十阶段复核

| 规则文件 | 匹配范围 | 核对依据 |
| --- | --- | --- |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.bilivideo.cn` | [哔哩哔哩下载中心](https://app.bilibili.com/)响应头 Content-Security-Policy-Report-Only 的 default-src 明确列出该通配域。这是报告模式的资源域声明，未确认具体播放请求或根域可用性。 |

## 第十一阶段

Apple 的设备设置、更新与支付可能使用相同的主机。gs.apple.com、humb.apple.com 和 itunes.apple.com 归入共享文件。GitHub Actions 存储主机取自 Meta API 的 domains.actions 和 domains.actions_inbound.full_domains 两份清单的交集，按完整名称匹配。Microsoft 365 采用全球版清单中的具体服务地址。[核对记录](docs/audits/AUDIT-11.md)

### Apple

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `static.ips.apple.com`、`tbsc.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `xp.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `gs.apple.com`、`humb.apple.com`、`itunes.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `identity.apple.com`、`vpp.itunes.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `axm-app.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `play.itunes.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `diagassets.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `audiocontentdownload.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `sylvan.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `doh.dns.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/Messaging](Surge/Apple/Messaging.list) | `apple-native-relay.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `pos-device.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `smp-device-content.apple.com`、`idv.cdn-apple.com`、`idv-prod1.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) |

### AI

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `cdn.openai.com` | [help.openai.com](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps) |
| [AI/GeminiEnterprise](Surge/AI/GeminiEnterprise.list) | `enterprise.gemini.google.com` | [cloud.google.com](https://cloud.google.com/) |

### Developer

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `github-cloud.githubusercontent.com` | [docs.github.com](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) |
| [Developer/GitHubAttestations](Surge/Developer/GitHubAttestations.list) | `fulcio.githubapp.com`、`timestamp.githubapp.com` | [api.github.com](https://api.github.com/meta) |
| [Developer/GoogleMaven](Surge/Developer/GoogleMaven.list) | `maven.google.com` | [docs.github.com](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa0.blob.core.windows.net`、`productionresultssa1.blob.core.windows.net`、`productionresultssa2.blob.core.windows.net`、`productionresultssa3.blob.core.windows.net`、`productionresultssa4.blob.core.windows.net`、`productionresultssa5.blob.core.windows.net`、`productionresultssa6.blob.core.windows.net`、`productionresultssa7.blob.core.windows.net`、`productionresultssa8.blob.core.windows.net`、`productionresultssa9.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa10.blob.core.windows.net`、`productionresultssa11.blob.core.windows.net`、`productionresultssa12.blob.core.windows.net`、`productionresultssa13.blob.core.windows.net`、`productionresultssa14.blob.core.windows.net`、`productionresultssa15.blob.core.windows.net`、`productionresultssa16.blob.core.windows.net`、`productionresultssa17.blob.core.windows.net`、`productionresultssa18.blob.core.windows.net`、`productionresultssa19.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa30.blob.core.windows.net`、`productionresultssa31.blob.core.windows.net`、`productionresultssa32.blob.core.windows.net`、`productionresultssa33.blob.core.windows.net`、`productionresultssa34.blob.core.windows.net`、`productionresultssa35.blob.core.windows.net`、`productionresultssa36.blob.core.windows.net`、`productionresultssa37.blob.core.windows.net`、`productionresultssa38.blob.core.windows.net`、`productionresultssa39.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa40.blob.core.windows.net`、`productionresultssa41.blob.core.windows.net`、`productionresultssa42.blob.core.windows.net`、`productionresultssa43.blob.core.windows.net`、`productionresultssa44.blob.core.windows.net`、`productionresultssa45.blob.core.windows.net`、`productionresultssa46.blob.core.windows.net`、`productionresultssa47.blob.core.windows.net`、`productionresultssa48.blob.core.windows.net`、`productionresultssa49.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa100.blob.core.windows.net`、`productionresultssa101.blob.core.windows.net`、`productionresultssa102.blob.core.windows.net`、`productionresultssa103.blob.core.windows.net`、`productionresultssa104.blob.core.windows.net`、`productionresultssa105.blob.core.windows.net`、`productionresultssa106.blob.core.windows.net`、`productionresultssa107.blob.core.windows.net`、`productionresultssa108.blob.core.windows.net`、`productionresultssa109.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa110.blob.core.windows.net`、`productionresultssa111.blob.core.windows.net`、`productionresultssa112.blob.core.windows.net`、`productionresultssa113.blob.core.windows.net`、`productionresultssa114.blob.core.windows.net`、`productionresultssa115.blob.core.windows.net`、`productionresultssa116.blob.core.windows.net`、`productionresultssa117.blob.core.windows.net`、`productionresultssa118.blob.core.windows.net`、`productionresultssa119.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa120.blob.core.windows.net`、`productionresultssa121.blob.core.windows.net`、`productionresultssa122.blob.core.windows.net`、`productionresultssa123.blob.core.windows.net`、`productionresultssa124.blob.core.windows.net`、`productionresultssa125.blob.core.windows.net`、`productionresultssa126.blob.core.windows.net`、`productionresultssa127.blob.core.windows.net`、`productionresultssa128.blob.core.windows.net`、`productionresultssa129.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa130.blob.core.windows.net`、`productionresultssa131.blob.core.windows.net`、`productionresultssa132.blob.core.windows.net`、`productionresultssa133.blob.core.windows.net`、`productionresultssa134.blob.core.windows.net`、`productionresultssa135.blob.core.windows.net`、`productionresultssa136.blob.core.windows.net`、`productionresultssa137.blob.core.windows.net`、`productionresultssa138.blob.core.windows.net`、`productionresultssa139.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa140.blob.core.windows.net`、`productionresultssa141.blob.core.windows.net`、`productionresultssa142.blob.core.windows.net`、`productionresultssa143.blob.core.windows.net`、`productionresultssa144.blob.core.windows.net`、`productionresultssa145.blob.core.windows.net`、`productionresultssa146.blob.core.windows.net`、`productionresultssa147.blob.core.windows.net`、`productionresultssa148.blob.core.windows.net`、`productionresultssa149.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa150.blob.core.windows.net`、`productionresultssa151.blob.core.windows.net`、`productionresultssa152.blob.core.windows.net`、`productionresultssa153.blob.core.windows.net`、`productionresultssa154.blob.core.windows.net`、`productionresultssa155.blob.core.windows.net`、`productionresultssa156.blob.core.windows.net`、`productionresultssa157.blob.core.windows.net`、`productionresultssa158.blob.core.windows.net`、`productionresultssa159.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa160.blob.core.windows.net`、`productionresultssa161.blob.core.windows.net`、`productionresultssa162.blob.core.windows.net`、`productionresultssa163.blob.core.windows.net`、`productionresultssa164.blob.core.windows.net`、`productionresultssa165.blob.core.windows.net`、`productionresultssa166.blob.core.windows.net`、`productionresultssa167.blob.core.windows.net`、`productionresultssa168.blob.core.windows.net`、`productionresultssa169.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa170.blob.core.windows.net`、`productionresultssa171.blob.core.windows.net`、`productionresultssa172.blob.core.windows.net`、`productionresultssa173.blob.core.windows.net`、`productionresultssa174.blob.core.windows.net`、`productionresultssa175.blob.core.windows.net`、`productionresultssa176.blob.core.windows.net`、`productionresultssa177.blob.core.windows.net`、`productionresultssa178.blob.core.windows.net`、`productionresultssa179.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa180.blob.core.windows.net`、`productionresultssa181.blob.core.windows.net`、`productionresultssa182.blob.core.windows.net`、`productionresultssa183.blob.core.windows.net`、`productionresultssa184.blob.core.windows.net`、`productionresultssa185.blob.core.windows.net`、`productionresultssa186.blob.core.windows.net`、`productionresultssa187.blob.core.windows.net`、`productionresultssa188.blob.core.windows.net`、`productionresultssa189.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) | `productionresultssa190.blob.core.windows.net`、`productionresultssa191.blob.core.windows.net`、`productionresultssa192.blob.core.windows.net`、`productionresultssa193.blob.core.windows.net`、`productionresultssa194.blob.core.windows.net`、`productionresultssa195.blob.core.windows.net`、`productionresultssa196.blob.core.windows.net`、`productionresultssa197.blob.core.windows.net`、`productionresultssa198.blob.core.windows.net`、`productionresultssa199.blob.core.windows.net` | [api.github.com](https://api.github.com/meta) |
| [Developer/GitHubActionsCompute](Surge/Developer/GitHubActionsCompute.list) | `hosted-compute-request-orchestrator-prod-iad-01.githubapp.com`、`hosted-compute-request-orchestrator-prod-iad-02.githubapp.com`、`hosted-compute-request-orchestrator-prod-eus-01.githubapp.com`、`hosted-compute-request-orchestrator-prod-eus-02.githubapp.com`、`hosted-compute-request-orchestrator-gccus02-01.githubapp.com`、`hosted-compute-request-orchestrator-gccus02-02.githubapp.com` | [api.github.com](https://api.github.com/meta) |

### Google

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Google/Accounts](Surge/Google/Accounts.list) | `admin.google.com` | [support.google.com](https://support.google.com/a/answer/182076?hl=en) |
| [Google/Chat](Surge/Google/Chat.list) | `chat.google.com` | [support.google.com](https://support.google.com/chat/answer/7653601?hl=en) |
| [Google/Chat](Surge/Google/Chat.list) | `chat.googleapis.com` | [developers.google.com](https://developers.google.com/workspace/chat/api/reference/rest) |
| [Google/Accounts](Surge/Google/Accounts.list) | `myaccount.google.com` | [myaccount.google.com](https://myaccount.google.com/) |
| [Google/Cloud](Surge/Google/Cloud.list) | `status.cloud.google.com` | [status.cloud.google.com](https://status.cloud.google.com/) |
| [Google/Maps](Surge/Google/Maps.list) | `mapsplatform.google.com` | [cloud.google.com](https://cloud.google.com/) |
| [Google/Wallet](Surge/Google/Wallet.list) | `pay.google.com`、`wallet.google.com` | [pay.google.com](https://pay.google.com/) |

### Finance

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Finance/BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `creditcard.bankcomm.com`、`open.bankcomm.com` | [www.bankcomm.com](https://www.bankcomm.com/BankCommSite/default.shtml) |
| [Finance/BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `open.bankcomm.cn` | [open.bankcomm.com](https://open.bankcomm.com/) |

### Microsoft

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `admin.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `compliance.microsoft.com`、`defender.microsoft.com`、`protection.office.com`、`purview.microsoft.com`、`security.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `account.activedirectory.windowsazure.com`、`accounts.accesscontrol.windows.net`、`adminwebservice.microsoftonline.com`、`autologon.microsoftazuread-sso.com`、`clientconfig.microsoftonline-p.net`、`companymanager.microsoftonline.com`、`nexus.microsoftonline-p.com`、`enterpriseregistration.windows.net` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `activation.sls.microsoft.com`、`officespeech.platform.bing.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `crl.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |

## 第十三阶段

本阶段补充第一方官方服务 IP（Telegram DC 与四大公共 DNS，均附 `no-resolve`）、实测核验的重点服务缺口及 294 个经 HTTPS 实测跳转或直达的裸域入口。

### 官方服务 IP 与重点缺口

| 规则文件 | 匹配范围 | 查阅链接 | 核对方式 |
| --- | --- | --- | --- |
| [Social/Telegram](Surge/Social/Telegram.list) | `91.105.192.0/23`、`91.108.4.0/22`、`91.108.8.0/22`、`91.108.12.0/22`、`91.108.16.0/22`、`91.108.20.0/22`、`91.108.56.0/22`、`149.154.160.0/20`、`185.76.151.0/24`、`2001:67c:4e8::/48`、`2001:b28:f23c::/48`、`2001:b28:f23d::/48`、`2001:b28:f23f::/48`、`2a0a:f280::/32` | [core.telegram.org](https://core.telegram.org/resources/cidr.txt) | Telegram 官方公布的 DC IPv4/IPv6 网段清单 |
| [Apple/Push](Surge/Apple/Push.list) | `init-p01md.apple.com`、`*.courier-push-apple.com.akadns.net`、`*.push-apple.com.akadns.net`、`17.57.144.0/22`、`17.188.20.0/23`、`17.188.128.0/18`、`17.249.0.0/16`、`17.252.0.0/16`、`2403:300:a42::/48`、`2403:300:a51::/48`、`2620:149:a44::/48`、`2a01:b740:a42::/48` | [support.apple.com/102266](https://support.apple.com/en-us/102266)、[support.apple.com/101555](https://support.apple.com/en-us/101555) | Apple 官方公布的 APNs 专用 IPv4/IPv6 网段与 DoH 实测 APNs 初始化及 CNAME 专属域 |
| [Network/CloudflareDNS](Surge/Network/CloudflareDNS.list) | `one.one.one.one`、`security.cloudflare-dns.com`、`family.cloudflare-dns.com`、`1.0.0.1/32`、`1.1.1.1/32`、`2606:4700:4700::1001/128`、`2606:4700:4700::1111/128` | [developers.cloudflare.com](https://developers.cloudflare.com/1.1.1.1/ip-addresses/)、[DoH](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/)、[Setup](https://developers.cloudflare.com/1.1.1.1/setup/) | Cloudflare 1.1.1.1 官方文档 |
| [Network/GoogleDNS](Surge/Network/GoogleDNS.list) | `8.8.4.4/32`、`8.8.8.8/32`、`2001:4860:4860::8844/128`、`2001:4860:4860::8888/128` | [developers.google.com](https://developers.google.com/speed/public-dns/docs/using) | Google Public DNS 官方文档 |
| [Network/AliDNS](Surge/Network/AliDNS.list) | `223.5.5.5/32`、`223.6.6.6/32`、`2400:3200::1/128`、`2400:3200:baba::1/128` | [www.alidns.com](https://www.alidns.com/) | 阿里公共 DNS 官网 |
| [Network/Quad9](Surge/Network/Quad9.list) | `9.9.9.9/32`、`149.112.112.112/32`、`2620:fe::9/128`、`2620:fe::fe/128` | [www.quad9.net](https://www.quad9.net/service/service-addresses-and-features) | Quad9 官方服务地址清单 |
| [AI/Gemini](Surge/AI/Gemini.list) | `ai.google.dev` | [ai.google.dev](https://ai.google.dev/gemini-api/docs) | Gemini API 官方开发者文档入口 |
| [AI/Claude](Surge/AI/Claude.list) | `claude.com`、`www.claude.com`、`code.claude.com`、`sso.claude.com`、`support.claude.com`、`academy.claude.com` | [code.claude.com](https://code.claude.com/docs/en/network-config) | Claude Code 官方网络要求文档 |
| [AI/Anthropic](Surge/AI/Anthropic.list) | `status.anthropic.com`、`trust.anthropic.com` | [code.claude.com](https://code.claude.com/docs/en/network-config) | Anthropic 官方网络要求文档 |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `proton.me`、`account.proton.me` | [proton.me](https://proton.me/mail) | Proton Mail 官网及登录入口 |
| [Cloud/OracleCloud](Surge/Cloud/OracleCloud.list) | `*.oraclecloud.com` | [docs.oracle.com](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm) | OCI 官方区域域名文档及登录跳转 |
| [阿里公共 CDN · AlibabaCDN](Surge/China/AlibabaCDN.list) | `*.alicdn.com` | [www.taobao.com](https://www.taobao.com/) | 官网首页直接引用多组 alicdn 静态资源主机 |
| [China/Meituan](Surge/China/Meituan.list) | `*.meituan.net` | [www.meituan.com](https://www.meituan.com/) | 官网首页直接引用多组 meituan.net 静态资源主机 |
| [China/DiDi](Surge/China/DiDi.list) | `*.didistatic.com` | [www.didiglobal.com](https://www.didiglobal.com/) | 官网页面直接引用静态资源域 |

### 裸域入口补齐（HTTPS 实测跳转或直达）

| 规则文件 | 匹配范围 | 查阅链接 | 核对方式 |
| --- | --- | --- | --- |
| [AI/AssemblyAI](Surge/AI/AssemblyAI.list) | `assemblyai.com` | [assemblyai.com](https://assemblyai.com/) | HTTPS 308 跳转至 www.assemblyai.com |
| [AI/Cerebras](Surge/AI/Cerebras.list) | `cerebras.ai` | [cerebras.ai](https://cerebras.ai/) | HTTPS 308 跳转至 www.cerebras.ai |
| [AI/Coze](Surge/AI/Coze.list) | `coze.com` | [coze.com](https://coze.com/) | HTTPS 301 跳转至 www.coze.com |
| [AI/Genspark](Surge/AI/Genspark.list) | `genspark.ai` | [genspark.ai](https://genspark.ai/) | HTTPS 301 跳转至 www.genspark.ai |
| [AI/MiniMax](Surge/AI/MiniMax.list) | `minimax.io` | [minimax.io](https://minimax.io/) | HTTPS 302 跳转至 www.minimax.io |
| [AI/MiniMaxCN](Surge/AI/MiniMaxCN.list) | `minimax.cn`、`minimaxi.com` | [minimax.cn](https://minimax.cn/)、[minimaxi.com](https://minimaxi.com/) | HTTPS 200 直达官网；HTTPS 302 跳转至同服务入口 |
| [AI/Qianwen](Surge/AI/Qianwen.list) | `qianwen.com` | [qianwen.com](https://qianwen.com/) | HTTPS 301 跳转至 www.qianwen.com |
| [AI/SiliconFlow](Surge/AI/SiliconFlow.list) | `siliconflow.com` | [siliconflow.com](https://siliconflow.com/) | HTTPS 308 跳转至 www.siliconflow.com |
| [AI/SiliconFlowCN](Surge/AI/SiliconFlowCN.list) | `siliconflow.cn` | [siliconflow.cn](https://siliconflow.cn/) | HTTPS 301 跳转至 www.siliconflow.cn |
| [AI/StepFun](Surge/AI/StepFun.list) | `stepfun.com` | [stepfun.com](https://stepfun.com/) | HTTPS 308 跳转至 www.stepfun.com |
| [AI/Together](Surge/AI/Together.list) | `together.ai` | [together.ai](https://together.ai/) | HTTPS 301 跳转至 www.together.ai |
| [Airlines/ANA](Surge/Airlines/ANA.list) | `ana.co.jp` | [ana.co.jp](https://ana.co.jp/) | HTTPS 301 跳转至 www.ana.co.jp |
| [Airlines/AirAsia](Surge/Airlines/AirAsia.list) | `airasia.com` | [airasia.com](https://airasia.com/) | HTTPS 301 跳转至 www.airasia.com |
| [Airlines/AirCanada](Surge/Airlines/AirCanada.list) | `aircanada.com` | [aircanada.com](https://aircanada.com/) | HTTPS 301 跳转至同服务入口 |
| [Airlines/AirNewZealand](Surge/Airlines/AirNewZealand.list) | `airnewzealand.com` | [airnewzealand.com](https://airnewzealand.com/) | HTTPS 301 跳转至 www.airnewzealand.com |
| [Airlines/BritishAirways](Surge/Airlines/BritishAirways.list) | `britishairways.com` | [britishairways.com](https://britishairways.com/) | HTTPS 200 直达官网 |
| [Airlines/Cathay](Surge/Airlines/Cathay.list) | `cathaypacific.com` | [cathaypacific.com](https://cathaypacific.com/) | HTTPS 301 跳转至 www.cathaypacific.com |
| [Airlines/ChinaEastern](Surge/Airlines/ChinaEastern.list) | `ceair.com` | [ceair.com](https://ceair.com/) | HTTPS 301 跳转至 www.ceair.com |
| [Airlines/ChinaSouthern](Surge/Airlines/ChinaSouthern.list) | `csair.com` | [csair.com](https://csair.com/) | HTTPS 200 直达官网 |
| [Airlines/EasyJet](Surge/Airlines/EasyJet.list) | `easyjet.com` | [easyjet.com](https://easyjet.com/) | HTTPS 301 跳转至 www.easyjet.com |
| [Airlines/Emirates](Surge/Airlines/Emirates.list) | `emirates.com` | [emirates.com](https://emirates.com/) | HTTPS 301 跳转至 www.emirates.com |
| [Airlines/FlightAware](Surge/Airlines/FlightAware.list) | `flightaware.com` | [flightaware.com](https://flightaware.com/) | HTTPS 308 跳转至 www.flightaware.com |
| [Airlines/Flightradar24](Surge/Airlines/Flightradar24.list) | `flightradar24.com` | [flightradar24.com](https://flightradar24.com/) | HTTPS 301 跳转至 www.flightradar24.com |
| [Airlines/HainanAir](Surge/Airlines/HainanAir.list) | `hainanairlines.com` | [hainanairlines.com](https://hainanairlines.com/) | HTTPS 301 跳转至 www.hainanairlines.com |
| [Airlines/JAL](Surge/Airlines/JAL.list) | `jal.co.jp` | [jal.co.jp](https://jal.co.jp/) | HTTPS 302 跳转至 www.jal.co.jp |
| [Airlines/Lufthansa](Surge/Airlines/Lufthansa.list) | `lufthansa.com` | [lufthansa.com](https://lufthansa.com/) | HTTPS 301 跳转至 www.lufthansa.com |
| [Airlines/Ryanair](Surge/Airlines/Ryanair.list) | `ryanair.com` | [ryanair.com](https://ryanair.com/) | HTTPS 302 跳转至 www.ryanair.com |
| [Airlines/Scoot](Surge/Airlines/Scoot.list) | `flyscoot.com` | [flyscoot.com](https://flyscoot.com/) | HTTPS 301 跳转至 www.flyscoot.com |
| [Airlines/SingaporeAir](Surge/Airlines/SingaporeAir.list) | `singaporeair.com` | [singaporeair.com](https://singaporeair.com/) | HTTPS 301 跳转至 www.singaporeair.com |
| [Airlines/SpringAir](Surge/Airlines/SpringAir.list) | `ch.com` | [ch.com](https://ch.com/) | HTTPS 302 跳转至 www.ch.com |
| [Airlines/United](Surge/Airlines/United.list) | `united.com` | [united.com](https://united.com/) | HTTPS 302 跳转至 www.united.com |
| [Airlines/VariFlight](Surge/Airlines/VariFlight.list) | `variflight.com` | [variflight.com](https://variflight.com/) | HTTPS 301 跳转至 www.variflight.com |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `apple.com` | [apple.com](https://apple.com/) | HTTPS 301 跳转至 www.apple.com |
| [China/Baidu](Surge/China/Baidu.list) | `baidu.com` | [baidu.com](https://baidu.com/) | HTTPS 301 跳转至 www.baidu.com |
| [China/ChinaMobile](Surge/China/ChinaMobile.list) | `10086.cn` | [10086.cn](https://10086.cn/) | HTTPS 200 直达官网 |
| [China/Douban](Surge/China/Douban.list) | `douban.com` | [douban.com](https://douban.com/) | HTTPS 301 跳转至 www.douban.com |
| [China/Kuaishou](Surge/China/Kuaishou.list) | `kuaishou.com` | [kuaishou.com](https://kuaishou.com/) | HTTPS 301 跳转至 www.kuaishou.com |
| [China/Xunlei](Surge/China/Xunlei.list) | `xunlei.com` | [xunlei.com](https://xunlei.com/) | HTTPS 301 跳转至 www.xunlei.com |
| [Cloud/Aliyun](Surge/Cloud/Aliyun.list) | `aliyun.com` | [alibabacloud.com](https://alibabacloud.com/)、[aliyun.com](https://aliyun.com/) | HTTPS 301 跳转至 www.alibabacloud.com；HTTPS 301 跳转至 www.aliyun.com |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `cloudflare.com` | [cloudflare.com](https://cloudflare.com/) | HTTPS 301 跳转至 www.cloudflare.com |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `digitalocean.com` | [digitalocean.com](https://digitalocean.com/) | HTTPS 301 跳转至 www.digitalocean.com |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `heroku.com` | [heroku.com](https://heroku.com/) | HTTPS 301 跳转至 www.heroku.com |
| [Cloud/Hetzner](Surge/Cloud/Hetzner.list) | `hetzner.com` | [hetzner.com](https://hetzner.com/) | HTTPS 301 跳转至 www.hetzner.com |
| [Cloud/HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `huaweicloud.com` | [huaweicloud.com](https://huaweicloud.com/) | HTTPS 301 跳转至 www.huaweicloud.com |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `netlify.com` | [netlify.com](https://netlify.com/) | HTTPS 301 跳转至 www.netlify.com |
| [Cloud/OVH](Surge/Cloud/OVH.list) | `ovhcloud.com` | [ovhcloud.com](https://ovhcloud.com/) | HTTPS 301 跳转至 www.ovhcloud.com |
| [Cloud/Qiniu](Surge/Cloud/Qiniu.list) | `qiniu.com` | [qiniu.com](https://qiniu.com/) | HTTPS 301 跳转至 www.qiniu.com |
| [Cloud/Upyun](Surge/Cloud/Upyun.list) | `upyun.com` | [upyun.com](https://upyun.com/) | HTTPS 301 跳转至 www.upyun.com |
| [Cloud/Volcengine](Surge/Cloud/Volcengine.list) | `volcengine.com` | [volcengine.com](https://volcengine.com/) | HTTPS 301 跳转至 www.volcengine.com |
| [Developer/JetBrains](Surge/Developer/JetBrains.list) | `jetbrains.net` | [jetbrains.net](https://jetbrains.net/) | HTTPS 301 跳转至同服务入口 |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `adyen.com` | [adyen.com](https://adyen.com/) | HTTPS 301 跳转至 www.adyen.com |
| [Finance/Airwallex](Surge/Finance/Airwallex.list) | `airwallex.com` | [airwallex.com](https://airwallex.com/) | HTTPS 301 跳转至 www.airwallex.com |
| [Finance/AlipayHK](Surge/Finance/AlipayHK.list) | `alipayhk.com` | [alipayhk.com](https://alipayhk.com/) | HTTPS 302 跳转至同服务入口 |
| [Finance/AlipayPlus](Surge/Finance/AlipayPlus.list) | `alipayplus.com` | [alipayplus.com](https://alipayplus.com/) | HTTPS 301 跳转至 www.alipayplus.com |
| [Finance/Amex](Surge/Finance/Amex.list) | `americanexpress.com` | [americanexpress.com](https://americanexpress.com/) | HTTPS 301 跳转至 www.americanexpress.com |
| [Finance/BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `bankcomm.com` | [bankcomm.com](https://bankcomm.com/) | HTTPS 200 直达官网 |
| [Finance/CCB](Surge/Finance/CCB.list) | `ccb.com` | [ccb.com](https://ccb.com/) | HTTPS 200 直达官网 |
| [Finance/ChinaMerchantsBank](Surge/Finance/ChinaMerchantsBank.list) | `cmbchina.com` | [cmbchina.com](https://cmbchina.com/) | HTTPS 200 直达官网 |
| [Finance/ICBC](Surge/Finance/ICBC.list) | `icbc.com.cn` | [icbc.com.cn](https://icbc.com.cn/) | HTTPS 200 直达官网 |
| [Finance/Mastercard](Surge/Finance/Mastercard.list) | `mastercard.com` | [mastercard.com](https://mastercard.com/) | HTTPS 301 跳转至 www.mastercard.com |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `paypal.com` | [paypal.com](https://paypal.com/) | HTTPS 301 跳转至 www.paypal.com |
| [Finance/Payoneer](Surge/Finance/Payoneer.list) | `payoneer.com` | [payoneer.com](https://payoneer.com/) | HTTPS 301 跳转至 www.payoneer.com |
| [Finance/UnionPay](Surge/Finance/UnionPay.list) | `unionpayintl.com` | [unionpayintl.com](https://unionpayintl.com/) | HTTPS 302 跳转至 www.unionpayintl.com |
| [Finance/Visa](Surge/Finance/Visa.list) | `visa.com` | [visa.com](https://visa.com/) | HTTPS 301 跳转至 www.visa.com |
| [Finance/VisaCN](Surge/Finance/VisaCN.list) | `visa.com.cn` | [visa.com.cn](https://visa.com.cn/) | HTTPS 301 跳转至同服务入口 |
| [Food/Dingdong](Surge/Food/Dingdong.list) | `100.me` | [100.me](https://100.me/) | HTTPS 200 直达官网 |
| [Food/Dominos](Surge/Food/Dominos.list) | `dominos.com` | [dominos.com](https://dominos.com/) | HTTPS 301 跳转至 www.dominos.com |
| [Food/Foodpanda](Surge/Food/Foodpanda.list) | `foodpanda.com`、`foodpanda.com.tw`、`foodpanda.hk`、`foodpanda.my`、`foodpanda.sg` | [foodpanda.com](https://foodpanda.com/)、[foodpanda.com.tw](https://foodpanda.com.tw/)、[foodpanda.hk](https://foodpanda.hk/)、[foodpanda.my](https://foodpanda.my/)、[foodpanda.sg](https://foodpanda.sg/) | HTTPS 301 跳转至 www.foodpanda.com；HTTPS 301 跳转至 www.foodpanda.com.tw；HTTPS 301 跳转至 www.foodpanda.hk；HTTPS 301 跳转至 www.foodpanda.my；HTTPS 301 跳转至 www.foodpanda.sg |
| [Food/Grubhub](Surge/Food/Grubhub.list) | `grubhub.com` | [grubhub.com](https://grubhub.com/) | HTTPS 301 跳转至 www.grubhub.com |
| [Food/Haidilao](Surge/Food/Haidilao.list) | `haidilao.com` | [haidilao.com](https://haidilao.com/) | HTTPS 200 直达官网 |
| [Food/Hema](Surge/Food/Hema.list) | `freshippo.com` | [freshippo.com](https://freshippo.com/) | HTTPS 200 直达官网 |
| [Food/HeyTea](Surge/Food/HeyTea.list) | `heytea.com` | [heytea.com](https://heytea.com/) | HTTPS 301 跳转至 www.heytea.com |
| [Food/JustEat](Surge/Food/JustEat.list) | `just-eat.co.uk` | [just-eat.co.uk](https://just-eat.co.uk/) | HTTPS 301 跳转至 www.just-eat.co.uk |
| [Food/Luckin](Surge/Food/Luckin.list) | `lkcoffee.com` | [lkcoffee.com](https://lkcoffee.com/) | HTTPS 200 直达官网 |
| [Food/McDonalds](Surge/Food/McDonalds.list) | `mcdonalds.com` | [mcdonalds.com](https://mcdonalds.com/) | HTTPS 301 跳转至 www.mcdonalds.com |
| [Food/OpenTable](Surge/Food/OpenTable.list) | `opentable.ca`、`opentable.co.uk`、`opentable.com` | [opentable.ca](https://opentable.ca/)、[opentable.co.uk](https://opentable.co.uk/)、[opentable.com](https://opentable.com/) | HTTPS 301 跳转至 www.opentable.ca；HTTPS 301 跳转至 www.opentable.co.uk；HTTPS 301 跳转至 www.opentable.com |
| [Food/Starbucks](Surge/Food/Starbucks.list) | `starbucks.com` | [starbucks.com](https://starbucks.com/) | HTTPS 301 跳转至 www.starbucks.com |
| [Food/StarbucksChina](Surge/Food/StarbucksChina.list) | `starbucks.com.cn` | [starbucks.com.cn](https://starbucks.com.cn/) | HTTPS 301 跳转至 www.starbucks.com.cn |
| [Food/Subway](Surge/Food/Subway.list) | `subway.com` | [subway.com](https://subway.com/) | HTTPS 301 跳转至 www.subway.com |
| [Food/TimHortons](Surge/Food/TimHortons.list) | `timhortons.com` | [timhortons.com](https://timhortons.com/) | HTTPS 301 跳转至 www.timhortons.com |
| [Food/UberEats](Surge/Food/UberEats.list) | `ubereats.com` | [ubereats.com](https://ubereats.com/) | HTTPS 301 跳转至 www.ubereats.com |
| [Game/Bungie](Surge/Game/Bungie.list) | `bungie.net` | [bungie.net](https://bungie.net/) | HTTPS 301 跳转至 www.bungie.net |
| [Game/Faceit](Surge/Game/Faceit.list) | `faceit.com` | [faceit.com](https://faceit.com/) | HTTPS 301 跳转至 www.faceit.com |
| [Game/FallGuys](Surge/Game/FallGuys.list) | `fallguys.com` | [fallguys.com](https://fallguys.com/) | HTTPS 301 跳转至同服务入口 |
| [Game/Fortnite](Surge/Game/Fortnite.list) | `fortnite.com` | [fortnite.com](https://fortnite.com/) | HTTPS 301 跳转至同服务入口 |
| [Game/GOG](Surge/Game/GOG.list) | `gog.com` | [gog.com](https://gog.com/) | HTTPS 301 跳转至 www.gog.com |
| [Game/GuildWars2](Surge/Game/GuildWars2.list) | `guildwars2.com` | [guildwars2.com](https://guildwars2.com/) | HTTPS 302 跳转至 www.guildwars2.com |
| [Game/HumbleBundle](Surge/Game/HumbleBundle.list) | `humblebundle.com` | [humblebundle.com](https://humblebundle.com/) | HTTPS 301 跳转至 www.humblebundle.com |
| [Game/PUBG](Surge/Game/PUBG.list) | `pubg.com` | [pubg.com](https://pubg.com/) | HTTPS 302 跳转至同服务入口 |
| [Game/PUBGMobile](Surge/Game/PUBGMobile.list) | `pubgmobile.com` | [pubgmobile.com](https://pubgmobile.com/) | HTTPS 301 跳转至 www.pubgmobile.com |
| [Game/Rockstar](Surge/Game/Rockstar.list) | `rockstargames.com` | [rockstargames.com](https://rockstargames.com/) | HTTPS 301 跳转至 www.rockstargames.com |
| [Game/SquareEnix](Surge/Game/SquareEnix.list) | `square-enix-games.com` | [square-enix-games.com](https://square-enix-games.com/) | HTTPS 301 跳转至 www.square-enix-games.com |
| [Game/TapTap](Surge/Game/TapTap.list) | `taptap.io` | [taptap.io](https://taptap.io/) | HTTPS 301 跳转至同服务入口 |
| [Game/TapTapCN](Surge/Game/TapTapCN.list) | `taptap.cn` | [taptap.cn](https://taptap.cn/) | HTTPS 301 跳转至 www.taptap.cn |
| [Game/Warframe](Surge/Game/Warframe.list) | `warframe.com` | [warframe.com](https://warframe.com/) | HTTPS 302 跳转至 www.warframe.com |
| [Game/WeGame](Surge/Game/WeGame.list) | `wegame.com.cn` | [wegame.com.cn](https://wegame.com.cn/) | HTTPS 301 跳转至 www.wegame.com.cn |
| [Google/Search](Surge/Google/Search.list) | `google.co.jp`、`google.co.uk`、`google.com`、`google.com.hk` | [google.co.jp](https://google.co.jp/)、[google.co.uk](https://google.co.uk/)、[google.com](https://google.com/)、[google.com.hk](https://google.com.hk/) | HTTPS 301 跳转至 www.google.co.jp；HTTPS 301 跳转至 www.google.co.uk；HTTPS 301 跳转至 www.google.com；HTTPS 301 跳转至 www.google.com.hk |
| [Logistics/CanadaPost](Surge/Logistics/CanadaPost.list) | `canadapost-postescanada.ca` | [canadapost-postescanada.ca](https://canadapost-postescanada.ca/) | HTTPS 301 跳转至 www.canadapost-postescanada.ca |
| [Logistics/DHL](Surge/Logistics/DHL.list) | `dhl.com` | [dhl.com](https://dhl.com/) | HTTPS 301 跳转至 www.dhl.com |
| [Logistics/DPD](Surge/Logistics/DPD.list) | `dpd.com` | [dpd.com](https://dpd.com/) | HTTPS 301 跳转至 www.dpd.com |
| [Logistics/FedEx](Surge/Logistics/FedEx.list) | `fedex.com` | [fedex.com](https://fedex.com/) | HTTPS 301 跳转至 www.fedex.com |
| [Logistics/JDL](Surge/Logistics/JDL.list) | `jdl.com` | [jdl.com](https://jdl.com/) | HTTPS 301 跳转至 www.jdl.com |
| [Logistics/JNT](Surge/Logistics/JNT.list) | `jtexpress.cn`、`jtexpress.com` | [jtexpress.cn](https://jtexpress.cn/)、[jtexpress.com](https://jtexpress.com/) | HTTPS 200 直达官网 |
| [Logistics/KoreaPost](Surge/Logistics/KoreaPost.list) | `epost.go.kr` | [epost.go.kr](https://epost.go.kr/) | HTTPS 200 直达官网 |
| [Logistics/Kuaidi100](Surge/Logistics/Kuaidi100.list) | `kuaidi100.com` | [kuaidi100.com](https://kuaidi100.com/) | HTTPS 302 跳转至 www.kuaidi100.com |
| [Logistics/LaPoste](Surge/Logistics/LaPoste.list) | `laposte.fr` | [laposte.fr](https://laposte.fr/) | HTTPS 301 跳转至 www.laposte.fr |
| [Logistics/RoyalMail](Surge/Logistics/RoyalMail.list) | `royalmail.com` | [royalmail.com](https://royalmail.com/) | HTTPS 301 跳转至 www.royalmail.com |
| [Logistics/SingPost](Surge/Logistics/SingPost.list) | `singpost.com` | [singpost.com](https://singpost.com/) | HTTPS 301 跳转至 www.singpost.com |
| [Logistics/Tracking17](Surge/Logistics/Tracking17.list) | `17track.net` | [17track.net](https://17track.net/) | HTTPS 301 跳转至 www.17track.net |
| [Logistics/UPS](Surge/Logistics/UPS.list) | `ups.com` | [ups.com](https://ups.com/) | HTTPS 301 跳转至 www.ups.com |
| [Logistics/USPS](Surge/Logistics/USPS.list) | `usps.com` | [usps.com](https://usps.com/) | HTTPS 301 跳转至 www.usps.com |
| [Logistics/Yunda](Surge/Logistics/Yunda.list) | `yundaex.com` | [yundaex.com](https://yundaex.com/) | HTTPS 302 跳转至同服务入口 |
| [Logistics/ZTO](Surge/Logistics/ZTO.list) | `zto.com` | [zto.com](https://zto.com/) | HTTPS 301 跳转至 www.zto.com |
| [Media/AcFun](Surge/Media/AcFun.list) | `acfun.cn` | [acfun.cn](https://acfun.cn/) | HTTPS 301 跳转至 www.acfun.cn |
| [Media/BritBox](Surge/Media/BritBox.list) | `britbox.com` | [britbox.com](https://britbox.com/) | HTTPS 302 跳转至 www.britbox.com |
| [Media/Catchplay](Surge/Media/Catchplay.list) | `catchplay.com` | [catchplay.com](https://catchplay.com/) | HTTPS 301 跳转至 www.catchplay.com |
| [Media/Channel4](Surge/Media/Channel4.list) | `channel4.com` | [channel4.com](https://channel4.com/) | HTTPS 301 跳转至 www.channel4.com |
| [Media/DAZN](Surge/Media/DAZN.list) | `dazn.com` | [dazn.com](https://dazn.com/) | HTTPS 301 跳转至 www.dazn.com |
| [Media/Dailymotion](Surge/Media/Dailymotion.list) | `dailymotion.com` | [dailymotion.com](https://dailymotion.com/) | HTTPS 301 跳转至 www.dailymotion.com |
| [Media/DiscoveryPlus](Surge/Media/DiscoveryPlus.list) | `discoveryplus.com` | [discoveryplus.com](https://discoveryplus.com/) | HTTPS 301 跳转至 www.discoveryplus.com |
| [Media/ESPN](Surge/Media/ESPN.list) | `espn.com` | [espn.com](https://espn.com/) | HTTPS 301 跳转至 www.espn.com |
| [Media/FandangoAtHome](Surge/Media/FandangoAtHome.list) | `vudu.com` | [vudu.com](https://vudu.com/) | HTTPS 301 跳转至 www.vudu.com |
| [Media/Fubo](Surge/Media/Fubo.list) | `fubo.tv` | [fubo.tv](https://fubo.tv/) | HTTPS 301 跳转至 www.fubo.tv |
| [Media/Hotstar](Surge/Media/Hotstar.list) | `hotstar.com` | [hotstar.com](https://hotstar.com/) | HTTPS 301 跳转至 www.hotstar.com |
| [Media/Huya](Surge/Media/Huya.list) | `huya.com` | [huya.com](https://huya.com/) | HTTPS 302 跳转至 www.huya.com |
| [Media/ITVX](Surge/Media/ITVX.list) | `itv.com` | [itv.com](https://itv.com/) | HTTPS 301 跳转至 www.itv.com |
| [Media/JioCinema](Surge/Media/JioCinema.list) | `jiocinema.com` | [jiocinema.com](https://jiocinema.com/) | HTTPS 301 跳转至 www.jiocinema.com |
| [Media/LineTV](Surge/Media/LineTV.list) | `linetv.tw` | [linetv.tw](https://linetv.tw/) | HTTPS 301 跳转至 www.linetv.tw |
| [Media/MyTVSuper](Surge/Media/MyTVSuper.list) | `mytvsuper.com` | [mytvsuper.com](https://mytvsuper.com/) | HTTPS 301 跳转至 www.mytvsuper.com |
| [Media/ParamountPlus](Surge/Media/ParamountPlus.list) | `paramountplus.com` | [paramountplus.com](https://paramountplus.com/) | HTTPS 301 跳转至 www.paramountplus.com |
| [Media/Peacock](Surge/Media/Peacock.list) | `peacocktv.com` | [peacocktv.com](https://peacocktv.com/) | HTTPS 301 跳转至 www.peacocktv.com |
| [Media/Philo](Surge/Media/Philo.list) | `philo.com` | [philo.com](https://philo.com/) | HTTPS 301 跳转至 www.philo.com |
| [Media/Plex](Surge/Media/Plex.list) | `plex.tv` | [plex.tv](https://plex.tv/) | HTTPS 302 跳转至同服务入口 |
| [Media/SlingTV](Surge/Media/SlingTV.list) | `sling.com` | [sling.com](https://sling.com/) | HTTPS 301 跳转至 www.sling.com |
| [Media/Tudou](Surge/Media/Tudou.list) | `tudou.com` | [tudou.com](https://tudou.com/) | HTTPS 200 直达官网 |
| [Media/UNext](Surge/Media/UNext.list) | `unext.jp` | [unext.jp](https://unext.jp/) | HTTPS 301 跳转至同服务入口 |
| [Media/Viki](Surge/Media/Viki.list) | `viki.com` | [viki.com](https://viki.com/) | HTTPS 301 跳转至 www.viki.com |
| [Media/Viu](Surge/Media/Viu.list) | `viu.com` | [viu.com](https://viu.com/) | HTTPS 301 跳转至 www.viu.com |
| [Media/Wowow](Surge/Media/Wowow.list) | `wowow.co.jp` | [wowow.co.jp](https://wowow.co.jp/) | HTTPS 301 跳转至 www.wowow.co.jp |
| [Media/Yangshipin](Surge/Media/Yangshipin.list) | `yangshipin.cn` | [yangshipin.cn](https://yangshipin.cn/) | HTTPS 200 直达官网 |
| [Media/YouTubeKids](Surge/Media/YouTubeKids.list) | `youtubekids.com` | [youtubekids.com](https://youtubekids.com/) | HTTPS 301 跳转至 www.youtubekids.com |
| [Music/Audible](Surge/Music/Audible.list) | `audible.co.jp`、`audible.co.uk`、`audible.com`、`audible.de` | [audible.co.jp](https://audible.co.jp/)、[audible.co.uk](https://audible.co.uk/)、[audible.com](https://audible.com/)、[audible.de](https://audible.de/) | HTTPS 301 跳转至 www.audible.com；HTTPS 301 跳转至同服务入口 |
| [Music/Genie](Surge/Music/Genie.list) | `genie.co.kr` | [genie.co.kr](https://genie.co.kr/) | HTTPS 200 直达官网 |
| [Music/IHeart](Surge/Music/IHeart.list) | `iheart.com` | [iheart.com](https://iheart.com/) | HTTPS 301 跳转至 www.iheart.com |
| [Music/Joox](Surge/Music/Joox.list) | `joox.com` | [joox.com](https://joox.com/) | HTTPS 301 跳转至 www.joox.com |
| [Music/Kugou](Surge/Music/Kugou.list) | `kugou.com` | [kugou.com](https://kugou.com/) | HTTPS 301 跳转至 www.kugou.com |
| [Music/Lizhi](Surge/Music/Lizhi.list) | `lizhi.fm` | [lizhi.fm](https://lizhi.fm/) | HTTPS 301 跳转至 www.lizhi.fm |
| [Music/Melon](Surge/Music/Melon.list) | `melon.com` | [melon.com](https://melon.com/) | HTTPS 302 跳转至 www.melon.com |
| [Music/Mixcloud](Surge/Music/Mixcloud.list) | `mixcloud.com` | [mixcloud.com](https://mixcloud.com/) | HTTPS 301 跳转至 www.mixcloud.com |
| [Music/Pandora](Surge/Music/Pandora.list) | `pandora.com` | [pandora.com](https://pandora.com/) | HTTPS 301 跳转至 www.pandora.com |
| [Music/Qobuz](Surge/Music/Qobuz.list) | `qobuz.com` | [qobuz.com](https://qobuz.com/) | HTTPS 301 跳转至 www.qobuz.com |
| [Music/Shazam](Surge/Music/Shazam.list) | `shazam.com` | [shazam.com](https://shazam.com/) | HTTPS 308 跳转至同服务入口 |
| [Music/Xiaoyuzhou](Surge/Music/Xiaoyuzhou.list) | `xiaoyuzhoufm.com` | [xiaoyuzhoufm.com](https://xiaoyuzhoufm.com/) | HTTPS 302 跳转至 www.xiaoyuzhoufm.com |
| [Music/Ximalaya](Surge/Music/Ximalaya.list) | `ximalaya.com` | [ximalaya.com](https://ximalaya.com/) | HTTPS 301 跳转至 www.ximalaya.com |
| [PublicService/GovAU](Surge/PublicService/GovAU.list) | `australia.gov.au` | [australia.gov.au](https://australia.gov.au/) | HTTPS 302 跳转至 www.australia.gov.au |
| [PublicService/GovCA](Surge/PublicService/GovCA.list) | `canada.ca` | [canada.ca](https://canada.ca/) | HTTPS 302 跳转至 www.canada.ca |
| [PublicService/GovMO](Surge/PublicService/GovMO.list) | `gov.mo` | [gov.mo](https://gov.mo/) | HTTPS 301 跳转至 www.gov.mo |
| [PublicService/GovSG](Surge/PublicService/GovSG.list) | `gov.sg` | [gov.sg](https://gov.sg/) | HTTPS 301 跳转至 www.gov.sg |
| [PublicService/GovTW](Surge/PublicService/GovTW.list) | `gov.tw` | [gov.tw](https://gov.tw/) | HTTPS 302 跳转至 www.gov.tw |
| [PublicService/GovUK](Surge/PublicService/GovUK.list) | `gov.uk` | [gov.uk](https://gov.uk/) | HTTPS 301 跳转至 www.gov.uk |
| [PublicService/GovUS](Surge/PublicService/GovUS.list) | `usa.gov` | [usa.gov](https://usa.gov/) | HTTPS 302 跳转至 www.usa.gov |
| [PublicService/HealthHubSG](Surge/PublicService/HealthHubSG.list) | `healthhub.sg` | [healthhub.sg](https://healthhub.sg/) | HTTPS 301 跳转至 www.healthhub.sg |
| [PublicService/IAMSmart](Surge/PublicService/IAMSmart.list) | `iamsmart.gov.hk` | [iamsmart.gov.hk](https://iamsmart.gov.hk/) | HTTPS 302 跳转至 www.iamsmart.gov.hk |
| [PublicService/LifeSG](Surge/PublicService/LifeSG.list) | `life.gov.sg` | [life.gov.sg](https://life.gov.sg/) | HTTPS 301 跳转至同服务入口 |
| [PublicService/MeteorologyAU](Surge/PublicService/MeteorologyAU.list) | `bom.gov.au` | [bom.gov.au](https://bom.gov.au/) | HTTPS 302 跳转至 www.bom.gov.au |
| [PublicService/NHS](Surge/PublicService/NHS.list) | `nhs.uk` | [nhs.uk](https://nhs.uk/) | HTTPS 301 跳转至 www.nhs.uk |
| [PublicService/NMC](Surge/PublicService/NMC.list) | `nmc.cn` | [nmc.cn](https://nmc.cn/) | HTTPS 200 直达官网 |
| [PublicService/ShanghaiGov](Surge/PublicService/ShanghaiGov.list) | `shanghai.gov.cn` | [shanghai.gov.cn](https://shanghai.gov.cn/) | HTTPS 301 跳转至 www.shanghai.gov.cn |
| [PublicService/Singpass](Surge/PublicService/Singpass.list) | `singpass.gov.sg` | [singpass.gov.sg](https://singpass.gov.sg/) | HTTPS 301 跳转至 www.singpass.gov.sg |
| [PublicService/SocialInsurance](Surge/PublicService/SocialInsurance.list) | `12333.gov.cn` | [12333.gov.cn](https://12333.gov.cn/) | HTTPS 200 直达官网 |
| [PublicService/StateGrid](Surge/PublicService/StateGrid.list) | `95598.cn` | [95598.cn](https://95598.cn/) | HTTPS 200 直达官网 |
| [PublicService/WeatherChina](Surge/PublicService/WeatherChina.list) | `weather.com.cn` | [weather.com.cn](https://weather.com.cn/) | HTTPS 301 跳转至 www.weather.com.cn |
| [Shopping/AliExpress](Surge/Shopping/AliExpress.list) | `aliexpress.com` | [aliexpress.com](https://aliexpress.com/) | HTTPS 200 直达官网 |
| [Shopping/Amazon](Surge/Shopping/Amazon.list) | `amazon.ca`、`amazon.co.jp`、`amazon.co.uk`、`amazon.com`、`amazon.com.au`、`amazon.de`、`amazon.es`、`amazon.fr`、`amazon.in`、`amazon.it`、`amazon.sg` | [amazon.ca](https://amazon.ca/)、[amazon.co.jp](https://amazon.co.jp/)、[amazon.co.uk](https://amazon.co.uk/)、[amazon.com](https://amazon.com/)、[amazon.com.au](https://amazon.com.au/)、[amazon.de](https://amazon.de/)、[amazon.es](https://amazon.es/)、[amazon.fr](https://amazon.fr/)、[amazon.in](https://amazon.in/)、[amazon.it](https://amazon.it/)、[amazon.sg](https://amazon.sg/) | HTTPS 301 跳转至 www.amazon.ca；HTTPS 301 跳转至 www.amazon.co.jp；HTTPS 301 跳转至 www.amazon.co.uk；HTTPS 301 跳转至 www.amazon.com；HTTPS 301 跳转至 www.amazon.com.au；HTTPS 301 跳转至 www.amazon.de；HTTPS 301 跳转至 www.amazon.es；HTTPS 301 跳转至 www.amazon.fr；HTTPS 301 跳转至 www.amazon.in；HTTPS 301 跳转至 www.amazon.it；HTTPS 301 跳转至同服务入口 |
| [Shopping/BestBuy](Surge/Shopping/BestBuy.list) | `bestbuy.com` | [bestbuy.com](https://bestbuy.com/) | HTTPS 301 跳转至 www.bestbuy.com |
| [Shopping/Costco](Surge/Shopping/Costco.list) | `costco.com` | [costco.com](https://costco.com/) | HTTPS 301 跳转至 www.costco.com |
| [Shopping/Dangdang](Surge/Shopping/Dangdang.list) | `dangdang.com` | [dangdang.com](https://dangdang.com/) | HTTPS 301 跳转至 www.dangdang.com |
| [Shopping/Etsy](Surge/Shopping/Etsy.list) | `etsy.com` | [etsy.com](https://etsy.com/) | HTTPS 301 跳转至 www.etsy.com |
| [Shopping/HuaweiStore](Surge/Shopping/HuaweiStore.list) | `vmall.com` | [vmall.com](https://vmall.com/) | HTTPS 301 跳转至 www.vmall.com |
| [Shopping/Lazada](Surge/Shopping/Lazada.list) | `lazada.co.th`、`lazada.sg` | [lazada.co.th](https://lazada.co.th/)、[lazada.sg](https://lazada.sg/) | HTTPS 301 跳转至 www.lazada.co.th；HTTPS 301 跳转至 www.lazada.sg |
| [Shopping/Mercari](Surge/Shopping/Mercari.list) | `mercari.com` | [mercari.com](https://mercari.com/) | HTTPS 301 跳转至 www.mercari.com |
| [Shopping/Rakuten](Surge/Shopping/Rakuten.list) | `rakuten.co.jp` | [rakuten.co.jp](https://rakuten.co.jp/) | HTTPS 301 跳转至 www.rakuten.co.jp |
| [Shopping/SMZDM](Surge/Shopping/SMZDM.list) | `smzdm.com` | [smzdm.com](https://smzdm.com/) | HTTPS 301 跳转至 www.smzdm.com |
| [Shopping/Shein](Surge/Shopping/Shein.list) | `shein.com` | [shein.com](https://shein.com/) | HTTPS 301 跳转至 www.shein.com |
| [Shopping/Suning](Surge/Shopping/Suning.list) | `suning.com` | [suning.com](https://suning.com/) | HTTPS 302 跳转至 www.suning.com |
| [Shopping/Temu](Surge/Shopping/Temu.list) | `temu.com` | [temu.com](https://temu.com/) | HTTPS 301 跳转至 www.temu.com |
| [Shopping/Vipshop](Surge/Shopping/Vipshop.list) | `vip.com` | [vip.com](https://vip.com/) | HTTPS 301 跳转至 www.vip.com |
| [Shopping/Walmart](Surge/Shopping/Walmart.list) | `walmart.com` | [walmart.com](https://walmart.com/) | HTTPS 301 跳转至 www.walmart.com |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `ebay.co.uk`、`ebay.com` | [ebay.co.uk](https://ebay.co.uk/)、[ebay.com](https://ebay.com/) | HTTPS 301 跳转至 www.ebay.co.uk；HTTPS 301 跳转至 www.ebay.com |
| [Social/Viber](Surge/Social/Viber.list) | `viber.com` | [viber.com](https://viber.com/) | HTTPS 301 跳转至同服务入口 |
| [Social/Webex](Surge/Social/Webex.list) | `webex.com` | [webex.com](https://webex.com/) | HTTPS 302 跳转至 www.webex.com |
| [SpeedTest/NPerf](Surge/SpeedTest/NPerf.list) | `nperf.com` | [nperf.com](https://nperf.com/) | HTTPS 301 跳转至 www.nperf.com |
| [Transit/Avis](Surge/Transit/Avis.list) | `avis.com` | [avis.com](https://avis.com/) | HTTPS 301 跳转至 www.avis.com |
| [Transit/Caocao](Surge/Transit/Caocao.list) | `caocao.com.cn` | [caocao.com.cn](https://caocao.com.cn/) | HTTPS 308 跳转至 www.caocao.com.cn |
| [Transit/DeutscheBahn](Surge/Transit/DeutscheBahn.list) | `bahn.de` | [bahn.de](https://bahn.de/) | HTTPS 301 跳转至同服务入口 |
| [Transit/Enterprise](Surge/Transit/Enterprise.list) | `enterprise.com` | [enterprise.com](https://enterprise.com/) | HTTPS 301 跳转至 www.enterprise.com |
| [Transit/Gojek](Surge/Transit/Gojek.list) | `gojek.com` | [gojek.com](https://gojek.com/) | HTTPS 307 跳转至 www.gojek.com |
| [Transit/Grab](Surge/Transit/Grab.list) | `grab.com` | [grab.com](https://grab.com/) | HTTPS 302 跳转至 www.grab.com |
| [Transit/Hertz](Surge/Transit/Hertz.list) | `hertz.com` | [hertz.com](https://hertz.com/) | HTTPS 301 跳转至 www.hertz.com |
| [Transit/Italo](Surge/Transit/Italo.list) | `italotreno.com` | [italotreno.com](https://italotreno.com/) | HTTPS 301 跳转至 www.italotreno.com |
| [Transit/KMB](Surge/Transit/KMB.list) | `kmb.hk` | [kmb.hk](https://kmb.hk/) | HTTPS 200 直达官网 |
| [Transit/Huolala](Surge/Transit/Huolala.list) | `huolala.cn` | [huolala.cn](https://huolala.cn/) | HTTPS 301 跳转至 www.huolala.cn |
| [Transit/Lalamove](Surge/Transit/Lalamove.list) | `lalamove.com` | [lalamove.com](https://lalamove.com/) | HTTPS 200 直达官网 |
| [Transit/Lyft](Surge/Transit/Lyft.list) | `lyft.com` | [lyft.com](https://lyft.com/) | HTTPS 301 跳转至 www.lyft.com |
| [Transit/MTR](Surge/Transit/MTR.list) | `mtr.com.hk` | [mtr.com.hk](https://mtr.com.hk/) | HTTPS 301 跳转至 www.mtr.com.hk |
| [Transit/NS](Surge/Transit/NS.list) | `ns.nl` | [ns.nl](https://ns.nl/) | HTTPS 301 跳转至 www.ns.nl |
| [Transit/NationalRail](Surge/Transit/NationalRail.list) | `nationalrail.co.uk` | [nationalrail.co.uk](https://nationalrail.co.uk/) | HTTPS 301 跳转至同服务入口 |
| [Transit/OeBB](Surge/Transit/OeBB.list) | `oebb.at` | [oebb.at](https://oebb.at/) | HTTPS 302 跳转至 www.oebb.at |
| [Transit/RATP](Surge/Transit/RATP.list) | `ratp.fr` | [ratp.fr](https://ratp.fr/) | HTTPS 301 跳转至 www.ratp.fr |
| [Transit/Renfe](Surge/Transit/Renfe.list) | `renfe.com` | [renfe.com](https://renfe.com/) | HTTPS 302 跳转至 www.renfe.com |
| [Transit/SMRT](Surge/Transit/SMRT.list) | `smrt.com.sg` | [smrt.com.sg](https://smrt.com.sg/) | HTTPS 301 跳转至 www.smrt.com.sg |
| [Transit/Shenzhou](Surge/Transit/Shenzhou.list) | `zuche.com` | [zuche.com](https://zuche.com/) | HTTPS 301 跳转至 www.zuche.com |
| [Transit/SimplyGo](Surge/Transit/SimplyGo.list) | `simplygo.com.sg` | [simplygo.com.sg](https://simplygo.com.sg/) | HTTPS 200 直达官网 |
| [Transit/Sixt](Surge/Transit/Sixt.list) | `sixt.com` | [sixt.com](https://sixt.com/) | HTTPS 301 跳转至 www.sixt.com |
| [Transit/Trainline](Surge/Transit/Trainline.list) | `thetrainline.com` | [thetrainline.com](https://thetrainline.com/) | HTTPS 301 跳转至 www.thetrainline.com |
| [Transit/Uber](Surge/Transit/Uber.list) | `uber.com` | [uber.com](https://uber.com/) | HTTPS 301 跳转至 www.uber.com |
| [Transit/Zipcar](Surge/Transit/Zipcar.list) | `zipcar.com` | [zipcar.com](https://zipcar.com/) | HTTPS 301 跳转至 www.zipcar.com |
| [Travel/Agoda](Surge/Travel/Agoda.list) | `agoda.com` | [agoda.com](https://agoda.com/) | HTTPS 301 跳转至 www.agoda.com |
| [Travel/Airbnb](Surge/Travel/Airbnb.list) | `airbnb.com` | [airbnb.com](https://airbnb.com/) | HTTPS 301 跳转至 www.airbnb.com |
| [Travel/AirbnbCN](Surge/Travel/AirbnbCN.list) | `airbnb.cn` | [airbnb.cn](https://airbnb.cn/) | HTTPS 301 跳转至 www.airbnb.cn |
| [Travel/Booking](Surge/Travel/Booking.list) | `booking.com` | [booking.com](https://booking.com/) | HTTPS 301 跳转至 www.booking.com |
| [Travel/Expedia](Surge/Travel/Expedia.list) | `expedia.com` | [expedia.com](https://expedia.com/) | HTTPS 301 跳转至 www.expedia.com |
| [Travel/Fliggy](Surge/Travel/Fliggy.list) | `fliggy.com` | [fliggy.com](https://fliggy.com/) | HTTPS 301 跳转至 www.fliggy.com |
| [Travel/HWorld](Surge/Travel/HWorld.list) | `huazhu.com`、`hworld.com` | [huazhu.com](https://huazhu.com/)、[hworld.com](https://hworld.com/) | HTTPS 301 跳转至 www.huazhu.com；HTTPS 301 跳转至 www.hworld.com |
| [Travel/Hilton](Surge/Travel/Hilton.list) | `hilton.com` | [hilton.com](https://hilton.com/) | HTTPS 301 跳转至 www.hilton.com |
| [Travel/HiltonCN](Surge/Travel/HiltonCN.list) | `hilton.com.cn` | [hilton.com.cn](https://hilton.com.cn/) | HTTPS 301 跳转至 www.hilton.com.cn |
| [Travel/HomeInn](Surge/Travel/HomeInn.list) | `bthhotels.com` | [bthhotels.com](https://bthhotels.com/) | HTTPS 301 跳转至 www.bthhotels.com |
| [Travel/Hostelworld](Surge/Travel/Hostelworld.list) | `hostelworld.com` | [hostelworld.com](https://hostelworld.com/) | HTTPS 301 跳转至 www.hostelworld.com |
| [Travel/Hotels](Surge/Travel/Hotels.list) | `hotels.com` | [hotels.com](https://hotels.com/) | HTTPS 301 跳转至 www.hotels.com |
| [Travel/HotelsCN](Surge/Travel/HotelsCN.list) | `hotels.cn` | [hotels.cn](https://hotels.cn/) | HTTPS 301 跳转至 www.hotels.cn |
| [Travel/Hyatt](Surge/Travel/Hyatt.list) | `hyatt.com` | [hyatt.com](https://hyatt.com/) | HTTPS 301 跳转至 www.hyatt.com |
| [Travel/KKday](Surge/Travel/KKday.list) | `kkday.com` | [kkday.com](https://kkday.com/) | HTTPS 301 跳转至同服务入口 |
| [Travel/Klook](Surge/Travel/Klook.list) | `klook.com` | [klook.com](https://klook.com/) | HTTPS 301 跳转至同服务入口 |
| [Travel/Marriott](Surge/Travel/Marriott.list) | `marriott.com` | [marriott.com](https://marriott.com/) | HTTPS 301 跳转至 www.marriott.com |
| [Travel/Qunar](Surge/Travel/Qunar.list) | `qunar.com` | [qunar.com](https://qunar.com/) | HTTPS 301 跳转至 www.qunar.com |
| [Travel/Skyscanner](Surge/Travel/Skyscanner.list) | `skyscanner.com`、`skyscanner.net` | [skyscanner.com](https://skyscanner.com/)、[skyscanner.net](https://skyscanner.net/) | HTTPS 301 跳转至 www.skyscanner.com；HTTPS 301 跳转至 www.skyscanner.net |
| [Travel/Tongcheng](Surge/Travel/Tongcheng.list) | `ly.com` | [ly.com](https://ly.com/) | HTTPS 301 跳转至 www.ly.com |
| [Travel/Traveloka](Surge/Travel/Traveloka.list) | `traveloka.com` | [traveloka.com](https://traveloka.com/) | HTTPS 301 跳转至 www.traveloka.com |
| [Travel/TripCom](Surge/Travel/TripCom.list) | `trip.com` | [trip.com](https://trip.com/) | HTTPS 301 跳转至 www.trip.com |
| [Travel/Tujia](Surge/Travel/Tujia.list) | `tujia.com` | [tujia.com](https://tujia.com/) | HTTPS 301 跳转至 www.tujia.com |

### www 入口补齐（HTTPS 实测跳转或直达）

| 规则文件 | 匹配范围 | 查阅链接 | 核对方式 |
| --- | --- | --- | --- |
| [AI/Civitai](Surge/AI/Civitai.list) | `www.civitai.com` | [www.civitai.com](https://www.civitai.com/) | HTTPS 307 跳转至 civitai.com |
| [AI/Cohere](Surge/AI/Cohere.list) | `www.cohere.com` | [www.cohere.com](https://www.cohere.com/) | HTTPS 308 跳转至 cohere.com |
| [AI/Deepgram](Surge/AI/Deepgram.list) | `www.deepgram.com` | [www.deepgram.com](https://www.deepgram.com/) | HTTPS 308 跳转至 deepgram.com |
| [AI/Dify](Surge/AI/Dify.list) | `www.dify.ai` | [www.dify.ai](https://www.dify.ai/) | HTTPS 200 直达官网 |
| [AI/ElevenLabs](Surge/AI/ElevenLabs.list) | `www.elevenlabs.io` | [www.elevenlabs.io](https://www.elevenlabs.io/) | HTTPS 301 跳转至 elevenlabs.io |
| [AI/Exa](Surge/AI/Exa.list) | `www.exa.ai` | [www.exa.ai](https://www.exa.ai/) | HTTPS 308 跳转至 exa.ai |
| [AI/Fal](Surge/AI/Fal.list) | `www.fal.ai` | [www.fal.ai](https://www.fal.ai/) | HTTPS 308 跳转至 fal.ai |
| [AI/Fireworks](Surge/AI/Fireworks.list) | `www.fireworks.ai` | [www.fireworks.ai](https://www.fireworks.ai/) | HTTPS 308 跳转至 fireworks.ai |
| [AI/FishAudio](Surge/AI/FishAudio.list) | `www.fish.audio` | [www.fish.audio](https://www.fish.audio/) | HTTPS 301 跳转至 fish.audio |
| [AI/GoogleLabs](Surge/AI/GoogleLabs.list) | `www.labs.google` | [www.labs.google](https://www.labs.google/) | HTTPS 200 直达官网 |
| [AI/Groq](Surge/AI/Groq.list) | `www.groq.com` | [www.groq.com](https://www.groq.com/) | HTTPS 307 跳转至 groq.com |
| [AI/Ideogram](Surge/AI/Ideogram.list) | `www.ideogram.ai` | [www.ideogram.ai](https://www.ideogram.ai/) | HTTPS 301 跳转至 ideogram.ai |
| [AI/Kling](Surge/AI/Kling.list) | `www.klingai.com` | [www.klingai.com](https://www.klingai.com/) | HTTPS 200 直达官网 |
| [AI/LMStudio](Surge/AI/LMStudio.list) | `www.lmstudio.ai` | [www.lmstudio.ai](https://www.lmstudio.ai/) | HTTPS 308 跳转至 lmstudio.ai |
| [AI/Lovable](Surge/AI/Lovable.list) | `www.lovable.dev` | [www.lovable.dev](https://www.lovable.dev/) | HTTPS 301 跳转至 lovable.dev |
| [AI/Luma](Surge/AI/Luma.list) | `www.lumalabs.ai` | [www.lumalabs.ai](https://www.lumalabs.ai/) | HTTPS 308 跳转至 lumalabs.ai |
| [AI/Manus](Surge/AI/Manus.list) | `www.manus.im` | [www.manus.im](https://www.manus.im/) | HTTPS 302 跳转至 manus.im |
| [AI/Ollama](Surge/AI/Ollama.list) | `www.ollama.com` | [www.ollama.com](https://www.ollama.com/) | HTTPS 308 跳转至 ollama.com |
| [AI/OpenRouter](Surge/AI/OpenRouter.list) | `www.openrouter.ai` | [www.openrouter.ai](https://www.openrouter.ai/) | HTTPS 308 跳转至 openrouter.ai |
| [AI/OpenWebUI](Surge/AI/OpenWebUI.list) | `www.openwebui.com` | [www.openwebui.com](https://www.openwebui.com/) | HTTPS 200 直达官网 |
| [AI/Pika](Surge/AI/Pika.list) | `www.pika.art` | [www.pika.art](https://www.pika.art/) | HTTPS 308 跳转至 pika.art |
| [AI/Replicate](Surge/AI/Replicate.list) | `www.replicate.com` | [www.replicate.com](https://www.replicate.com/) | HTTPS 301 跳转至 replicate.com |
| [AI/Runway](Surge/AI/Runway.list) | `www.runway.com`、`www.runwayml.com` | [www.runway.com](https://www.runway.com/)、[www.runwayml.com](https://www.runwayml.com/) | HTTPS 301 跳转至 runway.com；HTTPS 301 跳转至 runwayml.com |
| [AI/SambaNova](Surge/AI/SambaNova.list) | `www.sambanova.ai` | [www.sambanova.ai](https://www.sambanova.ai/) | HTTPS 301 跳转至 sambanova.ai |
| [AI/Stability](Surge/AI/Stability.list) | `www.stability.ai` | [www.stability.ai](https://www.stability.ai/) | HTTPS 301 跳转至 stability.ai |
| [AI/Tavily](Surge/AI/Tavily.list) | `www.tavily.com` | [www.tavily.com](https://www.tavily.com/) | HTTPS 200 直达官网 |
| [AI/V0](Surge/AI/V0.list) | `www.v0.app` | [www.v0.app](https://www.v0.app/) | HTTPS 307 跳转至 v0.app |
| [AI/Zhipu](Surge/AI/Zhipu.list) | `www.chatglm.cn` | [www.chatglm.cn](https://www.chatglm.cn/) | HTTPS 200 直达官网 |
| [Cloud/FlyIO](Surge/Cloud/FlyIO.list) | `www.fly.io` | [www.fly.io](https://www.fly.io/) | HTTPS 301 跳转至 fly.io |
| [Cloud/Railway](Surge/Cloud/Railway.list) | `www.railway.com` | [www.railway.com](https://www.railway.com/) | HTTPS 301 跳转至 railway.com |
| [Cloud/Render](Surge/Cloud/Render.list) | `www.render.com` | [www.render.com](https://www.render.com/) | HTTPS 301 跳转至 render.com |
| [Cloud/Supabase](Surge/Cloud/Supabase.list) | `www.supabase.com` | [www.supabase.com](https://www.supabase.com/) | HTTPS 301 跳转至 supabase.com |
| [Cloud/Vercel](Surge/Cloud/Vercel.list) | `www.vercel.com` | [www.vercel.com](https://www.vercel.com/) | HTTPS 308 跳转至 vercel.com |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `www.vscode.dev` | [www.vscode.dev](https://www.vscode.dev/) | HTTPS 302 跳转至 vscode.dev |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `www.stripe.com` | [www.stripe.com](https://www.stripe.com/) | HTTPS 301 跳转至 stripe.com |
| [Finance/Wise](Surge/Finance/Wise.list) | `www.wise.com` | [www.wise.com](https://www.wise.com/) | HTTPS 301 跳转至 wise.com |
| [Game/Itch](Surge/Game/Itch.list) | `www.itch.io` | [www.itch.io](https://www.itch.io/) | HTTPS 301 跳转至 itch.io |
| [Game/WorldOfWarships](Surge/Game/WorldOfWarships.list) | `www.worldofwarships.asia`、`www.worldofwarships.com`、`www.worldofwarships.eu` | [www.worldofwarships.asia](https://www.worldofwarships.asia/)、[www.worldofwarships.com](https://www.worldofwarships.com/)、[www.worldofwarships.eu](https://www.worldofwarships.eu/) | HTTPS 301 跳转至 worldofwarships.asia；HTTPS 301 跳转至 worldofwarships.com；HTTPS 301 跳转至 worldofwarships.eu |
| [Media/Emby](Surge/Media/Emby.list) | `www.emby.media` | [www.emby.media](https://www.emby.media/) | HTTPS 200 直达官网 |
| [Media/Kick](Surge/Media/Kick.list) | `www.kick.com` | [www.kick.com](https://www.kick.com/) | HTTPS 302 跳转至 kick.com |
| [Media/Pluto](Surge/Media/Pluto.list) | `www.pluto.tv` | [www.pluto.tv](https://www.pluto.tv/) | HTTPS 301 跳转至 pluto.tv |
| [Media/Streamable](Surge/Media/Streamable.list) | `www.streamable.com` | [www.streamable.com](https://www.streamable.com/) | HTTPS 301 跳转至 streamable.com |
| [Media/TVer](Surge/Media/TVer.list) | `www.tver.jp` | [www.tver.jp](https://www.tver.jp/) | HTTPS 301 跳转至 tver.jp |
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `www.copilot.com` | [www.copilot.com](https://www.copilot.com/) | HTTPS 302 跳转至 copilot.com |
| [Music/Audiomack](Surge/Music/Audiomack.list) | `www.audiomack.com` | [www.audiomack.com](https://www.audiomack.com/) | HTTPS 301 跳转至 audiomack.com |
| [Music/Bandcamp](Surge/Music/Bandcamp.list) | `www.bandcamp.com` | [www.bandcamp.com](https://www.bandcamp.com/) | HTTPS 301 跳转至 bandcamp.com |
| [Music/Castbox](Surge/Music/Castbox.list) | `www.castbox.fm` | [www.castbox.fm](https://www.castbox.fm/) | HTTPS 200 直达官网 |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `www.proton.me` | [www.proton.me](https://www.proton.me/) | HTTPS 301 跳转至 proton.me |
| [Social/Element](Surge/Social/Element.list) | `www.element.io` | [www.element.io](https://www.element.io/) | HTTPS 301 跳转至 element.io |
| [Social/Kakao](Surge/Social/Kakao.list) | `www.kakao.com` | [www.kakao.com](https://www.kakao.com/) | HTTPS 302 跳转至 kakao.com |
| [Social/MastodonSocial](Surge/Social/MastodonSocial.list) | `www.mastodon.social` | [www.mastodon.social](https://www.mastodon.social/) | HTTPS 308 跳转至 mastodon.social |
| [Social/Matrix](Surge/Social/Matrix.list) | `www.matrix.org` | [www.matrix.org](https://www.matrix.org/) | HTTPS 200 直达官网 |
| [Social/Whereby](Surge/Social/Whereby.list) | `www.whereby.com` | [www.whereby.com](https://www.whereby.com/) | HTTPS 302 跳转至 whereby.com |
| [SpeedTest/Fast](Surge/SpeedTest/Fast.list) | `www.fast.com` | [www.fast.com](https://www.fast.com/) | HTTPS 301 跳转至 fast.com |
| [SpeedTest/LibreSpeed](Surge/SpeedTest/LibreSpeed.list) | `www.librespeed.org` | [www.librespeed.org](https://www.librespeed.org/) | HTTPS 302 跳转至 librespeed.org |
| [SpeedTest/MSpeed](Surge/SpeedTest/MSpeed.list) | `www.speedtest.im` | [www.speedtest.im](https://www.speedtest.im/) | HTTPS 200 直达官网 |
| [Transit/Bolt](Surge/Transit/Bolt.list) | `www.bolt.eu` | [www.bolt.eu](https://www.bolt.eu/) | HTTPS 301 跳转至 bolt.eu |
| [Transit/Citymapper](Surge/Transit/Citymapper.list) | `www.citymapper.com` | [www.citymapper.com](https://www.citymapper.com/) | HTTPS 301 跳转至 citymapper.com |
| [Google Antigravity · Antigravity](Surge/AI/Antigravity.list) | `*.antigravity.google`、`antigravity.google.com`、`aicode.googleapis.com`、`cloudcode-pa.googleapis.com`、`daily-cloudcode-pa.googleapis.com`、`businessaicode.googleapis.com`、`businessaicode.us.rep.googleapis.com`、`businessaicode.eu.rep.googleapis.com`、`businessaicode.mtls.googleapis.com`、`antigravity-hub-auto-updater-974169037036.us-central1.run.app`、`antigravity-cli-auto-updater-974169037036.us-central1.run.app` | [antigravity.google/docs/business/networking](https://antigravity.google/docs/business/networking/) | Google Antigravity 官方网络与防火墙放行清单中的专属主机（全部通过 Google DoH 核验） |
| [Meta Muse · Muse](Surge/AI/Muse.list) | `*.muse.ai` | [muse.ai](https://muse.ai/) | Meta 个人 AI 助手 Muse 官方域（muse.ai、www.muse.ai、api.muse.ai、auth.muse.ai 均解析至 Meta 基础设施，DoH 已核验） |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `private-user-images.githubusercontent.com`、`media.githubusercontent.com`、`desktop.githubusercontent.com`、`*.githubstatus.com`、`*.github.blog` | [docs.github.com](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-githubs-ip-addresses) | GitHub 官方附件图片、Git LFS、桌面客户端、状态页与官方博客（DoH 已核验） |
| [Google/Play](Surge/Google/Play.list) | `android.clients.google.com`、`play-fe.googleapis.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | Google Play 应用下载与前端接口主机（DoH 已核验） |
| [AI/Gemini](Surge/AI/Gemini.list) | `alkalimakersuite-pa.clients6.google.com`、`jules.google.com` | [aistudio.google.com](https://aistudio.google.com/) | Google AI Studio 后端接口与 Jules 编码助手官方主机（DoH 已核验） |
| [Google/Cloud](Surge/Google/Cloud.list) | `aiplatform.googleapis.com`、`*.pkg.dev`、`*.gcr.io` | [cloud.google.com](https://cloud.google.com/artifact-registry/docs/overview) | Google Cloud Vertex AI 与 Artifact Registry / Container Registry 官方域（DoH 已核验） |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `*.sora.com` | [sora.com](https://sora.com/) | OpenAI Sora 官方独立域（DoH 已核验） |
| [Apple iMessage 与 FaceTime · Messaging](Surge/Apple/Messaging.list) | `*.ess.apple.com`、`init-kt.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | Apple iMessage 与 FaceTime 激活、注册与 Contact Key Verification 官方主机（init.ess.apple.com、identity.ess.apple.com、init-kt.apple.com 均通过 DoH 核验） |
| [Apple 天气 · Weather](Surge/Apple/Weather.list) | `weather-data.apple.com`、`weather-edge.apple.com`、`weatherkit.apple.com` | [developer.apple.com](https://developer.apple.com/weatherkit/) | Apple 天气数据、边缘节点与 WeatherKit 官方服务主机（DoH 已核验） |
| [Meta AI · MetaAI](Surge/AI/MetaAI.list) | `*.meta.ai`、`ai.meta.com` | [ai.meta.com](https://ai.meta.com/) | Meta AI 官方网页与研究主页（DoH 已核验） |
| [DeepL](Surge/AI/DeepL.list) | `*.deepl.com` | [www.deepl.com](https://www.deepl.com/) | DeepL 官方翻译网页与开放 API（DoH 已核验） |
| [Bolt.new · Bolt](Surge/AI/Bolt.list) | `*.bolt.new`、`*.stackblitz.com` | [bolt.new](https://bolt.new/) | StackBlitz Bolt.new 官方域（DoH 已核验） |
| [Replit](Surge/AI/Replit.list) | `*.replit.com` | [replit.com](https://replit.com/) | Replit 官方开发与 AI 平台（DoH 已核验） |
| [Zed](Surge/AI/Zed.list) | `*.zed.dev` | [zed.dev](https://zed.dev/) | Zed 编辑器与云端 AI 服务官方域（DoH 已核验） |
| [Trae 国际版 · Trae](Surge/AI/Trae.list) | `*.trae.ai` | [www.trae.ai](https://www.trae.ai/) | Trae 国际版 AI IDE 官方域（DoH 已核验） |
| [Cline](Surge/AI/Cline.list) | `*.cline.bot` | [cline.bot](https://cline.bot/) | Cline AI 编程助手官方域（DoH 已核验） |
| [Augment Code · Augment](Surge/AI/Augment.list) | `*.augmentcode.com` | [www.augmentcode.com](https://www.augmentcode.com/) | Augment Code 官方域（DoH 已核验） |
| [Devin](Surge/AI/Devin.list) | `*.devin.ai`、`*.cognition.ai` | [devin.ai](https://devin.ai/) | Cognition Devin 官方域（DoH 已核验） |
| [Character.ai · CharacterAI](Surge/AI/CharacterAI.list) | `*.character.ai` | [character.ai](https://character.ai/) | Character.ai 官方域（DoH 已核验） |
| [Trae 国内版 · TraeCN](Surge/AI/TraeCN.list) | `*.trae.cn` | [www.trae.cn](https://www.trae.cn/) | Trae 国内版 AI IDE 官方域（DoH 已核验） |
| [扣子国内版 · CozeCN](Surge/AI/CozeCN.list) | `*.coze.cn` | [www.coze.cn](https://www.coze.cn/) | 字节跳动扣子国内版官方域（DoH 已核验） |
| [魔搭社区 · ModelScope](Surge/AI/ModelScope.list) | `*.modelscope.cn` | [modelscope.cn](https://modelscope.cn/) | 阿里魔搭社区与模型推理接口官方域（DoH 已核验） |
| [飞书国际版 · Lark](Surge/Productivity/Lark.list) | `*.larksuite.com`、`*.larkoffice.com` | [www.larksuite.com](https://www.larksuite.com/) | Lark 飞书国际版官方域（DoH 已核验） |
| [1Password](Surge/Productivity/1Password.list) | `*.1password.com`、`*.1password.ca`、`*.1password.eu` | [1password.com](https://1password.com/) | 1Password 美/加/欧官方主域与同步入口（DoH 已核验） |
| [Bitwarden](Surge/Productivity/Bitwarden.list) | `*.bitwarden.com`、`*.bitwarden.eu` | [bitwarden.com](https://bitwarden.com/) | Bitwarden 国际与欧洲区官方密码库域（DoH 已核验） |
| [Linear](Surge/Productivity/Linear.list) | `*.linear.app` | [linear.app](https://linear.app/) | Linear 项目协作官方域（DoH 已核验） |
| [Obsidian](Surge/Productivity/Obsidian.list) | `*.obsidian.md` | [obsidian.md](https://obsidian.md/) | Obsidian 官网、Sync 与 Publish 官方域（DoH 已核验） |
| [Atlassian 与 Trello · Atlassian](Surge/Productivity/Atlassian.list) | `*.atlassian.com`、`*.atlassian.net`、`*.trello.com` | [www.atlassian.com](https://www.atlassian.com/) | Atlassian Jira/Confluence 与 Trello 官方域（atlassian.net 含云租户站点，DoH 已核验） |
| [WPS 国际版 · WPS](Surge/Productivity/WPS.list) | `*.wps.com` | [www.wps.com](https://www.wps.com/) | WPS Office 国际版官方域（DoH 已核验） |
| [WPS 国内版与金山文档 · WPSCN](Surge/Productivity/WPSCN.list) | `*.wps.cn`、`*.kdocs.cn` | [www.wps.cn](https://www.wps.cn/) | WPS 国内版与金山文档官方域（DoH 已核验） |
| [语雀 · Yuque](Surge/Productivity/Yuque.list) | `*.yuque.com` | [www.yuque.com](https://www.yuque.com/) | 蚂蚁语雀知识库官方域（DoH 已核验） |
| [Tailscale](Surge/Developer/Tailscale.list) | `*.tailscale.com`、`*.tailscale.io` | [tailscale.com](https://tailscale.com/kb/1082/firewall-ports) | Tailscale 官方控制平面、登录与日志域（DoH 已核验） |
| [Raycast](Surge/Developer/Raycast.list) | `*.raycast.com` | [www.raycast.com](https://www.raycast.com/) | Raycast 官网与后端接口域（DoH 已核验） |
| [Postman](Surge/Developer/Postman.list) | `*.postman.com`、`*.getpostman.com` | [www.postman.com](https://www.postman.com/) | Postman 官方主域与认证服务域（DoH 已核验） |
| [Sentry](Surge/Developer/Sentry.list) | `*.sentry.io` | [sentry.io](https://sentry.io/) | Sentry 监控平台官方域（DoH 已核验） |
| [Astral (uv/Ruff) · Astral](Surge/Developer/Astral.list) | `*.astral.sh` | [astral.sh](https://astral.sh/) | Astral (uv / Ruff) 官方域（DoH 已核验） |
| [Bun](Surge/Developer/Bun.list) | `*.bun.sh`、`*.bun.com` | [bun.sh](https://bun.sh/) | Bun 运行时官方域（DoH 已核验） |
| [Deno 与 JSR · Deno](Surge/Developer/Deno.list) | `*.deno.com`、`*.deno.land`、`*.jsr.io` | [deno.com](https://deno.com/) | Deno 与 JSR 官方包仓库域（DoH 已核验） |
| [NextDNS](Surge/Network/NextDNS.list) | `*.nextdns.io` | [nextdns.io](https://nextdns.io/) | NextDNS 官方 DoH/DoT 与控制台域（DoH 已核验） |
| [AdGuard DNS · AdGuardDNS](Surge/Network/AdGuardDNS.list) | `*.adguard-dns.com`、`*.adguard-dns.io` | [adguard-dns.io](https://adguard-dns.io/en/public-dns.html) | AdGuard 公共 DNS 官方 DoH/DoT 域（DoH 已核验） |
| [中国电信 · ChinaTelecom](Surge/China/ChinaTelecom.list) | `*.189.cn`、`*.chinatelecom.com.cn` | [www.189.cn](https://www.189.cn/) | 中国电信官方营业厅与集团官网域（DoH 已核验） |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `linode.com` | [linode.com](https://linode.com/) | HTTPS 301 跳转至 www.linode.com（DoH 已核验） |
| [Airlines/Peach](Surge/Airlines/Peach.list) | `flypeach.com` | [flypeach.com](https://flypeach.com/) | HTTPS 301 跳转至 www.flypeach.com（DoH 已核验） |
| [Transit/Caocao](Surge/Transit/Caocao.list) | `caocaokeji.cn` | [caocaokeji.cn](https://caocaokeji.cn/) | HTTPS 301 跳转至 www.caocao.com.cn（DoH 已核验） |
| [Game/RocketLeague](Surge/Game/RocketLeague.list) | `rocketleague.com` | [rocketleague.com](https://rocketleague.com/) | HTTP 301 跳转至 https://rocketleague.com/（DoH 与 TLS 已核验） |
| [Transit/Amtrak](Surge/Transit/Amtrak.list) | `amtrak.com` | [amtrak.com](https://amtrak.com/) | HTTPS 响应指向 www.amtrak.com（DoH 与 TLS 已核验） |

## 服务覆盖复查

本节记录新增主库规则。官网引用包括页面资源、入口链接和跳转。共享平台只收录有依据的具体主机。已由原后缀覆盖的具体主机见 [精确主机表](tools/exact_hosts.csv) 与 [细分目录](SPECIFIC.md)。

### AI 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [AI/AssemblyAI](Surge/AI/AssemblyAI.list) | `status.assemblyai.com` | [www.assemblyai.com](https://www.assemblyai.com/) | 官网链接或资源引用 |
| [FLUX · BlackForestLabs](Surge/AI/BlackForestLabs.list) | `docs.bfl.ai`、`flux.bfl.ai`、`help.bfl.ai`、`status.bfl.ai` | [bfl.ai](https://bfl.ai/) | 官网链接或资源引用 |
| [AI/Cerebras](Surge/AI/Cerebras.list) | `inference-docs.cerebras.ai` | [inference-docs.cerebras.ai](https://inference-docs.cerebras.ai/quickstart) | 官方开发或帮助站点 |
| [AI/ChatGPT](Surge/AI/ChatGPT.list) | `cdn.openaimerge.com` | [help.openai.com](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps) | 官方网络清单或接口文档 |
| [AI/Civitai](Surge/AI/Civitai.list) | `developer.civitai.com`、`status.civitai.com` | [civitai.com](https://civitai.com/) | 官网链接或资源引用 |
| [AI/Cohere](Surge/AI/Cohere.list) | `docs.cohere.com` | [cohere.com](https://cohere.com) | 官网链接或资源引用 |
| [AI/Coze](Surge/AI/Coze.list) | `sf-coze-web-cdn.coze.com` | [www.coze.com](https://www.coze.com) | 官网链接或资源引用 |
| [AI/Deepgram](Surge/AI/Deepgram.list) | `developers.deepgram.com`、`help.deepgram.com`、`status.deepgram.com` | [deepgram.com](https://deepgram.com/) | 官网链接或资源引用 |
| [AI/Dify](Surge/AI/Dify.list) | `assets.dify.ai`、`docs.dify.ai` | [dify.ai](https://dify.ai) | 官网链接或资源引用 |
| [AI/Dify](Surge/AI/Dify.list) | `marketplace.dify.ai` | [www.dify.ai](https://www.dify.ai) | 官网链接或资源引用 |
| [AI/ElevenLabs](Surge/AI/ElevenLabs.list) | `eleven-public-cdn.elevenlabs.io` | [elevenlabs.io](https://elevenlabs.io) | 官网链接或资源引用 |
| [AI/Exa](Surge/AI/Exa.list) | `status.exa.ai` | [exa.ai](https://exa.ai/) | 官网链接或资源引用 |
| [fal平台 · Fal](Surge/AI/Fal.list) | `status.fal.ai` | [fal.ai](https://fal.ai/) | 官网链接或资源引用 |
| [AI/Fireworks](Surge/AI/Fireworks.list) | `docs.fireworks.ai`、`status.fireworks.ai` | [fireworks.ai](https://fireworks.ai) | 官网链接或资源引用 |
| [Fish语音 · FishAudio](Surge/AI/FishAudio.list) | `docs.fish.audio`、`public-platform.r2.fish.audio` | [fish.audio](https://fish.audio/) | 官网链接或资源引用 |
| [AI/Genspark](Surge/AI/Genspark.list) | `cdn1.genspark.ai` | [www.genspark.ai](https://www.genspark.ai/) | 官网链接或资源引用 |
| [AI/Ideogram](Surge/AI/Ideogram.list) | `docs.ideogram.ai`、`status.ideogram.ai` | [developer.ideogram.ai](https://developer.ideogram.ai/api-reference/api-reference/generate-v3) | 官网链接或资源引用 |
| [AI/Lovable](Surge/AI/Lovable.list) | `docs.lovable.dev`、`status.lovable.dev` | [lovable.dev](https://lovable.dev/) | 官网链接或资源引用 |
| [AI/Luma](Surge/AI/Luma.list) | `docs.lumalabs.ai` | [docs.lumalabs.ai](https://docs.lumalabs.ai/docs/video-generation) | 官方开发或帮助站点 |
| [AI/Luma](Surge/AI/Luma.list) | `app.lumalabs.ai` | [lumalabs.ai](https://lumalabs.ai/dream-machine) | 官网链接或资源引用 |
| [AI/Manus](Surge/AI/Manus.list) | `help.manus.im` | [manus.im](https://manus.im/) | 官网链接或资源引用 |
| [MiniMax 国内 · MiniMaxCN](Surge/AI/MiniMaxCN.list) | `agent.minimax.cn`、`code.minimax.cn`、`design.minimax.cn`、`platform.minimax.cn`、`status.minimax.cn` | [minimax.cn](https://minimax.cn/) | 官网链接或资源引用 |
| [AI/OpenAI-API](Surge/AI/OpenAI-API.list) | `developers.openai.com` | [developers.openai.com](https://developers.openai.com/) | 官方站点 |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `academy.openai.com` | [developers.openai.com](https://developers.openai.com/) | 官网链接或资源引用 |
| [AI/OpenRouter](Surge/AI/OpenRouter.list) | `clerk.openrouter.ai`、`status.openrouter.ai` | [openrouter.ai](https://openrouter.ai) | 官网链接或资源引用 |
| [通义千问网页版 · Qianwen](Surge/AI/Qianwen.list) | `chat-side.qianwen.com`、`p.qianwen.com`、`sec.qianwen.com`、`zd.qianwen.com` | [www.qianwen.com](https://www.qianwen.com) | 官网链接或资源引用 |
| [AI/SambaNova](Surge/AI/SambaNova.list) | `docs.sambanova.ai` | [docs.sambanova.ai](https://docs.sambanova.ai/cloud/docs/get-started/quickstart) | 官方开发或帮助站点 |
| [硅基流动 · SiliconFlow](Surge/AI/SiliconFlow.list) | `docs.siliconflow.com` | [docs.siliconflow.com](https://docs.siliconflow.com/en/userguide/quickstart) | 官方开发或帮助站点 |
| [硅基流动国内 · SiliconFlowCN](Surge/AI/SiliconFlowCN.list) | `docs.siliconflow.cn` | [docs.siliconflow.cn](https://docs.siliconflow.cn/cn/userguide/quickstart) | 官方开发或帮助站点 |
| [讯飞星火 · Spark](Surge/AI/Spark.list) | `sso.xfyun.cn`、`xhspdup.xfyun.cn` | [xinghuo.xfyun.cn](https://xinghuo.xfyun.cn/) | 官网链接或资源引用 |
| [AI/Stability](Surge/AI/Stability.list) | `docs.stability.ai`、`kb.stability.ai`、`status.stability.ai` | [platform.stability.ai](https://platform.stability.ai) | 官网链接或资源引用 |
| [阶跃星辰 · StepFun](Surge/AI/StepFun.list) | `static-openapi.stepfun.com` | [platform.stepfun.com](https://platform.stepfun.com/) | 官网链接或资源引用 |
| [AI/Suno](Surge/AI/Suno.list) | `cdn-o.suno.com`、`help.suno.com` | [suno.com](https://suno.com) | 官网链接或资源引用 |
| [AI/Tavily](Surge/AI/Tavily.list) | `docs.tavily.com` | [www.tavily.com](https://www.tavily.com/) | 官网链接或资源引用 |
| [AI/Together](Surge/AI/Together.list) | `chat.together.ai`、`docs.together.ai` | [www.together.ai](https://www.together.ai) | 官网链接或资源引用 |
| [智谱清言 · Zhipu](Surge/AI/Zhipu.list) | `cdn.bigmodel.cn`、`static.bigmodel.cn` | [open.bigmodel.cn](https://open.bigmodel.cn) | 官网链接或资源引用 |

### Airlines 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [新西兰航空 · AirNewZealand](Surge/Airlines/AirNewZealand.list) | `hotels.airnewzealand.com` | [www.airnewzealand.com](https://www.airnewzealand.com/) | 官网链接或资源引用 |
| [达美航空 · Delta](Surge/Airlines/Delta.list) | `business.delta.com`、`content.delta.com`、`shop.delta.com` | [www.delta.com](https://www.delta.com/us/en/check-in/overview) | 官网链接或资源引用 |
| [海南航空 · HainanAir](Surge/Airlines/HainanAir.list) | `wza.hnair.com` | [www.hnair.com](https://www.hnair.com/) | 官网链接或资源引用 |
| [日本航空 · JAL](Surge/Airlines/JAL.list) | `sp5971.jal.co.jp`、`www121.jal.co.jp` | [www.jal.co.jp](https://www.jal.co.jp/jp/en/) | 官网链接或资源引用 |
| [乐桃航空 · Peach](Surge/Airlines/Peach.list) | `shop.flypeach.com` | [www.flypeach.com](https://www.flypeach.com/) | 官网链接或资源引用 |
| [春秋航空 · SpringAir](Surge/Airlines/SpringAir.list) | `appmedia.springairlines.com`、`en.ch.com`、`help.ch.com`、`jp.ch.com`、`media.springairlines.com`、`pages.ch.com` | [www.ch.com](https://www.ch.com/) | 官网链接或资源引用 |
| [航旅纵横 · Umetrip](Surge/Airlines/Umetrip.list) | `static.umetrip.com` | [www.umetrip.com.cn](https://www.umetrip.com.cn/) | 官网链接或资源引用 |

### Apple 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `*.apps-marketplace.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 网页及第三方应用市场安装 |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `iforgot.apple.com` | [support.apple.com](https://support.apple.com) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `cdsassets.apple.com` | [support.apple.com](https://support.apple.com/en-us/102515) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `help.apple.com` | [support.apple.com](https://support.apple.com/guide/icloud/add-a-domain-you-own-mma75578f02a/icloud) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `discussions.apple.com` | [www.apple.com](https://www.apple.com/legal/privacy/data/en/apple-maps/) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `www.apple.com.cn` | [www.apple.com.cn](https://www.apple.com.cn/) | 官方站点 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `locate.apple.com` | [www.apple.com.cn](https://www.apple.com.cn/) | 官网链接或资源引用 |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `businessconnect.apple.com` | [maps.apple.com](https://maps.apple.com/) | 官网链接或资源引用 |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `xp-cdn.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/Developer](Surge/Apple/Developer.list) | `feedbackassistant.apple.com`、`mfi.apple.com`、`opensource.apple.com` | [developer.apple.com](https://developer.apple.com/icloud/cloudkit/) | 官网链接或资源引用 |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `icons.axm-usercontent-apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `token.safebrowsing.apple` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `appldnld.apple.com.edgesuite.net`、`itunes.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `card.apple.com` | [www.apple.com](https://www.apple.com/) | 官网链接或资源引用 |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `wallet.apple.com` | [www.apple.com](https://www.apple.com/apple-pay/) | 官网链接或资源引用 |
| [Apple/iCloud](Surge/Apple/iCloud.list) | `*.gc.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | iCloud 服务 |

### China 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [百度 · Baidu](Surge/China/Baidu.list) | `developer.baidu.com` | [cloud.baidu.com](https://cloud.baidu.com/doc/index.html) | 官网链接或资源引用 |
| [百度 · Baidu](Surge/China/Baidu.list) | `anquan.baidu.com`、`openauth.baidu.com` | [developer.baidu.com](https://developer.baidu.com/) | 官网链接或资源引用 |
| [百度 · Baidu](Surge/China/Baidu.list) | `help.baidu.com` | [news.baidu.com](https://news.baidu.com) | 官网链接或资源引用 |
| [百度 · Baidu](Surge/China/Baidu.list) | `passport.baidu.com` | [zhidao.baidu.com](https://zhidao.baidu.com) | 官网链接或资源引用 |
| [百度地图 · BaiduMaps](Surge/China/BaiduMaps.list) | `mapauto.baidu.com` | [lbsyun.baidu.com](https://lbsyun.baidu.com) | 官网链接或资源引用 |
| [百度地图 · BaiduMaps](Surge/China/BaiduMaps.list) | `lbs.baidu.com` | [lbsyun.baidu.com](https://lbsyun.baidu.com/index.php?title=jspopularGL) | 官网链接或资源引用 |
| [豆瓣 · Douban](Surge/China/Douban.list) | `accounts.douban.com`、`help.douban.com`、`m.douban.com`、`read.douban.com`、`search.douban.com`、`site.douban.com` | [book.douban.com](https://book.douban.com) | 官网链接或资源引用 |
| [荣耀 · Honor](Surge/China/Honor.list) | `www.honor.com` | [www.honor.com](https://www.honor.com/cn/) | 官方站点 |
| [荣耀 · Honor](Surge/China/Honor.list) | `club.honor.com`、`developer.honor.com`、`hnid-drcn.cloud.honor.com`、`www-file.honor.com`、`yoyo.honor.com` | [www.honor.com](https://www.honor.com/cn/) | 官网链接或资源引用 |
| [华为 · Huawei](Surge/China/Huawei.list) | `www.huawei.com` | [www.huawei.com](https://www.huawei.com/cn/) | 官方站点 |
| [华为 · Huawei](Surge/China/Huawei.list) | `consumer.huawei.com`、`developer.huawei.com`、`info.support.huawei.com`、`support.huawei.com`、`www-file.huawei.com` | [www.huawei.com](https://www.huawei.com/cn/) | 官网链接或资源引用 |
| [IT之家 · ITHome](Surge/China/ITHome.list) | `www.ithome.com` | [www.ithome.com](https://www.ithome.com/) | 官方站点 |
| [IT之家 · ITHome](Surge/China/ITHome.list) | `api.ithome.com`、`auto.ithome.com`、`digi.ithome.com`、`dyn.ithome.com`、`game.ithome.com`、`hmos.ithome.com`、`img.ithome.com`、`iphone.ithome.com` | [www.ithome.com](https://www.ithome.com/) | 官网链接或资源引用 |
| [IT之家 · ITHome](Surge/China/ITHome.list) | `it.ithome.com`、`m.ithome.com`、`mobile.ithome.com`、`soft.ithome.com`、`win11.ithome.com` | [www.ithome.com](https://www.ithome.com/) | 官网链接或资源引用 |
| [网易账号 · NetEaseAccount](Surge/China/NetEaseAccount.list) | `dl.reg.163.com`、`q.reg.163.com`、`reg.163.com`、`urswebzj.nosdn.127.net` | [email.163.com](https://email.163.com) | 官网链接或资源引用 |
| [网易账号 · NetEaseAccount](Surge/China/NetEaseAccount.list) | `urswebzj-v6.nosdn.127.net` | [mail.yeah.net](https://mail.yeah.net) | 官网链接或资源引用 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `ir3.mail.163.com`、`mimg.127.net`、`passport-v6.yeah.net`、`passport.126.com`、`passport.yeah.net`、`r.mail.163.com`、`scanlogin.mail.163.com` | [email.163.com](https://email.163.com) | 官网链接或资源引用 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `scanlogin.mail.126.com`、`scanlogin.mail.yeah.net` | [mail.126.com](https://mail.126.com) | 官网链接或资源引用 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `iplocator.mail.163.com` | [mail.yeah.net](https://mail.yeah.net) | 官网链接或资源引用 |
| [OPPO手机 · OPPO](Surge/China/OPPO.list) | `www.oppo.com` | [www.oppo.com](https://www.oppo.com/cn/) | 官方站点 |
| [OPPO手机 · OPPO](Surge/China/OPPO.list) | `chat.oppo.com`、`cloud.oppo.com`、`connect.oppo.com`、`image.oppo.com`、`support.oppo.com` | [www.oppo.com](https://www.oppo.com/cn/) | 官网链接或资源引用 |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `aq.qq.com`、`qun.qq.com`、`qzonestyle.gtimg.cn`、`sqimg.qq.com`、`vip.qq.com`、`zc.qq.com` | [im.qq.com](https://im.qq.com/download) | 官网链接或资源引用 |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `qq-web.cdn-go.cn`、`static-res.qq.com` | [im.qq.com](https://im.qq.com/index) | 官网链接或资源引用 |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `staticfile.qq.com` | [im.qq.com](https://im.qq.com/pcqq/index.shtml) | 官网链接或资源引用 |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `js.aq.qq.com` | [lol.qq.com](https://lol.qq.com/download.shtml) | 官网链接或资源引用 |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `i.qq.com`、`my.qzone.qq.com`、`qzone.qzone.qq.com`、`user.qzone.qq.com` | [qzone.qq.com](https://qzone.qq.com/) | 官网链接或资源引用 |
| [新浪账号 · SinaAccount](Surge/China/SinaAccount.list) | `i.sso.sina.com.cn`、`login.sina.com.cn` | [finance.sina.com.cn](https://finance.sina.com.cn) | 官网链接或资源引用 |
| [新浪新闻 · SinaNews](Surge/China/SinaNews.list) | `biz.finance.sina.com.cn`、`ent.sina.com.cn`、`i.finance.sina.com.cn`、`live.finance.sina.com.cn`、`search.sina.com.cn`、`tech.sina.com.cn`、`top.finance.sina.com.cn`、`video.sina.com.cn` | [finance.sina.com.cn](https://finance.sina.com.cn) | 官网链接或资源引用 |
| [新浪新闻 · SinaNews](Surge/China/SinaNews.list) | `vip.stock.finance.sina.com.cn`、`www.sina.com.cn` | [finance.sina.com.cn](https://finance.sina.com.cn) | 官网链接或资源引用 |
| [新浪新闻 · SinaNews](Surge/China/SinaNews.list) | `book.sina.com.cn`、`edu.sina.com.cn`、`help.sina.com.cn`、`m.sina.com.cn`、`mobile.sina.com.cn` | [news.sina.com.cn](https://news.sina.com.cn) | 官网链接或资源引用 |
| [腾讯共享服务 · Tencent](Surge/China/Tencent.list) | `www.tencent.com` | [exmail.qq.com](https://exmail.qq.com) | 官网链接或资源引用 |
| [腾讯共享服务 · Tencent](Surge/China/Tencent.list) | `dldir1.qq.com`、`downv6.qq.com`、`kf.qq.com`、`support.qq.com` | [im.qq.com](https://im.qq.com/download) | 官网链接或资源引用 |
| [腾讯共享服务 · Tencent](Surge/China/Tencent.list) | `down.qq.com` | [lol.qq.com](https://lol.qq.com/download.shtml) | 官网链接或资源引用 |
| [腾讯地图 · TencentMaps](Surge/China/TencentMaps.list) | `wemap.qq.com` | [lbs.qq.com](https://lbs.qq.com) | 官网链接或资源引用 |
| [腾讯地图 · TencentMaps](Surge/China/TencentMaps.list) | `industry.map.qq.com` | [lbs.qq.com](https://lbs.qq.com/service/webService/webServiceGuide/webServiceSearch) | 官网链接或资源引用 |
| [腾讯地图 · TencentMaps](Surge/China/TencentMaps.list) | `5gimg.map.qq.com`、`map.wap.qq.com` | [map.qq.com](https://map.qq.com) | 官网链接或资源引用 |
| [腾讯新闻 · TencentNews](Surge/China/TencentNews.list) | `www.qq.com` | [qq.com](https://qq.com/) | 官网链接或资源引用 |
| [vivo手机 · Vivo](Surge/China/Vivo.list) | `www.vivo.com.cn` | [www.vivo.com.cn](https://www.vivo.com.cn/) | 官方站点 |
| [vivo手机 · Vivo](Surge/China/Vivo.list) | `asia-exstatic-vivofs.vivo.com`、`portalstatic-cn.vivo.com`、`shop.vivo.com.cn`、`wwwresstatic.vivo.com.cn` | [www.vivo.com.cn](https://www.vivo.com.cn/) | 官网链接或资源引用 |
| [微信读书 · WeRead](Surge/China/WeRead.list) | `weread.qq.com` | [weread.qq.com](https://weread.qq.com/) | 官方站点 |
| [微信读书 · WeRead](Surge/China/WeRead.list) | `cdn.weread.qq.com`、`weread-1258476243.file.myqcloud.com`、`wfqqreader-1252317822.image.myqcloud.com` | [weread.qq.com](https://weread.qq.com/) | 官网链接或资源引用 |
| [迅雷 · Xunlei](Surge/China/Xunlei.list) | `help.xunlei.com`、`i.xunlei.com`、`mobile.xunlei.com`、`open.xunlei.com`、`video.xunlei.com`、`vip.xunlei.com` | [www.xunlei.com](https://www.xunlei.com/) | 官网链接或资源引用 |

### Cloud 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `bedrock-runtime.ap-northeast-1.amazonaws.com`、`bedrock-runtime.ap-northeast-2.amazonaws.com`、`bedrock-runtime.ap-northeast-3.amazonaws.com`、`bedrock-runtime.ap-south-1.amazonaws.com`、`bedrock-runtime.ap-south-2.amazonaws.com`、`bedrock-runtime.ap-southeast-1.amazonaws.com`、`bedrock-runtime.ap-southeast-2.amazonaws.com`、`bedrock-runtime.ca-central-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/bedrock.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `bedrock-runtime.eu-central-1.amazonaws.com`、`bedrock-runtime.eu-central-2.amazonaws.com`、`bedrock-runtime.eu-north-1.amazonaws.com`、`bedrock-runtime.eu-south-1.amazonaws.com`、`bedrock-runtime.eu-south-2.amazonaws.com`、`bedrock-runtime.eu-west-1.amazonaws.com`、`bedrock-runtime.eu-west-2.amazonaws.com`、`bedrock-runtime.eu-west-3.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/bedrock.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `bedrock-runtime.sa-east-1.amazonaws.com`、`bedrock-runtime.us-east-1.amazonaws.com`、`bedrock-runtime.us-east-2.amazonaws.com`、`bedrock-runtime.us-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/bedrock.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `ec2.af-south-1.amazonaws.com`、`ec2.ap-east-1.amazonaws.com`、`ec2.ap-east-2.amazonaws.com`、`ec2.ap-northeast-2.amazonaws.com`、`ec2.ap-northeast-3.amazonaws.com`、`ec2.ap-south-1.amazonaws.com`、`ec2.ap-south-2.amazonaws.com`、`ec2.ap-southeast-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ec2-service.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `ec2.ap-southeast-3.amazonaws.com`、`ec2.ap-southeast-4.amazonaws.com`、`ec2.ap-southeast-5.amazonaws.com`、`ec2.ap-southeast-6.amazonaws.com`、`ec2.ap-southeast-7.amazonaws.com`、`ec2.ca-central-1.amazonaws.com`、`ec2.ca-west-1.amazonaws.com`、`ec2.eu-central-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ec2-service.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `ec2.eu-central-2.amazonaws.com`、`ec2.eu-north-1.amazonaws.com`、`ec2.eu-south-1.amazonaws.com`、`ec2.eu-south-2.amazonaws.com`、`ec2.eu-west-1.amazonaws.com`、`ec2.eu-west-2.amazonaws.com`、`ec2.eu-west-3.amazonaws.com`、`ec2.il-central-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ec2-service.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `ec2.me-central-1.amazonaws.com`、`ec2.me-south-1.amazonaws.com`、`ec2.mx-central-1.amazonaws.com`、`ec2.sa-east-1.amazonaws.com`、`ec2.sa-west-1.amazonaws.com`、`ec2.us-east-2.amazonaws.com`、`ec2.us-west-1.amazonaws.com`、`ec2.us-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ec2-service.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `api.ecr.af-south-1.amazonaws.com`、`api.ecr.ap-east-1.amazonaws.com`、`api.ecr.ap-east-2.amazonaws.com`、`api.ecr.ap-northeast-1.amazonaws.com`、`api.ecr.ap-northeast-2.amazonaws.com`、`api.ecr.ap-northeast-3.amazonaws.com`、`api.ecr.ap-south-1.amazonaws.com`、`api.ecr.ap-south-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ecr.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `api.ecr.ap-southeast-1.amazonaws.com`、`api.ecr.ap-southeast-2.amazonaws.com`、`api.ecr.ap-southeast-3.amazonaws.com`、`api.ecr.ap-southeast-4.amazonaws.com`、`api.ecr.ap-southeast-5.amazonaws.com`、`api.ecr.ap-southeast-6.amazonaws.com`、`api.ecr.ap-southeast-7.amazonaws.com`、`api.ecr.ca-central-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ecr.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `api.ecr.ca-west-1.amazonaws.com`、`api.ecr.eu-central-1.amazonaws.com`、`api.ecr.eu-central-2.amazonaws.com`、`api.ecr.eu-north-1.amazonaws.com`、`api.ecr.eu-south-1.amazonaws.com`、`api.ecr.eu-south-2.amazonaws.com`、`api.ecr.eu-west-1.amazonaws.com`、`api.ecr.eu-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ecr.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `api.ecr.eu-west-3.amazonaws.com`、`api.ecr.il-central-1.amazonaws.com`、`api.ecr.me-central-1.amazonaws.com`、`api.ecr.me-south-1.amazonaws.com`、`api.ecr.mx-central-1.amazonaws.com`、`api.ecr.sa-east-1.amazonaws.com`、`api.ecr.sa-west-1.amazonaws.com`、`api.ecr.us-east-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ecr.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `api.ecr.us-east-2.amazonaws.com`、`api.ecr.us-west-1.amazonaws.com`、`api.ecr.us-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/ecr.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `s3.af-south-1.amazonaws.com`、`s3.ap-east-1.amazonaws.com`、`s3.ap-east-2.amazonaws.com`、`s3.ap-northeast-1.amazonaws.com`、`s3.ap-northeast-2.amazonaws.com`、`s3.ap-northeast-3.amazonaws.com`、`s3.ap-south-1.amazonaws.com`、`s3.ap-south-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/s3.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `s3.ap-southeast-1.amazonaws.com`、`s3.ap-southeast-2.amazonaws.com`、`s3.ap-southeast-3.amazonaws.com`、`s3.ap-southeast-4.amazonaws.com`、`s3.ap-southeast-5.amazonaws.com`、`s3.ap-southeast-6.amazonaws.com`、`s3.ap-southeast-7.amazonaws.com`、`s3.ca-central-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/s3.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `s3.ca-west-1.amazonaws.com`、`s3.eu-central-1.amazonaws.com`、`s3.eu-central-2.amazonaws.com`、`s3.eu-north-1.amazonaws.com`、`s3.eu-south-1.amazonaws.com`、`s3.eu-south-2.amazonaws.com`、`s3.eu-west-1.amazonaws.com`、`s3.eu-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/s3.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `s3.eu-west-3.amazonaws.com`、`s3.il-central-1.amazonaws.com`、`s3.me-central-1.amazonaws.com`、`s3.me-south-1.amazonaws.com`、`s3.mx-central-1.amazonaws.com`、`s3.sa-east-1.amazonaws.com`、`s3.sa-west-1.amazonaws.com`、`s3.us-east-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/s3.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `s3.us-east-2.amazonaws.com`、`s3.us-west-1.amazonaws.com`、`s3.us-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/s3.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `sts.af-south-1.amazonaws.com`、`sts.amazonaws.com`、`sts.ap-east-1.amazonaws.com`、`sts.ap-east-2.amazonaws.com`、`sts.ap-northeast-1.amazonaws.com`、`sts.ap-northeast-2.amazonaws.com`、`sts.ap-northeast-3.amazonaws.com`、`sts.ap-south-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/sts.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `sts.ap-south-2.amazonaws.com`、`sts.ap-southeast-1.amazonaws.com`、`sts.ap-southeast-2.amazonaws.com`、`sts.ap-southeast-3.amazonaws.com`、`sts.ap-southeast-4.amazonaws.com`、`sts.ap-southeast-5.amazonaws.com`、`sts.ap-southeast-6.amazonaws.com`、`sts.ap-southeast-7.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/sts.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `sts.ca-central-1.amazonaws.com`、`sts.ca-west-1.amazonaws.com`、`sts.eu-central-1.amazonaws.com`、`sts.eu-central-2.amazonaws.com`、`sts.eu-north-1.amazonaws.com`、`sts.eu-south-1.amazonaws.com`、`sts.eu-south-2.amazonaws.com`、`sts.eu-west-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/sts.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `sts.eu-west-2.amazonaws.com`、`sts.eu-west-3.amazonaws.com`、`sts.il-central-1.amazonaws.com`、`sts.me-central-1.amazonaws.com`、`sts.me-south-1.amazonaws.com`、`sts.mx-central-1.amazonaws.com`、`sts.sa-east-1.amazonaws.com`、`sts.sa-west-1.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/sts.html) | 官方网络清单或接口文档 |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `sts.us-east-1.amazonaws.com`、`sts.us-east-2.amazonaws.com`、`sts.us-west-1.amazonaws.com`、`sts.us-west-2.amazonaws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/general/latest/gr/sts.html) | 官方网络清单或接口文档 |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `oss-ap-northeast-1.aliyuncs.com`、`oss-ap-northeast-2.aliyuncs.com`、`oss-ap-southeast-1.aliyuncs.com`、`oss-ap-southeast-3.aliyuncs.com`、`oss-ap-southeast-5.aliyuncs.com`、`oss-ap-southeast-6.aliyuncs.com`、`oss-ap-southeast-7.aliyuncs.com`、`oss-ap-southeast-8.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints) | 官方网络清单或接口文档 |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `oss-cn-beijing.aliyuncs.com`、`oss-cn-chengdu.aliyuncs.com`、`oss-cn-guangzhou.aliyuncs.com`、`oss-cn-hangzhou.aliyuncs.com`、`oss-cn-heyuan.aliyuncs.com`、`oss-cn-hongkong.aliyuncs.com`、`oss-cn-huhehaote.aliyuncs.com`、`oss-cn-north-2-gov-1.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints) | 官方网络清单或接口文档 |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `oss-cn-qingdao.aliyuncs.com`、`oss-cn-shanghai.aliyuncs.com`、`oss-cn-shenzhen.aliyuncs.com`、`oss-cn-wuhan-lr.aliyuncs.com`、`oss-cn-wulanchabu.aliyuncs.com`、`oss-cn-zhangjiakou.aliyuncs.com`、`oss-cn-zhongwei.aliyuncs.com`、`oss-eu-central-1.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints) | 官方网络清单或接口文档 |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `oss-eu-west-1.aliyuncs.com`、`oss-eu-west-2.aliyuncs.com`、`oss-eu-west-3.aliyuncs.com`、`oss-me-east-1.aliyuncs.com`、`oss-na-south-1.aliyuncs.com`、`oss-rg-china-mainland.aliyuncs.com`、`oss-sa-east-1.aliyuncs.com`、`oss-us-east-1.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints) | 官方网络清单或接口文档 |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `oss-us-west-1.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints) | 官方网络清单或接口文档 |
| [百度智能云 · BaiduCloud](Surge/Cloud/BaiduCloud.list) | `login.bce.baidu.com` | [developer.baidu.com](https://developer.baidu.com/) | 官网链接或资源引用 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `assets.digitalocean.com` | [cloud.digitalocean.com](https://cloud.digitalocean.com) | 官网链接或资源引用 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `cloudsupport.digitalocean.com` | [docs.digitalocean.com](https://docs.digitalocean.com) | 官网链接或资源引用 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `marketplace.digitalocean.com` | [docs.digitalocean.com](https://docs.digitalocean.com/products/droplets/how-to/create/) | 官网链接或资源引用 |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `status.digitalocean.com`、`store.digitalocean.com` | [www.digitalocean.com](https://www.digitalocean.com) | 官网链接或资源引用 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `status.firebase.google.com` | [firebase.google.com](https://firebase.google.com/docs/cloud-messaging/network-configuration) | 官网链接或资源引用 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebaseinstallations.googleapis.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebase.googleapis.com`、`firebaseappcheck.googleapis.com`、`firebaseappdistribution.googleapis.com`、`firebaseapphosting.googleapis.com`、`firebasedatabase.googleapis.com`、`firebasedataconnect.googleapis.com`、`firebasehosting.googleapis.com`、`firebaseml.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebaserules.googleapis.com`、`firebasestorage.googleapis.com`、`identitytoolkit.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Cloud/FlyIO](Surge/Cloud/FlyIO.list) | `docs.fly.io` | [fly.io](https://fly.io) | 官网链接或资源引用 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `elements.heroku.com`、`help.heroku.com`、`signup.heroku.com` | [devcenter.heroku.com](https://devcenter.heroku.com) | 官网链接或资源引用 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `status.heroku.com` | [devcenter.heroku.com](https://devcenter.heroku.com/articles/platform-api-reference) | 官网链接或资源引用 |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `data.heroku.com`、`dataclips.heroku.com`、`id.heroku.com`、`www0.assets.heroku.com` | [www.heroku.com](https://www.heroku.com) | 官网链接或资源引用 |
| [Cloud/Hetzner](Surge/Cloud/Hetzner.list) | `cdn.hetzner.com`、`docs.hetzner.com`、`konsoleh.hetzner.com`、`robot.hetzner.com`、`status.hetzner.com`、`website-price-api.hetzner.com` | [www.hetzner.com](https://www.hetzner.com) | 官网链接或资源引用 |
| [华为云 · HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `account.huaweicloud.com`、`auth.huaweicloud.com`、`beian.huaweicloud.com`、`codearts.huaweicloud.com`、`developer.huaweicloud.com`、`devstation.developer.huaweicloud.com`、`mirrors.huaweicloud.com`、`reg.huaweicloud.com` | [support.huaweicloud.com](https://support.huaweicloud.com) | 官网链接或资源引用 |
| [华为云 · HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `status.service.huaweicloud.com` | [support.huaweicloud.com](https://support.huaweicloud.com) | 官网链接或资源引用 |
| [华为云 · HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `devcloud.cn-north-4.huaweicloud.com`、`edu.huaweicloud.com` | [www.huaweicloud.com](https://www.huaweicloud.com) | 官网链接或资源引用 |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `assets.linode.com`、`content.linode.com`、`login.linode.com`、`status.linode.com` | [www.linode.com](https://www.linode.com) | 官网链接或资源引用 |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `cli.netlify.com`、`developers.netlify.com`、`open-api.netlify.com` | [docs.netlify.com](https://docs.netlify.com) | 官网链接或资源引用 |
| [七牛云 · Qiniu](Surge/Cloud/Qiniu.list) | `developer-doc.qiniu.com`、`static.qiniu.com`、`support.qiniu.com` | [developer.qiniu.com](https://developer.qiniu.com/kodo/1671/region-endpoint-fq) | 官网链接或资源引用 |
| [Cloud/Railway](Surge/Cloud/Railway.list) | `backboard.railway.com`、`cms.railway.com`、`docs.railway.com`、`status.railway.com` | [railway.com](https://railway.com) | 官网链接或资源引用 |
| [Cloud/Render](Surge/Cloud/Render.list) | `docs.render.com` | [render.com](https://render.com) | 官网链接或资源引用 |
| [Cloud/Render](Surge/Cloud/Render.list) | `api-docs.render.com`、`status.render.com` | [render.com](https://render.com/docs/api) | 官网链接或资源引用 |
| [Cloud/Supabase](Surge/Cloud/Supabase.list) | `status.supabase.com` | [supabase.com](https://supabase.com/docs/reference/api/introduction) | 官网链接或资源引用 |
| [又拍云 · Upyun](Surge/Cloud/Upyun.list) | `help.upyun.com` | [www.upyun.com](https://www.upyun.com) | 官网链接或资源引用 |
| [Cloud/Vercel](Surge/Cloud/Vercel.list) | `assets.vercel.com` | [vercel.com](https://vercel.com) | 官网链接或资源引用 |
| [火山引擎 · Volcengine](Surge/Cloud/Volcengine.list) | `ark.volcengine.com`、`res.volccdn.com`、`signin.volcengine.com` | [www.volcengine.com](https://www.volcengine.com) | 官网链接或资源引用 |

### Developer 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [PHP依赖管理 · Composer](Surge/Developer/Composer.list) | `getcomposer.org` | [getcomposer.org](https://getcomposer.org/) | 官方站点 |
| [Debian系统 · Debian](Surge/Developer/Debian.list) | `www.debian.org` | [www.debian.org](https://www.debian.org/) | 官方站点 |
| [Debian系统 · Debian](Surge/Developer/Debian.list) | `cdimage.debian.org`、`salsa.debian.org`、`search.debian.org`、`wiki.debian.org` | [www.debian.org](https://www.debian.org/) | 官网链接或资源引用 |
| [Debian系统 · Debian](Surge/Developer/Debian.list) | `cloud.debian.org` | [www.debian.org](https://www.debian.org/distrib/) | 官网链接或资源引用 |
| [火狐浏览器 · Firefox](Surge/Developer/Firefox.list) | `www.firefox.com` | [www.firefox.com](https://www.firefox.com/) | 官方站点 |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `github-cloud.s3.amazonaws.com` | [docs.github.com](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) | 官方网络清单或接口文档 |
| [容器编排 · Kubernetes](Surge/Developer/Kubernetes.list) | `kubernetes.io` | [kubernetes.io](https://kubernetes.io/) | 官方站点 |
| [容器编排 · Kubernetes](Surge/Developer/Kubernetes.list) | `discuss.kubernetes.io` | [kubernetes.io](https://kubernetes.io/) | 官网链接或资源引用 |
| [容器编排 · Kubernetes](Surge/Developer/Kubernetes.list) | `dl.k8s.io`、`pkgs.k8s.io` | [kubernetes.io](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/) | 官方安装文档 |
| [Linux内核 · LinuxKernel](Surge/Developer/LinuxKernel.list) | `www.kernel.org` | [www.kernel.org](https://www.kernel.org/) | 官方站点 |
| [Linux内核 · LinuxKernel](Surge/Developer/LinuxKernel.list) | `cdn.kernel.org`、`docs.kernel.org`、`git.kernel.org`、`lore.kernel.org`、`mirrors.kernel.org`、`patchwork.kernel.org` | [www.kernel.org](https://www.kernel.org/) | 官网链接或资源引用 |
| [Mozilla开发者 · Mozilla](Surge/Developer/Mozilla.list) | `www.mozilla.org` | [www.mozilla.org](https://www.mozilla.org/en-US/) | 官方站点 |
| [Mozilla开发者 · Mozilla](Surge/Developer/Mozilla.list) | `bugzilla.mozilla.org`、`developer.mozilla.org`、`support.mozilla.org` | [www.mozilla.org](https://www.mozilla.org/en-US/) | 官网链接或资源引用 |
| [英伟达开发者 · NVIDIA](Surge/Developer/NVIDIA.list) | `developer.nvidia.com` | [developer.nvidia.com](https://developer.nvidia.com/) | 官方站点 |
| [英伟达开发者 · NVIDIA](Surge/Developer/NVIDIA.list) | `api-prod.nvidia.com`、`build.nvidia.com`、`catalog.ngc.nvidia.com`、`developer.download.nvidia.com`、`docs.nvidia.com`、`images.nvidia.com`、`learn.nvidia.com`、`webassets.nvidia.com` | [developer.nvidia.com](https://developer.nvidia.com/) | 官网链接或资源引用 |
| [英伟达开发者 · NVIDIA](Surge/Developer/NVIDIA.list) | `www.nvidia.com` | [developer.nvidia.com](https://developer.nvidia.com/) | 官网链接或资源引用 |
| [英伟达开发者 · NVIDIA](Surge/Developer/NVIDIA.list) | `developer.nvidia.cn` | [developer.nvidia.com](https://developer.nvidia.com/cuda-downloads) | 官网链接或资源引用 |
| [Node.js运行时 · NodeJS](Surge/Developer/NodeJS.list) | `nodejs.org` | [nodejs.org](https://nodejs.org/en/download) | 官方站点 |
| [PHP语言 · PHP](Surge/Developer/PHP.list) | `www.php.net` | [www.php.net](https://www.php.net/) | 官方站点 |
| [PHP语言 · PHP](Surge/Developer/PHP.list) | `downloads.php.net`、`wiki.php.net` | [www.php.net](https://www.php.net/) | 官网链接或资源引用 |
| [pnpm软件包管理 · PNPM](Surge/Developer/PNPM.list) | `pnpm.io` | [pnpm.io](https://pnpm.io/) | 官方站点 |
| [PHP软件包 · Packagist](Surge/Developer/Packagist.list) | `packagist.org` | [packagist.org](https://packagist.org/) | 官方站点 |
| [PHP软件包 · Packagist](Surge/Developer/Packagist.list) | `status.packagist.org` | [packagist.org](https://packagist.org/) | 官网链接或资源引用 |
| [深度学习框架 · PyTorch](Surge/Developer/PyTorch.list) | `pytorch.org` | [pytorch.org](https://pytorch.org/) | 官方站点 |
| [深度学习框架 · PyTorch](Surge/Developer/PyTorch.list) | `discuss.pytorch.org`、`docs.pytorch.org` | [pytorch.org](https://pytorch.org/) | 官网链接或资源引用 |
| [深度学习框架 · PyTorch](Surge/Developer/PyTorch.list) | `download.pytorch.org` | [pytorch.org](https://pytorch.org/get-started/locally/) | 官方安装文档 |
| [Python语言 · Python](Surge/Developer/Python.list) | `packaging.python.org` | [pypi.org](https://pypi.org) | 官网链接或资源引用 |
| [Python语言 · Python](Surge/Developer/Python.list) | `www.python.org` | [www.python.org](https://www.python.org/) | 官方站点 |
| [Python语言 · Python](Surge/Developer/Python.list) | `devguide.python.org`、`docs.python.org`、`peps.python.org`、`status.python.org`、`wiki.python.org` | [www.python.org](https://www.python.org/) | 官网链接或资源引用 |
| [Ruby语言 · Ruby](Surge/Developer/Ruby.list) | `www.ruby-lang.org` | [www.ruby-lang.org](https://www.ruby-lang.org/en/) | 官方站点 |
| [Ruby语言 · Ruby](Surge/Developer/Ruby.list) | `try.ruby-lang.org` | [www.ruby-lang.org](https://www.ruby-lang.org/en/) | 官网链接或资源引用 |
| [Ruby软件包 · RubyGems](Surge/Developer/RubyGems.list) | `rubygems.org` | [rubygems.org](https://rubygems.org/) | 官方站点 |
| [Ruby软件包 · RubyGems](Surge/Developer/RubyGems.list) | `guides.rubygems.org`、`status.rubygems.org` | [rubygems.org](https://rubygems.org/) | 官网链接或资源引用 |
| [机器学习框架 · TensorFlow](Surge/Developer/TensorFlow.list) | `www.tensorflow.org` | [www.tensorflow.org](https://www.tensorflow.org/) | 官方站点 |
| [机器学习框架 · TensorFlow](Surge/Developer/TensorFlow.list) | `discuss.tensorflow.org`、`js.tensorflow.org` | [www.tensorflow.org](https://www.tensorflow.org/) | 官网链接或资源引用 |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `ubuntu.com` | [ubuntu.com](https://ubuntu.com/) | 官方站点 |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `assets.ubuntu.com`、`cn.ubuntu.com`、`documentation.ubuntu.com` | [ubuntu.com](https://ubuntu.com/) | 官网链接或资源引用 |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `releases.ubuntu.com` | [ubuntu.com](https://ubuntu.com/download) | 官网链接或资源引用 |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `marketplace.visualstudio.com`、`vscode-sync-insiders.trafficmanager.net`、`vscode-sync.trafficmanager.net`、`vscode.download.prss.microsoft.com`、`vsmarketplacebadges.dev` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | 官方网络清单或接口文档 |
| [Yarn软件包管理 · Yarn](Surge/Developer/Yarn.list) | `yarnpkg.com` | [yarnpkg.com](https://yarnpkg.com/) | 官方站点 |

### Finance 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [中国农业银行 · ABC](Surge/Finance/ABC.list) | `app.abchina.com.cn`、`www.abchina.com.cn` | [www.abchina.com](https://www.abchina.com/cn/) | 官网链接或资源引用 |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `help.adyen.com` | [docs.adyen.com](https://docs.adyen.com/development-resources/live-endpoints/) | 官网链接或资源引用 |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `status.adyen.com` | [www.adyen.com](https://www.adyen.com) | 官网链接或资源引用 |
| [Finance/AlipayPlus](Surge/Finance/AlipayPlus.list) | `connect.alipayplus.com`、`docs.alipayplus.com` | [www.alipayplus.com](https://www.alipayplus.com/) | 官网链接或资源引用 |
| [中国银行 · BankOfChina](Surge/Finance/BankOfChina.list) | `csv2.bankofchina.com`、`pic.bankofchina.com`、`srh.bankofchina.com` | [www.bankofchina.com](https://www.bankofchina.com) | 官网链接或资源引用 |
| [交通银行 · BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `www.bankcomm.cn` | [www.bankcomm.com](https://www.bankcomm.com/BankCommSite/default.shtml) | 官网链接或资源引用 |
| [中国建设银行 · CCB](Surge/Finance/CCB.list) | `image3.ccb.com`、`image4.ccb.com`、`jp.ccb.com` | [www.ccb.com](https://www.ccb.com/cn/home/indexv3.html) | 官网链接或资源引用 |
| [中信银行 · CITIC](Surge/Finance/CITIC.list) | `open.citicbank.com` | [www.citicbank.com](https://www.citicbank.com/) | 官网链接或资源引用 |
| [中国民生银行 · CMBC](Surge/Finance/CMBC.list) | `e.cmbc.com.cn`、`en.cmbc.com.cn`、`pay.cmbc.com.cn` | [www.cmbc.com.cn](https://www.cmbc.com.cn/) | 官网链接或资源引用 |
| [招商银行 · ChinaMerchantsBank](Surge/Finance/ChinaMerchantsBank.list) | `images.cmbchina.com`、`map.cmbchina.com` | [www.cmbchina.com](https://www.cmbchina.com) | 官网链接或资源引用 |
| [中国工商银行 · ICBC](Surge/Finance/ICBC.list) | `v.icbc.com.cn` | [www.icbc.com.cn](https://www.icbc.com.cn) | 官网链接或资源引用 |
| [中国邮政储蓄银行 · PSBC](Surge/Finance/PSBC.list) | `s.psbc.com` | [www.psbc.com](https://www.psbc.com/cn/) | 官网链接或资源引用 |
| [Finance/Payoneer](Surge/Finance/Payoneer.list) | `pubs.payoneer.com` | [www.payoneer.com](https://www.payoneer.com) | 官网链接或资源引用 |
| [浦发银行 · SPDB](Surge/Finance/SPDB.list) | `download.spdb.com.cn` | [www.spdb.com.cn](https://www.spdb.com.cn/) | 官网链接或资源引用 |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `support.stripe.com` | [docs.stripe.com](https://docs.stripe.com) | 官网链接或资源引用 |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `status.stripe.com` | [stripe.com](https://stripe.com) | 官网链接或资源引用 |
| [中国银联 · UnionPay](Surge/Finance/UnionPay.list) | `open.unionpayintl.com` | [www.unionpayintl.com](https://www.unionpayintl.com) | 官网链接或资源引用 |
| [Finance/Wise](Surge/Finance/Wise.list) | `docs.wise.com`、`status.wise.com` | [wise.com](https://wise.com) | 官网链接或资源引用 |

### Food 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Food/JustEat](Surge/Food/JustEat.list) | `business.just-eat.co.uk`、`couriers.just-eat.co.uk`、`giftcards.just-eat.co.uk` | [www.just-eat.co.uk](https://www.just-eat.co.uk/) | 官网链接或资源引用 |
| [麦当劳中国 · McDonaldsChina](Surge/Food/McDonaldsChina.list) | `officiaweb-afd.mcdonalds.com.cn` | [www.mcdonalds.com.cn](https://www.mcdonalds.com.cn/) | 官网链接或资源引用 |
| [星巴克 · Starbucks](Surge/Food/Starbucks.list) | `www.shop.starbucks.com` | [www.starbucks.com](https://www.starbucks.com/) | 官网链接或资源引用 |
| [星巴克中国 · StarbucksChina](Surge/Food/StarbucksChina.list) | `bff.starbucks.com.cn` | [www.starbucks.com.cn](https://www.starbucks.com.cn/) | 官网链接或资源引用 |
| [食べログ · Tabelog](Surge/Food/Tabelog.list) | `help.tabelog.com`、`magazine.tabelog.com` | [tabelog.com](https://tabelog.com/) | 官网链接或资源引用 |

### Game 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Game/Faceit](Surge/Game/Faceit.list) | `cms.faceit-cdn.net` | [www.faceit.com](https://www.faceit.com) | 官网链接或资源引用 |
| [Game/FinalFantasyXIV](Surge/Game/FinalFantasyXIV.list) | `de.finalfantasyxiv.com`、`eu.finalfantasyxiv.com`、`fr.finalfantasyxiv.com`、`img.finalfantasyxiv.com`、`img2.finalfantasyxiv.com`、`jp.finalfantasyxiv.com`、`lds-img.finalfantasyxiv.com`、`starter-guide.finalfantasyxiv.com` | [na.finalfantasyxiv.com](https://na.finalfantasyxiv.com/lodestone/) | 官网链接或资源引用 |
| [Game/FinalFantasyXIV](Surge/Game/FinalFantasyXIV.list) | `store.finalfantasyxiv.com` | [na.finalfantasyxiv.com](https://na.finalfantasyxiv.com/lodestone/) | 官网链接或资源引用 |
| [Game/GeForceNow](Surge/Game/GeForceNow.list) | `pcs.geforcenow.com` | [play.geforcenow.com](https://play.geforcenow.com) | 官网链接或资源引用 |
| [Game/GuildWars2](Surge/Game/GuildWars2.list) | `buy.guildwars2.com`、`help.guildwars2.com`、`leaderboards.guildwars2.com` | [www.guildwars2.com](https://www.guildwars2.com) | 官网链接或资源引用 |
| [Game/HumbleBundle](Surge/Game/HumbleBundle.list) | `portal.humblebundle.com`、`support.humblebundle.com` | [www.humblebundle.com](https://www.humblebundle.com) | 官网链接或资源引用 |
| [osu! · Osu](Surge/Game/Osu.list) | `assets.ppy.sh`、`m1.ppy.sh`、`m2.ppy.sh`、`osx.ppy.sh`、`status.ppy.sh` | [osu.ppy.sh](https://osu.ppy.sh/home/download) | 官网链接或资源引用 |
| [Game/PUBG](Surge/Game/PUBG.list) | `documentation.pubg.com`、`playstationsupport.pubg.com`、`support.pubg.com`、`wstatic-prod.pubg.com`、`xboxsupport.pubg.com` | [www.pubg.com](https://www.pubg.com) | 官网链接或资源引用 |
| [Game/SquareEnix](Surge/Game/SquareEnix.list) | `static.square-enix-games.com`、`widgets.square-enix-games.com` | [www.square-enix-games.com](https://www.square-enix-games.com) | 官网链接或资源引用 |
| [蒸汽平台 · SteamChina](Surge/Game/SteamChina.list) | `help.steamchina.com` | [store.steamchina.com](https://store.steamchina.com/) | 官网链接或资源引用 |
| [Game/TapTap](Surge/Game/TapTap.list) | `developer.taptap.io` | [www.taptap.io](https://www.taptap.io/) | 官网链接或资源引用 |

### Google 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Google/Accounts](Surge/Google/Accounts.list) | `myactivity.google.com` | [support.google.com](https://support.google.com/youtube/answer/2524549) | 官网链接或资源引用 |
| [Google/Accounts](Surge/Google/Accounts.list) | `people.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Accounts](Surge/Google/Accounts.list) | `admin.googleapis.com`、`vault.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [安卓系统 · Android](Surge/Google/Android.list) | `developer.android.google.cn` | [developers.google.cn](https://developers.google.cn/identity/protocols/oauth2/web-server?hl=zh-cn) | 官网链接或资源引用 |
| [安卓系统 · Android](Surge/Google/Android.list) | `android-safebrowsing.google.com`、`android.apis.google.com`、`android.com`、`android.googleapis.com`、`androidmanagement.googleapis.com`、`connectivitycheck.android.com`、`device-provisioning.googleapis.com`、`ota-cache1.googlezip.net` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [安卓系统 · Android](Surge/Google/Android.list) | `ota-cache3.googlezip.net`、`ota.googlezip.net` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [安卓系统 · Android](Surge/Google/Android.list) | `www.android.com` | [www.android.com](https://www.android.com/) | 官方站点 |
| [安卓系统 · Android](Surge/Google/Android.list) | `developer.android.com`、`source.android.com` | [www.android.com](https://www.android.com/) | 官网链接或资源引用 |
| [安卓系统 · Android](Surge/Google/Android.list) | `androiddeveloperidstatus.googleapis.com`、`androiddeviceprovisioning.googleapis.com`、`androidenterprise.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Docs](Surge/Google/Docs.list) | `script.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [谷歌浏览器 · Chrome](Surge/Google/Chrome.list) | `developer.chrome.google.cn` | [developers.google.cn](https://developers.google.cn/identity/protocols/oauth2/web-server?hl=zh-cn) | 官网链接或资源引用 |
| [谷歌浏览器 · Chrome](Surge/Google/Chrome.list) | `chromereporting-pa.googleapis.com` | [support.google.com](https://support.google.com/chrome/a/answer/6350036?hl=en) | 官方网络清单或接口文档 |
| [谷歌浏览器 · Chrome](Surge/Google/Chrome.list) | `chromewebstore.google.com` | [www.google.com](https://www.google.com/chrome/) | 官网链接或资源引用 |
| [谷歌浏览器 · Chrome](Surge/Google/Chrome.list) | `chromemanagement.googleapis.com`、`chromepolicy.googleapis.com`、`chromeuxreport.googleapis.com`、`chromewebstore.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Cloud](Surge/Google/Cloud.list) | `bigquery.googleapis.com`、`bigqueryconnection.googleapis.com`、`bigquerydatapolicy.googleapis.com`、`bigquerydatatransfer.googleapis.com`、`bigqueryreservation.googleapis.com`、`cloudasset.googleapis.com`、`cloudbilling.googleapis.com`、`cloudbuild.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Cloud](Surge/Google/Cloud.list) | `clouddeploy.googleapis.com`、`cloudfunctions.googleapis.com`、`cloudidentity.googleapis.com`、`cloudkms.googleapis.com`、`cloudresourcemanager.googleapis.com`、`cloudscheduler.googleapis.com`、`cloudshell.googleapis.com`、`cloudsupport.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Cloud](Surge/Google/Cloud.list) | `cloudtasks.googleapis.com`、`compute.googleapis.com`、`dns.googleapis.com`、`language.googleapis.com`、`speech.googleapis.com`、`storage.googleapis.com`、`storagebatchoperations.googleapis.com`、`storagetransfer.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Cloud](Surge/Google/Cloud.list) | `vision.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Cloud](Surge/Google/Cloud.list) | `docs.cloud.google.cn` | [developers.google.cn](https://developers.google.cn/identity/protocols/oauth2/web-server?hl=zh-cn) | 官网链接或资源引用 |
| [Google/Developers](Surge/Google/Developers.list) | `colab.research.google.com` | [www.tensorflow.org](https://www.tensorflow.org/) | 官网链接或资源引用 |
| [Google/Developers](Surge/Google/Developers.list) | `me.developers.google.com` | [cloud.google.com](https://cloud.google.com/) | 官网链接或资源引用 |
| [Google/Developers](Surge/Google/Developers.list) | `code.google.com`、`console.developers.google.com` | [developers.google.com](https://developers.google.com/identity/openid-connect/openid-connect) | 官网链接或资源引用 |
| [Google/Developers](Surge/Google/Developers.list) | `codelabs.developers.google.com` | [developers.google.com](https://developers.google.com/workspace/drive/api/reference/rest/v3) | 官网链接或资源引用 |
| [Google/Developers](Surge/Google/Developers.list) | `issuetracker.google.com` | [developers.google.com](https://developers.google.com/youtube/iframe_api_reference) | 官网链接或资源引用 |
| [Google/Docs](Surge/Google/Docs.list) | `forms.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Drive](Surge/Google/Drive.list) | `driveactivity.googleapis.com`、`drivelabels.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/FCM](Surge/Google/FCM.list) | `fcmconnection.googleapis.com` | [knowledge.workspace.google.com](https://knowledge.workspace.google.com/admin/drive/drive-and-sites-firewall-and-proxy-settings?hl=en) | 官方网络清单或接口文档 |
| [Google/FCM](Surge/Google/FCM.list) | `fcmdata.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Gmail](Surge/Google/Gmail.list) | `gmailpostmastertools.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Maps](Surge/Google/Maps.list) | `addressvalidation.googleapis.com`、`aerialview.googleapis.com`、`airquality.googleapis.com`、`areainsights.googleapis.com`、`cbks0.google.com`、`cbks0.googleapis.com`、`cbks1.google.com`、`cbks1.googleapis.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [Google/Maps](Surge/Google/Maps.list) | `cbks2.google.com`、`cbks2.googleapis.com`、`cbks3.google.com`、`cbks3.googleapis.com`、`fleetengine.googleapis.com`、`geo0.ggpht.com`、`geo1.ggpht.com`、`geo2.ggpht.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [Google/Maps](Surge/Google/Maps.list) | `geo3.ggpht.com`、`keyhole-pa.googleapis.com`、`khm.google.com`、`khm.googleapis.com`、`khm0.google.com`、`khm0.googleapis.com`、`khm1.google.com`、`khm1.googleapis.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [Google/Maps](Surge/Google/Maps.list) | `khmdb0.google.com`、`khmdb0.googleapis.com`、`khmdb1.google.com`、`khmdb1.googleapis.com`、`khms0.google.com`、`khms0.googleapis.com`、`khms1.google.com`、`khms1.googleapis.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [Google/Maps](Surge/Google/Maps.list) | `khms2.google.com`、`khms2.googleapis.com`、`khms3.google.com`、`khms3.googleapis.com`、`mapsmobilesdks-pa.googleapis.com`、`mapsplatformdatasets.googleapis.com`、`mapsresources-pa.googleapis.com`、`places.googleapis.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [Google/Maps](Surge/Google/Maps.list) | `pollen.googleapis.com`、`roads.googleapis.com`、`routeoptimization.googleapis.com`、`routes.googleapis.com`、`solar.googleapis.com`、`streetviewpixels-pa.googleapis.com`、`tile.googleapis.com`、`weather.googleapis.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [Google/Meet](Surge/Google/Meet.list) | `hangouts.googleapis.com` | [knowledge.workspace.google.com](https://knowledge.workspace.google.com/admin/meet/prepare-your-network-for-meet-meetings-and-live-streams?hl=en) | 官方网络清单或接口文档 |
| [Google/Meet](Surge/Google/Meet.list) | `meet.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Drive](Surge/Google/Drive.list) | `one.google.com` | [one.google.com](https://one.google.com/) | 官网链接或资源引用 |
| [Google/Play](Surge/Google/Play.list) | `androidpublisher.googleapis.com`、`playcustomapp.googleapis.com`、`playdeveloperreporting.googleapis.com`、`playgrouping.googleapis.com`、`playintegrity.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Search](Surge/Google/Search.list) | `search.google.com`、`status.search.google.com` | [developers.google.com](https://developers.google.com/search/docs/appearance/translated-results) | 官网链接或资源引用 |
| [Google/Search](Surge/Google/Search.list) | `www.google.ae` | [www.google.ae](https://www.google.ae/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.at` | [www.google.at](https://www.google.at/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.be` | [www.google.be](https://www.google.be/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.ca` | [www.google.ca](https://www.google.ca/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.ch` | [www.google.ch](https://www.google.ch/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.id` | [www.google.co.id](https://www.google.co.id/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.il` | [www.google.co.il](https://www.google.co.il/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.in` | [www.google.co.in](https://www.google.co.in/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.kr` | [www.google.co.kr](https://www.google.co.kr/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.nz` | [www.google.co.nz](https://www.google.co.nz/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.th` | [www.google.co.th](https://www.google.co.th/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.ve` | [www.google.co.ve](https://www.google.co.ve/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.co.za` | [www.google.co.za](https://www.google.co.za/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.ar` | [www.google.com.ar](https://www.google.com.ar/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.au` | [www.google.com.au](https://www.google.com.au/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.br` | [www.google.com.br](https://www.google.com.br/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.co` | [www.google.com.co](https://www.google.com.co/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.eg` | [www.google.com.eg](https://www.google.com.eg/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.mx` | [www.google.com.mx](https://www.google.com.mx/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.my` | [www.google.com.my](https://www.google.com.my/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.ng` | [www.google.com.ng](https://www.google.com.ng/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.ph` | [www.google.com.ph](https://www.google.com.ph/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.pk` | [www.google.com.pk](https://www.google.com.pk/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.sa` | [www.google.com.sa](https://www.google.com.sa/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.sg` | [www.google.com.sg](https://www.google.com.sg/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.tr` | [www.google.com.tr](https://www.google.com.tr/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.tw` | [www.google.com.tw](https://www.google.com.tw/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.com.vn` | [www.google.com.vn](https://www.google.com.vn/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.cz` | [www.google.cz](https://www.google.cz/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.de` | [www.google.de](https://www.google.de/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.dk` | [www.google.dk](https://www.google.dk/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.es` | [www.google.es](https://www.google.es/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.fi` | [www.google.fi](https://www.google.fi/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.fr` | [www.google.fr](https://www.google.fr/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.gr` | [www.google.gr](https://www.google.gr/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.ie` | [www.google.ie](https://www.google.ie/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.it` | [www.google.it](https://www.google.it/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.nl` | [www.google.nl](https://www.google.nl/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.no` | [www.google.no](https://www.google.no/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.pl` | [www.google.pl](https://www.google.pl/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.pt` | [www.google.pt](https://www.google.pt/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.ro` | [www.google.ro](https://www.google.ro/) | 地区入口跳转到 Google 搜索 |
| [Google/Search](Surge/Google/Search.list) | `www.google.se` | [www.google.se](https://www.google.se/) | 地区入口跳转到 Google 搜索 |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `lh3.ggpht.com`、`lh3.googleusercontent.com`、`lh4.ggpht.com`、`lh4.googleusercontent.com`、`lh5.ggpht.com`、`lh5.googleusercontent.com`、`lh6.ggpht.com`、`lh6.googleusercontent.com` | [developers.google.com](https://developers.google.com/maps/domains) | 官方网络清单或接口文档 |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `inputtools.google.com` | [knowledge.workspace.google.com](https://knowledge.workspace.google.com/admin/drive/drive-and-sites-firewall-and-proxy-settings?hl=en) | 官方网络清单或接口文档 |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `www.gstatic.com` | [knowledge.workspace.google.com](https://knowledge.workspace.google.com/admin/meet/prepare-your-network-for-meet-meetings-and-live-streams?hl=en) | 官方网络清单或接口文档 |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `clients2.googleusercontent.com`、`tools.google.com`、`update.googleapis.com` | [support.google.com](https://support.google.com/chrome/a/answer/6350036?hl=en) | 官方网络清单或接口文档 |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `ajax.googleapis.com`、`apis.google.com`、`clients1.google.com`、`clients2.google.com`、`clients3.google.com`、`clients4.google.com`、`clients5.google.com`、`clients6.google.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `connectivitycheck.gstatic.com`、`dl-ssl.google.com`、`dl.google.com`、`notifications.google.com`、`ogs.google.com`、`pki.google.com`、`safebrowsing.google.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [Google/Wallet](Surge/Google/Wallet.list) | `payments.google.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [Google/Wallet](Surge/Google/Wallet.list) | `walletobjects.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `workspace.google.com` | [cloud.google.com](https://cloud.google.com/) | 官网链接或资源引用 |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `groups.google.com` | [developers.google.com](https://developers.google.com/speed/public-dns/docs/doh) | 官网链接或资源引用 |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `knowledge.workspace.google.com` | [developers.google.com](https://developers.google.com/workspace/drive/api/guides/limits) | 官网链接或资源引用 |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `apps.google.com` | [knowledge.workspace.google.com](https://knowledge.workspace.google.com/admin/meet/prepare-your-network-for-meet-meetings-and-live-streams?hl=en) | 官方网络清单或接口文档 |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `edu.google.com` | [www.google.com](https://www.google.com/chromebook/) | 官网链接或资源引用 |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `classroom.googleapis.com`、`cloudsearch.googleapis.com`、`keep.googleapis.com`、`tasks.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |

### Knowledge 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Knowledge/Wikimedia](Surge/Knowledge/Wikimedia.list) | `wikimediafoundation.org`、`www.wikibooks.org`、`www.wikifunctions.org`、`www.wikiquote.org`、`www.wikiversity.org`、`www.wikivoyage.org`、`www.wiktionary.org` | [www.wikipedia.org](https://www.wikipedia.org) | 官网链接或资源引用 |

### Logistics 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [中华邮政 · ChunghwaPost](Surge/Logistics/ChunghwaPost.list) | `member.post.gov.tw` | [www.post.gov.tw](https://www.post.gov.tw/) | 官网链接或资源引用 |
| [Logistics/FedEx](Surge/Logistics/FedEx.list) | `developer.fedex.com`、`www.office.fedex.com` | [www.fedex.com](https://www.fedex.com/en-us/tracking.html) | 官网链接或资源引用 |
| [日本邮便 · JapanPost](Surge/Logistics/JapanPost.list) | `map.japanpost.jp`、`www.int-mypage.post.japanpost.jp`、`www.japanpost.jp`、`www.life-support.post.japanpost.jp`、`www.shop.post.japanpost.jp` | [www.post.japanpost.jp](https://www.post.japanpost.jp/) | 官网链接或资源引用 |
| [快递100 · Kuaidi100](Surge/Logistics/Kuaidi100.list) | `cdn.kuaidi100.com`、`wx.kuaidi100.com` | [www.kuaidi100.com](https://www.kuaidi100.com/) | 官网链接或资源引用 |
| [皇家邮政 · RoyalMail](Surge/Logistics/RoyalMail.list) | `help.royalmail.com`、`shop.royalmail.com` | [www.royalmail.com](https://www.royalmail.com/) | 官网链接或资源引用 |
| [佐川急便 · Sagawa](Surge/Logistics/Sagawa.list) | `www.e-service.sagawa-exp.co.jp`、`www2.sagawa-exp.co.jp` | [www.sagawa-exp.co.jp](https://www.sagawa-exp.co.jp/) | 官网链接或资源引用 |
| [新加坡邮政 · SingPost](Surge/Logistics/SingPost.list) | `shop.singpost.com` | [www.singpost.com](https://www.singpost.com/) | 官网链接或资源引用 |
| [Logistics/UPS](Surge/Logistics/UPS.list) | `developer.ups.com` | [developer.ups.com](https://developer.ups.com/api/reference?loc=en_US) | 官方开发或帮助站点 |
| [美国邮政 · USPS](Surge/Logistics/USPS.list) | `gateway.usps.com`、`store.usps.com` | [www.usps.com](https://www.usps.com/) | 官网链接或资源引用 |
| [雅玛多 · Yamato](Surge/Logistics/Yamato.list) | `business.kuronekoyamato.co.jp` | [www.kuronekoyamato.co.jp](https://www.kuronekoyamato.co.jp/) | 官网链接或资源引用 |
| [韵达快递 · Yunda](Surge/Logistics/Yunda.list) | `open.yundaex.com`、`wcdn.yundaex.com` | [www.yundaex.com](https://www.yundaex.com/) | 官网链接或资源引用 |
| [中通快递 · ZTO](Surge/Logistics/ZTO.list) | `en.zto.com` | [www.zto.com](https://www.zto.com/) | 官网链接或资源引用 |

### Media 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [AcFun 弹幕视频网 · AcFun](Surge/Media/AcFun.list) | `ali-imgs.acfun.cn`、`ali-safety-video.acfun.cn`、`imgs.aixifan.com`、`member.acfun.cn`、`message.acfun.cn`、`tx-free-imgs.acfun.cn`、`tx-free-imgs2.acfun.cn`、`tx-safety-video.acfun.cn` | [www.acfun.cn](https://www.acfun.cn) | 官网链接或资源引用 |
| [Media/BritBox](Surge/Media/BritBox.list) | `help.britbox.com`、`watch.britbox.com` | [www.britbox.com](https://www.britbox.com) | 官网链接或资源引用 |
| [央视网 · CCTV](Surge/Media/CCTV.list) | `p1.img.cctvpic.com`、`p2.img.cctvpic.com`、`p3.img.cctvpic.com`、`p4.img.cctvpic.com`、`p5.img.cctvpic.com`、`search.cctv.com`、`www.cctv.com` | [tv.cctv.com](https://tv.cctv.com) | 官网链接或资源引用 |
| [Media/Channel4](Surge/Media/Channel4.list) | `all4nav.channel4.com`、`fonts.channel4.com` | [www.channel4.com](https://www.channel4.com) | 官网链接或资源引用 |
| [Media/Dailymotion](Surge/Media/Dailymotion.list) | `developer.dailymotion.com` | [www.dailymotion.com](https://www.dailymotion.com/) | 官网链接或资源引用 |
| [Media/DiscoveryPlus](Surge/Media/DiscoveryPlus.list) | `auth.discoveryplus.com`、`help.discoveryplus.com`、`lightning.discoveryplus.com` | [www.discoveryplus.com](https://www.discoveryplus.com) | 官网链接或资源引用 |
| [抖音 · Douyin](Surge/Media/Douyin.list) | `lf-developer-cdn.open-douyin.com` | [open.douyin.com](https://open.douyin.com/) | 官网链接或资源引用 |
| [Media/ESPN](Surge/Media/ESPN.list) | `cdn.espn.com`、`dcf.espn.com`、`fan.api.espn.com` | [www.espn.com](https://www.espn.com/watch/) | 官网链接或资源引用 |
| [Media/FOD](Surge/Media/FOD.list) | `i.fod.fujitv.co.jp` | [fod.fujitv.co.jp](https://fod.fujitv.co.jp) | 官网链接或资源引用 |
| [Media/Fubo](Surge/Media/Fubo.list) | `assets-imgx.fubo.tv`、`imgs.fubo.tv`、`support.fubo.tv` | [www.fubo.tv](https://www.fubo.tv/) | 官网链接或资源引用 |
| [Media/Hotstar](Surge/Media/Hotstar.list) | `help.hotstar.com`、`secure-media.hotstar.com` | [www.hotstar.com](https://www.hotstar.com) | 官网链接或资源引用 |
| [Media/ITVX](Surge/Media/ITVX.list) | `app.10ft.itv.com`、`assets.fe.itv.com`、`ovp.itv.com` | [www.itv.com](https://www.itv.com) | 官网链接或资源引用 |
| [Media/Jellyfin](Surge/Media/Jellyfin.list) | `status.jellyfin.org` | [jellyfin.org](https://jellyfin.org/downloads/) | 官网链接或资源引用 |
| [Media/Kick](Surge/Media/Kick.list) | `assets.kick.com`、`dev.kick.com`、`files.kick.com`、`help.kick.com`、`shop.kick.com`、`static.kick.com`、`streamer.kick.com` | [kick.com](https://kick.com/) | 官网链接或资源引用 |
| [Media/LineTV](Surge/Media/LineTV.list) | `help.linetv.tw`、`img.linetv.tw`、`static.linetv.tw` | [www.linetv.tw](https://www.linetv.tw) | 官网链接或资源引用 |
| [Media/MyTVSuper](Surge/Media/MyTVSuper.list) | `assets.mytvsuper.com` | [www.mytvsuper.com](https://www.mytvsuper.com) | 官网链接或资源引用 |
| [Media/ParamountPlus](Surge/Media/ParamountPlus.list) | `help.paramountplus.com` | [www.paramountplus.com](https://www.paramountplus.com) | 官网链接或资源引用 |
| [Media/Peacock](Surge/Media/Peacock.list) | `rango.id.a.peacocktv.com`、`rango.id.f.peacocktv.com`、`rango.id.peacocktv.com`、`sas.a.peacocktv.com`、`sas.f.peacocktv.com`、`sas.peacocktv.com` | [www.peacocktv.com](https://www.peacocktv.com) | 官网链接或资源引用 |
| [Media/Philo](Surge/Media/Philo.list) | `help.philo.com`、`kenny-s.cdn-cf.philo.com`、`prod-s.cdn-cf.philo.com`、`static-us-east-2-fastly-a.www.philo.com` | [www.philo.com](https://www.philo.com/) | 官网链接或资源引用 |
| [Media/Pluto](Surge/Media/Pluto.list) | `support.pluto.tv` | [pluto.tv](https://pluto.tv) | 官网链接或资源引用 |
| [腾讯视频 · TencentVideo](Surge/Media/TencentVideo.list) | `film.qq.com`、`puui.qpic.cn`、`tv.puui.qpic.cn`、`vfiles.gtimg.cn`、`vm.gtimg.cn`、`vmmp.qpic.cn` | [v.qq.com](https://v.qq.com/channel/movie) | 官网链接或资源引用 |
| [Media/Tubi](Surge/Media/Tubi.list) | `canvas-bridge.tubitv.com`、`canvas-bridge02.tubitv.com`、`canvas.tubitv.com`、`mcdn.tubitv.com`、`md0.tubitv.com` | [tubitv.com](https://tubitv.com) | 官网链接或资源引用 |
| [Media/UNext](Surge/Media/UNext.list) | `sidecar.unext.jp` | [video.unext.jp](https://video.unext.jp) | 官网链接或资源引用 |
| [Media/Viki](Surge/Media/Viki.list) | `clsp.viki.com`、`support.viki.com` | [www.viki.com](https://www.viki.com) | 官网链接或资源引用 |
| [Media/Wowow](Surge/Media/Wowow.list) | `my.wowow.co.jp`、`support.wowow.co.jp`、`wod.wowow.co.jp` | [www.wowow.co.jp](https://www.wowow.co.jp) | 官网链接或资源引用 |
| [央视频 · Yangshipin](Surge/Media/Yangshipin.list) | `sapi.yangshipin.cn` | [www.yangshipin.cn](https://www.yangshipin.cn) | 官网链接或资源引用 |
| [Media/YouTube](Surge/Media/YouTube.list) | `youtubeanalytics.googleapis.com`、`youtubereporting.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |

### Microsoft 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `signup.live.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `mysignins.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-authenticator-app) | 官网链接或资源引用 |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `entra.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-mfaserver-deploy) | 官网链接或资源引用 |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `adf.azure.com`、`api.azrbac.mspim.azure.com`、`appmanagement.activedirectory.microsoft.com`、`catalogapi.azure.com`、`cosmos.azure.com`、`dev.azure.com`、`elm.iga.azure.com`、`functions.azure.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/azure-portal/azure-portal-safelist-urls) | 官方网络清单或接口文档 |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `main.prod.marketplacedataprovider.azure.com`、`shell.azure.com`、`ux.console.azure.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/azure-portal/azure-portal-safelist-urls) | 官方网络清单或接口文档 |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `azuremarketplace.microsoft.com` | [www.microsoft.com](https://www.microsoft.com/) | 官网链接或资源引用 |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `tse1.mm.bing.net` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `business.bing.com`、`r.bing.com`、`th.bing.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `mscrl.microsoft.com`、`oneocsp.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [微软安全防护 · Defender](Surge/Microsoft/Defender.list) | `checkappexec.microsoft.com`、`data-edge.smartscreen.microsoft.com`、`definitionupdates.microsoft.com`、`nav-edge.smartscreen.microsoft.com`、`ping-edge.smartscreen.microsoft.com`、`wdcp.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Edge](Surge/Microsoft/Edge.list) | `config.edge.skype.com`、`edgepasskeysenclave.microsoft.com`、`edgeservices.bing.com`、`msedge.api.cdp.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Support](Surge/Microsoft/Support.list) | `docs.microsoft.com`、`msdn.microsoft.com`、`technet.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [微软资讯 · MSN](Surge/Microsoft/MSN.list) | `api.msn.com`、`assets.msn.com`、`ntp.msn.com`、`staticview.msn.com`、`windows.msn.com`、`www.msn.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `o15.officeredir.microsoft.com`、`officepreviewredir.microsoft.com`、`officeredir.microsoft.com`、`r.office.microsoft.com`、`shellprod.msocdn.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `clients.config.office.net`、`substrate.office.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `blobs.officehome.msocdn.com`、`officehomeblobs.blob.core.windows.net` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `storage.live.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `cdn.onenote.net` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/PowerPlatform](Surge/Microsoft/PowerPlatform.list) | `api.admin.powerplatform.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/power-platform/admin/online-requirements) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `uhf.microsoft.com` | [account.microsoft.com](https://account.microsoft.com/) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `download.visualstudio.microsoft.com` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | 官方网络清单或接口文档 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `ajax.aspnetcdn.com`、`aka.ms`、`apis.live.net`、`g.live.com`、`go.microsoft.com`、`www.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `developer.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/gaming/gdk/docs/services/multiplayer/matchmaking/live-matchmaking-overview) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `wcpstatic.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/deployment/update/windows-update-troubleshooting) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `marketplace.microsoft.com` | [support.microsoft.com](https://support.microsoft.com/en-us/onedrive) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `appsource.microsoft.com` | [www.microsoft.com](https://www.microsoft.com/) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `cdn-dynmedia-1.microsoft.com` | [www.microsoft.com](https://www.microsoft.com/en-us/microsoft-365/) | 官网链接或资源引用 |
| [微软应用商店 · Store](Surge/Microsoft/Store.list) | `displaycatalog.mp.microsoft.com`、`licensing.mp.microsoft.com`、`livetileedge.dsx.mp.microsoft.com`、`storecatalogrevocation.storequality.microsoft.com`、`storeedgefd.dsx.mp.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [微软应用商店 · Store](Surge/Microsoft/Store.list) | `apps.microsoft.com` | [www.microsoft.com](https://www.microsoft.com/en-us/software-download/windows11) | 官网链接或资源引用 |
| [Microsoft/Teams](Surge/Microsoft/Teams.list) | `statics.teams.cdn.live.net` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `to-do.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `visualstudio.microsoft.com` | [support.microsoft.com](https://support.microsoft.com/en-us/onedrive) | 官网链接或资源引用 |
| [Windows 系统服务 · Windows](Surge/Microsoft/Windows.list) | `adl.windows.com`、`fs.microsoft.com`、`inference.location.live.net`、`ipv6.msftconnecttest.com`、`www.msftconnecttest.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |

### Music 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Music/Audible](Surge/Music/Audible.list) | `help.audible.com` | [www.audible.com](https://www.audible.com) | 官网链接或资源引用 |
| [Music/Audiomack](Surge/Music/Audiomack.list) | `api.audiomack.com`、`i.audiomack.com` | [audiomack.com](https://audiomack.com) | 官网链接或资源引用 |
| [Music/Castbox](Surge/Music/Castbox.list) | `helpcenter.castbox.fm`、`s3.castbox.fm` | [castbox.fm](https://castbox.fm) | 官网链接或资源引用 |
| [Music/Genie](Surge/Music/Genie.list) | `member.genie.co.kr`、`pay.genie.co.kr` | [www.genie.co.kr](https://www.genie.co.kr) | 官网链接或资源引用 |
| [Music/IHeart](Surge/Music/IHeart.list) | `i.iheart.com` | [www.iheart.com](https://www.iheart.com) | 官网链接或资源引用 |
| [Music/Kugou](Surge/Music/Kugou.list) | `download.kugou.com`、`m3ws.kugou.com` | [www.kugou.com](https://www.kugou.com) | 官网链接或资源引用 |
| [Music/Melon](Surge/Music/Melon.list) | `info.melon.com`、`static.melon.co.kr`、`ticket.melon.com` | [www.melon.com](https://www.melon.com) | 官网链接或资源引用 |
| [Music/Mixcloud](Surge/Music/Mixcloud.list) | `thumbnailer.mixcloud.com`、`waveform.mixcloud.com` | [www.mixcloud.com](https://www.mixcloud.com) | 官网链接或资源引用 |
| [Music/Mixcloud](Surge/Music/Mixcloud.list) | `help.mixcloud.com` | [www.mixcloud.com](https://www.mixcloud.com/developers/) | 官网链接或资源引用 |
| [Music/PocketCasts](Surge/Music/PocketCasts.list) | `support.pocketcasts.com` | [pocketcasts.com](https://pocketcasts.com) | 官网链接或资源引用 |
| [Music/Qobuz](Surge/Music/Qobuz.list) | `help.qobuz.com` | [www.qobuz.com](https://www.qobuz.com) | 官网链接或资源引用 |
| [Music/Ximalaya](Surge/Music/Ximalaya.list) | `fdfs.xmcdn.com`、`s1.xmcdn.com` | [www.ximalaya.com](https://www.ximalaya.com) | 官网链接或资源引用 |

### Network 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Network/AliDNS](Surge/Network/AliDNS.list) | `www.alidns.com` | [www.alidns.com](https://www.alidns.com/) | 官方站点 |
| [Network/NIST](Surge/Network/NIST.list) | `time-b-g.nist.gov`、`time-b-wwv.nist.gov`、`time-c-b.nist.gov`、`time-c-g.nist.gov`、`time-c-wwv.nist.gov`、`time-d-b.nist.gov`、`time-d-g.nist.gov`、`time-d-wwv.nist.gov` | [tf.nist.gov](https://tf.nist.gov/tf-cgi/servers.cgi) | 官方授时节点 |
| [Network/NIST](Surge/Network/NIST.list) | `time-e-b.nist.gov`、`time-e-g.nist.gov`、`time-e-wwv.nist.gov`、`time-f-g.nist.gov` | [tf.nist.gov](https://tf.nist.gov/tf-cgi/servers.cgi) | 官方授时节点 |
| [Network/NTPPool](Surge/Network/NTPPool.list) | `0.ch.pool.ntp.org`、`ch.pool.ntp.org` | [www.ntppool.org](https://www.ntppool.org/en/use.html) | 官方网络清单或接口文档 |
| [Network/Quad9](Surge/Network/Quad9.list) | `docs.quad9.net` | [docs.quad9.net](https://docs.quad9.net/services/) | 官方开发或帮助站点 |
| [Network/Quad9](Surge/Network/Quad9.list) | `www.quad9.net` | [www.quad9.net](https://www.quad9.net/service/service-addresses-and-features/) | 官方开发或帮助站点 |

### Productivity 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [百度网盘 · BaiduPan](Surge/Productivity/BaiduPan.list) | `pcsdata.baidu.com` | [yun.baidu.com](https://yun.baidu.com/union/) | 官网链接或资源引用 |
| [Proton协作与存储 · Proton](Surge/Productivity/Proton.list) | `calendar.proton.me`、`drive.proton.me`、`meet.proton.me`、`pass.proton.me`、`status.proton.me`、`wallet.proton.me` | [proton.me](https://proton.me/support/what-is-difference-between-proton-domains) | 官网链接或资源引用 |

### PublicService 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [中国气象局 · CMA](Surge/PublicService/CMA.list) | `weather.cma.cn` | [www.cma.gov.cn](https://www.cma.gov.cn/) | 官网链接或资源引用 |
| [加拿大政府 · GovCA](Surge/PublicService/GovCA.list) | `open.canada.ca` | [www.canada.ca](https://www.canada.ca/en.html) | 官网链接或资源引用 |
| [我的E政府 · GovTW](Surge/PublicService/GovTW.list) | `ws.www.gov.tw` | [www.gov.tw](https://www.gov.tw/) | 官网链接或资源引用 |
| [香港天文台 · HKO](Surge/PublicService/HKO.list) | `maps.weather.gov.hk` | [www.hko.gov.hk](https://www.hko.gov.hk/en/index.html) | 官网链接或资源引用 |
| [新加坡HealthHub · HealthHubSG](Surge/PublicService/HealthHubSG.list) | `cdn.healthhub.sg`、`ch-api.healthhub.sg`、`support.healthhub.sg` | [www.healthhub.sg](https://www.healthhub.sg/) | 官网链接或资源引用 |
| [国家医疗保障局 · HealthcareCN](Surge/PublicService/HealthcareCN.list) | `cap.nhsa.gov.cn` | [www.nhsa.gov.cn](https://www.nhsa.gov.cn/) | 官网链接或资源引用 |
| [国家移民管理局 · ImmigrationCN](Surge/PublicService/ImmigrationCN.list) | `en.nia.gov.cn` | [www.nia.gov.cn](https://www.nia.gov.cn/) | 官网链接或资源引用 |
| [江苏政务服务 · JiangsuGov](Surge/PublicService/JiangsuGov.list) | `pintai3.jszwfw.gov.cn`、`ydzt.jszwfw.gov.cn` | [www.jszwfw.gov.cn](https://www.jszwfw.gov.cn/) | 官网链接或资源引用 |
| [新加坡LifeSG · LifeSG](Surge/PublicService/LifeSG.list) | `assets.life.gov.sg` | [www.life.gov.sg](https://www.life.gov.sg/) | 官网链接或资源引用 |
| [英国国家医疗服务 · NHS](Surge/PublicService/NHS.list) | `assets.nhs.uk` | [www.nhs.uk](https://www.nhs.uk/) | 官网链接或资源引用 |
| [中央气象台 · NMC](Surge/PublicService/NMC.list) | `image.nmc.cn` | [www.nmc.cn](https://www.nmc.cn/) | 官网链接或资源引用 |
| [上海一网通办 · ShanghaiGov](Surge/PublicService/ShanghaiGov.list) | `cdn.shanghai.gov.cn`、`mail.shanghai.gov.cn` | [www.shanghai.gov.cn](https://www.shanghai.gov.cn/) | 官网链接或资源引用 |
| [新加坡 Singpass · Singpass](Surge/PublicService/Singpass.list) | `developer.singpass.gov.sg` | [www.singpass.gov.sg](https://www.singpass.gov.sg/) | 官网链接或资源引用 |
| [国家社会保险公共服务平台 · SocialInsurance](Surge/PublicService/SocialInsurance.list) | `downloads.12333.gov.cn` | [www.12333.gov.cn](https://www.12333.gov.cn/) | 官网链接或资源引用 |
| [中国天气网 · WeatherChina](Surge/PublicService/WeatherChina.list) | `e.weather.com.cn`、`pi.weather.com.cn` | [www.weather.com.cn](https://www.weather.com.cn/) | 官网链接或资源引用 |

### Shopping 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Shopping/Costco](Surge/Shopping/Costco.list) | `gdx-assets.costco.com`、`mobilecontent.costco.com` | [www.costco.com](https://www.costco.com) | 官网链接或资源引用 |
| [当当网 · Dangdang](Surge/Shopping/Dangdang.list) | `static.dangdang.com` | [www.dangdang.com](https://www.dangdang.com) | 官网链接或资源引用 |
| [Shopping/Etsy](Surge/Shopping/Etsy.list) | `help.etsy.com`、`i.etsystatic.com` | [www.etsy.com](https://www.etsy.com) | 官网链接或资源引用 |
| [Shopping/Lazada](Surge/Shopping/Lazada.list) | `acs-m.lazada.co.th`、`cart.lazada.co.th`、`helpcenter.lazada.co.th`、`member.lazada.co.th`、`my.lazada.co.th` | [www.lazada.co.th](https://www.lazada.co.th) | 官网链接或资源引用 |
| [Shopping/Lazada](Surge/Shopping/Lazada.list) | `acs-m.lazada.sg`、`cart.lazada.sg`、`helpcenter.lazada.sg`、`home.lazada.sg`、`member.lazada.sg`、`my.lazada.sg` | [www.lazada.sg](https://www.lazada.sg) | 官网链接或资源引用 |
| [Shopping/Mercari](Surge/Shopping/Mercari.list) | `auth.mercari.com`、`help.jp.mercari.com`、`static.jp.mercari.com` | [jp.mercari.com](https://jp.mercari.com/) | 官网链接或资源引用 |
| [Shopping/Mercari](Surge/Shopping/Mercari.list) | `status.mercari.com` | [www.mercari.com](https://www.mercari.com/) | 官网链接或资源引用 |
| [什么值得买 · SMZDM](Surge/Shopping/SMZDM.list) | `avatarimg.smzdm.com`、`m.smzdm.com`、`qnam.smzdm.com`、`res.smzdm.com`、`static.smzdm.com` | [www.smzdm.com](https://www.smzdm.com) | 官网链接或资源引用 |
| [苏宁易购 · Suning](Surge/Shopping/Suning.list) | `pay.suning.com`、`search.suning.com`、`shop.suning.com`、`shopping.suning.com`、`talk8.suning.com`、`vip.suning.com` | [www.suning.com](https://www.suning.com) | 官网链接或资源引用 |
| [唯品会 · Vipshop](Surge/Shopping/Vipshop.list) | `mlogin.vip.com` | [m.vip.com](https://m.vip.com) | 官网链接或资源引用 |
| [唯品会 · Vipshop](Surge/Shopping/Vipshop.list) | `captcha.vip.com`、`common.vip.com` | [www.vip.com](https://www.vip.com) | 官网链接或资源引用 |
| [Shopping/Walmart](Surge/Shopping/Walmart.list) | `business.walmart.com` | [www.walmart.com](https://www.walmart.com) | 官网链接或资源引用 |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `cart.ebay.co.uk`、`signin.ebay.co.uk`、`signup.ebay.co.uk` | [www.ebay.co.uk](https://www.ebay.co.uk) | 官网链接或资源引用 |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `signup.ebay.com` | [www.ebay.com](https://www.ebay.com) | 官网链接或资源引用 |

### Social 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Social/Element](Surge/Social/Element.list) | `customer.element.io`、`docs.element.io`、`packages.element.io`、`static.element.io`、`status.element.io` | [element.io](https://element.io/download) | 官网链接或资源引用 |
| [Social/Kakao](Surge/Social/Kakao.list) | `developers.kakao.com` | [developers.kakao.com](https://developers.kakao.com/docs/latest/en/kakaologin/rest-api) | 官方开发或帮助站点 |
| [Social/Matrix](Surge/Social/Matrix.list) | `spec.matrix.org`、`status.matrix.org` | [matrix.org](https://matrix.org/) | 官网链接或资源引用 |
| [Social/Viber](Surge/Social/Viber.list) | `developers.viber.com` | [developers.viber.com](https://developers.viber.com/docs/api/rest-bot-api/) | 官方开发或帮助站点 |
| [Social/Viber](Surge/Social/Viber.list) | `help.viber.com`、`support.viber.com`、`www.forbusiness.viber.com` | [www.viber.com](https://www.viber.com/en/download/) | 官网链接或资源引用 |
| [Social/Webex](Surge/Social/Webex.list) | `help.webex.com` | [help.webex.com](https://help.webex.com/en-us/article/WBX000028782/Network-Requirements-for-Webex-Services) | 官方开发或帮助站点 |
| [Social/Whereby](Surge/Social/Whereby.list) | `docs.whereby.com` | [whereby.com](https://whereby.com/) | 官网链接或资源引用 |

### SpeedTest 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [SpeedTest/MLab](Surge/SpeedTest/MLab.list) | `www.measurementlab.net` | [speed.measurementlab.net](https://speed.measurementlab.net) | 官网链接或资源引用 |
| [SpeedTest/Ookla](Surge/SpeedTest/Ookla.list) | `b.cdnst.net` | [www.speedtest.net](https://www.speedtest.net) | 官网链接或资源引用 |
| [SpeedTest/SpeedtestCN](Surge/SpeedTest/SpeedtestCN.list) | `forge.speedtest.cn`、`tisu-api-v3.speedtest.cn`、`tisu-api.speedtest.cn` | [www.speedtest.cn](https://www.speedtest.cn) | 官网链接或资源引用 |

### Transit 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [京港地铁 · BJMTR](Surge/Transit/BJMTR.list) | `cdnwww.mtr.bj.cn` | [www.mtr.bj.cn](https://www.mtr.bj.cn/) | 官网链接或资源引用 |
| [一嗨租车 · EHi](Surge/Transit/EHi.list) | `en.1hai.cn`、`externalimage.1hai.cn` | [www.1hai.cn](https://www.1hai.cn/) | 官网链接或资源引用 |
| [货拉拉 · Huolala](Surge/Transit/Huolala.list) | `open.huolala.cn` | [www.huolala.cn](https://www.huolala.cn/) | 官网链接或资源引用 |
| [JR 东日本 · JREast](Surge/Transit/JREast.list) | `shopping.jreast.co.jp` | [www.jreast.co.jp](https://www.jreast.co.jp/) | 官网链接或资源引用 |
| [JR 西日本 · JRWest](Surge/Transit/JRWest.list) | `app.tabi-wester.westjr.co.jp`、`srh.westjr.co.jp`、`www.train-guide.westjr.co.jp` | [www.westjr.co.jp](https://www.westjr.co.jp/) | 官网链接或资源引用 |
| [纽约大都会运输署 · MTA](Surge/Transit/MTA.list) | `consist.mta.info` | [www.mta.info](https://www.mta.info/) | 官网链接或资源引用 |
| [荷兰铁路 · NS](Surge/Transit/NS.list) | `ocp.ns.nl`、`static-ns-nl-data.fep-p.cla.ns.nl` | [www.ns.nl](https://www.ns.nl/) | 官网链接或资源引用 |
| [英国国家铁路 · NationalRail](Surge/Transit/NationalRail.list) | `images.nationalrail.co.uk` | [www.nationalrail.co.uk](https://www.nationalrail.co.uk/) | 官网链接或资源引用 |
| [奥地利联邦铁路 · OeBB](Surge/Transit/OeBB.list) | `image-service.web.oebb.at`、`shop.oebb.at` | [www.oebb.at](https://www.oebb.at/) | 官网链接或资源引用 |
| [台湾高铁 · THSR](Surge/Transit/THSR.list) | `jp.thsrc.com.tw` | [www.thsrc.com.tw](https://www.thsrc.com.tw/) | 官网链接或资源引用 |
| [伦敦交通局 · TfL](Surge/Transit/TfL.list) | `accounts.tfl.gov.uk`、`www.tfl.gov.uk` | [oyster.tfl.gov.uk](https://oyster.tfl.gov.uk/) | 官网链接或资源引用 |
| [Transit/Zipcar](Surge/Transit/Zipcar.list) | `media2.zipcar.com` | [www.zipcar.com](https://www.zipcar.com/) | 官网链接或资源引用 |

### Travel 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Travel/Agoda](Surge/Travel/Agoda.list) | `cdn6.agoda.net` | [www.agoda.com](https://www.agoda.com/) | 官网链接或资源引用 |
| [Booking.com · Booking](Surge/Travel/Booking.list) | `business.booking.com` | [www.booking.com](https://www.booking.com/) | 官网链接或资源引用 |
| [Travel/Hostelworld](Surge/Travel/Hostelworld.list) | `prod.static-assets.hostelworld.com`、`signup.hostelworld.com` | [www.hostelworld.com](https://www.hostelworld.com/) | 官网链接或资源引用 |
| [Hotels.com · Hotels](Surge/Travel/Hotels.list) | `id.hotels.com`、`jp.hotels.com` | [www.hotels.com](https://www.hotels.com/) | 官网链接或资源引用 |
| [马蜂窝 · Mafengwo](Surge/Travel/Mafengwo.list) | `passport.mafengwo.cn` | [m.mafengwo.cn](https://m.mafengwo.cn/) | 官网链接或资源引用 |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `hotel.qunar.com`、`i.qunar.com`、`order.qunar.com`、`qimgs.qunarzz.com`、`s.qunarzz.com`、`user.qunar.com`、`zt.dujia.qunar.com` | [train.qunar.com](https://train.qunar.com/) | 官网链接或资源引用 |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `q.qunarzz.com`、`qunarzz.com`、`simg4.qunarzz.com` | [www.qunar.com](https://www.qunar.com/) | 官网链接或资源引用 |
| [同程旅行 · Tongcheng](Surge/Travel/Tongcheng.list) | `app.ly.com`、`member.ly.com` | [www.ly.com](https://www.ly.com/) | 官网链接或资源引用 |
| [Trip.com · TripCom](Surge/Travel/TripCom.list) | `id.trip.com`、`jp.trip.com`、`my.trip.com` | [www.trip.com](https://www.trip.com/hotels/) | 官网链接或资源引用 |
| [途家 · Tujia](Surge/Travel/Tujia.list) | `staticfile.tujia.com` | [www.tujia.com](https://www.tujia.com/) | 官网链接或资源引用 |

## v2.0 旗舰应用补全（海外服务与公共 DNS IP）

全部条目均经 Google DoH 与第一方权威 NS/官方页面核验，剔除广告跟踪域、第三方租户域与已失效域名。

| 规则文件 | 匹配范围 | 核对依据 | 说明 |
| --- | --- | --- | --- |
| [Social/X](Surge/Social/X.list) | `*.twttr.com`、`*.twttr.net`、`*.pscp.tv`、`*.periscope.tv`、`*.twitter.jp`、`*.twitterinc.com`、`*.twitterstat.us`、`*.tweetdeck.com`、`*.vine.co`、`*.cms-twdigitalassets.com`、`*.twitter.biz` | [x.com](https://x.com/) | X / Twitter 官方主域、短链、Periscope、TweetDeck、Vine 与静态资源域（NS twtrdns.net / DoH 核验） |
| [Social/Discord](Surge/Social/Discord.list) | `*.discord.co`、`*.discord.design`、`*.discord.dev`、`*.discord.gift`、`*.discord.gifts`、`*.discord.new`、`*.discord.store`、`*.discord.tools`、`*.discordstatus.com`、`*.dis.gd`、`*.discordsays.com`、`discord-attachments-uploads-prd.storage.googleapis.com` | [discord.com](https://discord.com/) | Discord 官方应用域、状态页、短链、活动与 GCS 附件上传域（Cloudflare NS / DoH 核验） |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.fbsbx.com`、`*.fb.watch`、`*.fb.gg`、`*.fbcdn.com`、`*.oculus.com`、`*.oculuscdn.com`、`*.workplace.com`、`meta.com`、`www.meta.com`、`auth.meta.com` | [www.facebook.com](https://www.facebook.com/) | Meta / Facebook 官方短链、媒体 CDN、Oculus、Workplace 与主站入口（a.ns.facebook.com / DoH 核验） |
| [Social/Instagram](Surge/Social/Instagram.list) | `*.ig.me`、`*.igsonar.com` | [www.instagram.com](https://www.instagram.com/) | Instagram 短链与媒体诊断域（a.ns.instagram.com / a.ns.facebook.com 核验） |
| [Social/WhatsApp](Surge/Social/WhatsApp.list) | `*.whatsapp.biz`、`*.whatsapp.org`、`*.whatsapp.tv` | [www.whatsapp.com](https://www.whatsapp.com/) | WhatsApp 商业与官方辅助域（a.ns.whatsapp.net / a.ns.facebook.com 核验） |
| [Social/Reddit](Surge/Social/Reddit.list) | `*.redditinc.com`、`*.redditblog.com`、`*.redditstatus.com`、`*.reddituploads.com`、`reddit.app.link` | [www.reddit.com](https://www.reddit.com/) | Reddit 官方公司站、博客、状态页、上传与 App 深度链接（DoH 核验） |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.telegram.dog`、`*.telegram.space`、`*.graph.org`、`*.legra.ph`、`*.contest.com` | [telegram.org](https://telegram.org/) | Telegram 官方辅助域、Telegra.ph 镜像与竞赛站（解析至 Telegram 官方网段 149.154.160.0/20） |
| [Social/LINE](Surge/Social/LINE.list) | `*.line-cdn.net`、`*.lin.ee`、`*.linecorp.com`、`*.linefriends.com`、`*.line.naver.jp` | [line.me](https://line.me/) | LINE 官方 CDN、短链、母公司站、Friends 商城与 Naver 接入域（DoH 核验） |
| [Social/Snapchat](Surge/Social/Snapchat.list) | `*.snapchat.com`、`*.sc-cdn.net`、`*.snap.com`、`*.snapkit.com`、`*.snap-dev.net`、`*.sc-static.net`、`*.sc-gw.com`、`*.sc-jpl.com`、`*.sc-prod.net` | [www.snapchat.com](https://www.snapchat.com/) | Snapchat 与 Snap 官方应用域、CDN、Snap Kit 及媒体静态资源（DoH 核验） |
| [Social/LinkedIn](Surge/Social/LinkedIn.list) | `*.slideshare.net` | [www.linkedin.com](https://www.linkedin.com/) | LinkedIn 旗下 SlideShare 演示文稿平台（DoH 核验） |
| [Social/Pinterest](Surge/Social/Pinterest.list) | `*.pinterest.jp`、`*.pinterest.co.uk`、`*.pinterest.de`、`*.pinterest.fr`、`*.pinterest.ca`、`*.pinterest.es`、`*.pinterest.it`、`*.pinterest.com.au` | [www.pinterest.com](https://www.pinterest.com/) | Pinterest 全球主要国家地区官方域名（DoH 核验） |
| [Social/Signal](Surge/Social/Signal.list) | `*.whispersystems.org` | [signal.org](https://signal.org/) | Signal 原官方域名 Whisper Systems（DoH 核验） |
| [Media/YouTube](Surge/Media/YouTube.list) | `*.yt.be`、`*.youtubeeducation.com`、`*.youtubegaming.com`、`*.youtubego.com`、`*.youtube-ui.l.google.com`、`yt4.ggpht.com` | [www.youtube.com](https://www.youtube.com/) | YouTube 短链、教育/游戏/Go 衍生域、UI 接口与头像 CDN（DoH 核验） |
| [Media/Netflix](Surge/Media/Netflix.list) | `*.netflix.ca`、`*.netflix.com.au`、`*.netflixinvestor.com`、`*.netflixtechblog.com`、`*.netflixstudios.com` | [www.netflix.com](https://www.netflix.com/) | Netflix 地区站、制片厂、技术博客与投资者关系域（DoH 核验） |
| [Media/Spotify](Surge/Media/Spotify.list) | `*.spoti.fi`、`*.pscdn.co`、`*.spotify.design`、`*.spotifycdn.net`、`*.spotifycharts.com`、`*.spotifycodes.com`、`*.spotifyforbrands.com`、`*.spotifyjobs.com`、`*.byspotify.com`、`*.tospotify.com` | [open.spotify.com](https://open.spotify.com/) | Spotify 官方短链、CDN、榜单、Spotify Codes 与品牌域（NS1 p07.nsone.net / DoH 核验） |
| [Media/Twitch](Surge/Media/Twitch.list) | `*.twitch.com`、`*.twitchsvc.net`、`*.ext-twitch.tv`、`*.live-video.net` | [www.twitch.tv](https://www.twitch.tv/) | Twitch 官方域名、扩展、后台服务与 IVS 直播流域（DoH 核验） |
| [Media/TikTok](Surge/Media/TikTok.list) | `*.tiktokv.us`、`*.tiktokv.eu`、`*.tiktokcdn-eu.com`、`*.tiktokw.us`、`*.tiktokw.eu`、`*.tik-tokapi.com`、`*.ttwstatic.com`、`*.musical.ly`、`*.ibytedtos.com`、`*.ibyteimg.com`、`*.ipstatp.com`、`*.byteoversea.com`、`*.muscdn.com`、`*.sgpstatp.com`、`*.sgsnssdk.com`、`*.isnssdk.com` | [www.tiktok.com](https://www.tiktok.com/) | TikTok 海外版多区域 API、视频流 CDN、静态资源与 Musical.ly 历史域（DoH 核验） |
| [Media/PrimeVideo](Surge/Media/PrimeVideo.list) | `*.aiv-cdn.net`、`*.aiv-delivery.net`、`*.pv-cdn.net`、`*.amazonvideo.com`、`atv-ps.amazon.com`、`atv-ps-eu.amazon.com`、`atv-ps-fe.amazon.com`、`atv-ext.amazon.com`、`atv-ext-eu.amazon.com`、`atv-ext-fe.amazon.com`、`avodmp4s3ww-a.akamaihd.net` | [www.primevideo.com](https://www.primevideo.com/) | Amazon Prime Video 视频流 CDN、分发节点与多区播放接口（DoH 核验） |
| [Media/DisneyPlus](Surge/Media/DisneyPlus.list) | `*.disney.com`、`*.disney.io`、`*.disneystreaming.com`、`*.dssedge.com`、`*.starott.com`、`*.starplus.com`、`cdn.registerdisney.go.com` | [www.disneyplus.com](https://www.disneyplus.com/) | Disney+ 官方域名、流媒体边缘节点、Star+ 与账号注册 CDN（NS1 p09.nsone.net / DoH 核验） |
| [Media/DisneyPlayback](Surge/Media/DisneyPlayback.list) | `*.bamgrid.com`、`*.dssott.com` | [www.disneyplus.com](https://www.disneyplus.com/) | Disney Streaming 统一播放鉴权与媒体分发域（bamgrid / dssott，DoH 核验） |
| [Media/HBO](Surge/Media/HBO.list) | `*.hbo.com`、`*.hbogo.com`、`*.hbonow.com`、`*.hbogoasia.com`、`*.hbogoasia.hk`、`*.hbomaxcdn.com`、`*.maxgo.com`、`*.discomax.com`、`*.cinemax.com`、`*.wbd.com` | [www.max.com](https://www.max.com/) | HBO / Max 全球及亚洲版主域、视频 CDN、Cinemax 与华纳兄弟探索集团域（DoH 核验） |
| [Media/Hulu](Surge/Media/Hulu.list) | `*.hulu.tv`、`*.hulustream.com` | [www.hulu.com](https://www.hulu.com/) | Hulu 美区视频流分发与短域（DoH 核验） |
| [Media/HuluJP](Surge/Media/HuluJP.list) | `*.hulu.jp`、`*.hjholdings.tv`、`*.hjholdings.jp`、`*.happyon.jp`、`*.streaks.jp` | [www.hulu.jp](https://www.hulu.jp/) | Hulu 日本（HJ Holdings）官网、媒体 CDN 与流媒体播放域（DoH 核验） |
| [Game/PlayStation](Surge/Game/PlayStation.list) | `*.sonyentertainmentnetwork.com`、`*.playstation.org`、`*.sie.com` | [www.playstation.com](https://www.playstation.com/) | Sony Interactive Entertainment 与 PSN 官方账户服务域（DoH 核验） |
| [Game/Xbox](Surge/Game/Xbox.list) | `*.xboxab.com`、`*.xboxab.net`、`*.xboxgamepass.com`、`*.xboxgamestudios.com`、`*.xboxstudios.com`、`*.gamepass.com`、`*.bethsoft.com`、`*.bethesda.net`、`*.forzamotorsport.net`、`*.halowaypoint.com` | [www.xbox.com](https://www.xbox.com/) | Xbox Game Pass、Xbox Game Studios、Bethesda、Forza 与 Halo 官方域（Azure DNS / DoH 核验） |
| [Game/Nintendo](Surge/Game/Nintendo.list) | `*.nintendo.eu`、`*.nintendo.co.uk`、`*.nintendo.de`、`*.nintendo.fr`、`*.nintendo.es`、`*.nintendo.it`、`*.nintendo.nl`、`*.nintendo.com.au`、`*.nintendo.com.hk`、`*.nintendo.co.kr`、`*.nintendo.tw`、`*.nintendowifi.net`、`*.nintendo-europe.com`、`*.nintendoswitch.com`、`*.nintendoswitch.net` | [www.nintendo.com](https://www.nintendo.com/) | 任天堂欧美日港台韩澳各地区官网、Switch 与 Wi-Fi 联机域（DoH 核验） |
| [Game/EpicGames](Surge/Game/EpicGames.list) | `*.epicgames.net`、`*.fab.com`、`*.quixel.com`、`*.sketchfab.com`、`*.artstation.com`、`*.easy.ac`、`*.eac-cdn.com` | [www.epicgames.com](https://www.epicgames.com/) | Epic Games 旗下 Fab、Quixel、Sketchfab、ArtStation 与 Easy Anti-Cheat 域（DoH 核验） |
| [Game/RiotGames](Surge/Game/RiotGames.list) | `*.riotcdn.com`、`*.pvp.net`、`*.lolesports.com`、`*.rgpub.io`、`*.valorantesports.com`、`*.playruneterra.com` | [www.riotgames.com](https://www.riotgames.com/) | Riot Games 官方 CDN、PvP 网络、电竞官网与符文之地域（DoH 核验） |
| [Game/Blizzard](Surge/Game/Blizzard.list) | `*.blz-contentstack.com`、`*.diablo3.com`、`*.diablo4.com`、`*.hearthstone.com`、`*.heroesofthestorm.com`、`*.playoverwatch.com`、`*.starcraft.com`、`*.starcraft2.com`、`*.worldofwarcraft.com`、`*.overwatch.com` | [www.blizzard.com](https://www.blizzard.com/) | 暴雪娱乐旗下暗黑、炉石、守望先锋、星际、魔兽官网与内容分发域（DoH 核验） |
| [Game/EA](Surge/Game/EA.list) | `*.origin.com`、`*.eaplay.com`、`*.easports.com`、`*.tnt-ea.com`、`*.bioware.com`、`*.dice.se`、`*.respawn.com`、`*.popcap.com`、`*.thesims.com`、`*.battlefield.com`、`*.apexlegends.com` | [www.ea.com](https://www.ea.com/) | EA 旗下 Origin、EA Play、EA Sports、BioWare、DICE、Respawn、PopCap 与核心游戏官网（DoH 核验） |
| [Game/Ubisoft](Surge/Game/Ubisoft.list) | `*.uplay.com` | [www.ubisoft.com](https://www.ubisoft.com/) | 育碧 Uplay 官方域名（DoH 核验） |
| [Game/Roblox](Surge/Game/Roblox.list) | `*.robloxlabs.com`、`*.rbx.com`、`*.rbxinfra.net` | [www.roblox.com](https://www.roblox.com/) | Roblox 基础设施、短域与实验室域（nspx1.roblox.com / DoH 核验） |
| [米哈游国际服（原神/星铁/绝区零） · HoYoverse](Surge/Game/HoYoverse.list) | `*.hoyoverse.com`、`*.hoyolab.com`、`*.hoyo.link`、`*.honkaiimpact3.com`、`*.zenlesszonezero.com` | [www.hoyoverse.com](https://www.hoyoverse.com/) | HoYoverse 国际服主域、HoYoLAB、短链与崩坏3/绝区零国际服域（DoH 核验） |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `*.cloudflare.net`、`*.cloudflareclient.com`、`*.cloudflarestatus.com`、`*.cloudflareaccess.com`、`*.warp.plus` | [www.cloudflare.com](https://www.cloudflare.com/) | Cloudflare 官方基础设施、Zero Trust Access、WARP 客户端与状态页（不含第三方租户域，DoH 核验） |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `*.awsstatic.com`、`*.aws.dev`、`*.awsapps.com`、`portal.aws.amazon.com`、`health.aws.amazon.com`、`status.aws.amazon.com`、`s3.amazonaws.com` | [aws.amazon.com](https://aws.amazon.com/) | AWS 控制台静态资源、应用入口、状态页与 S3/STS 端点（DoH 核验） |
| [Productivity/Figma](Surge/Productivity/Figma.list) | `*.fig.ma`、`*.figma.site` | [www.figma.com](https://www.figma.com/) | Figma 短链与 Figma Sites 官方域（DoH 核验） |
| [Productivity/Zoom](Surge/Productivity/Zoom.list) | `*.zoomgov.com`、`*.zoomcdn.com`、`*.zm.me` | [zoom.us](https://zoom.us/) | Zoom 政府版、静态 CDN 与短链（DoH 核验） |
| [Productivity/Dropbox](Surge/Productivity/Dropbox.list) | `*.db.tt`、`*.dropboxbusiness.com`、`*.dropboxforum.com`、`*.dropboxmail.com` | [www.dropbox.com](https://www.dropbox.com/) | Dropbox 短链、企业版、社区与邮件通知域（DoH 核验） |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `*.slackb.com`、`*.slack-redir.net`、`*.slack-core.com`、`*.slack-msgs.com`、`*.slackhq.com`、`*.slackstatus.com` | [slack.com](https://slack.com/) | Slack 官方短域、跳转、核心消息与状态页（DoH 核验） |
| [Microsoft/Edge](Surge/Microsoft/Edge.list) | `*.msedge.net`、`*.microsoftedge.com`、`*.microsoftedgeinsider.com` | [www.microsoft.com](https://www.microsoft.com/edge) | Microsoft Edge 浏览器核心边缘节点、官网与 Insider 预览版（ns1.msedge.net / DoH 核验） |
| [Apple/AppleTV](Surge/Apple/AppleTV.list) | `play-edge.itunes.apple.com`、`hls-amt.itunes.apple.com`、`np-edge.itunes.apple.com` | [tv.apple.com](https://tv.apple.com/) | Apple TV+ 视频播放与边缘流媒体接口（DoH 核验） |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `amp-api.podcasts.apple.com` | [podcasts.apple.com](https://podcasts.apple.com/) | Apple Podcasts AMP 接口（DoH 核验） |
| [Network/GoogleDNS](Surge/Network/GoogleDNS.list) | `dns.google.com`、`dns64.dns.google`、`2001:4860:4860::64/128`、`2001:4860:4860::6464/128` | [developers.google.com](https://developers.google.com/speed/public-dns) | Google Public DNS 备用域名与 DNS64 官方 IPv6 地址 |
| [Network/AdGuardDNS](Surge/Network/AdGuardDNS.list) | `94.140.14.14/32`、`94.140.15.15/32`、`94.140.14.15/32`、`94.140.15.16/32`、`94.140.14.140/32`、`94.140.14.141/32`、`2a10:50c0::ad1:ff/128`、`2a10:50c0::ad2:ff/128`、`2a10:50c0::bad1:ff/128`、`2a10:50c0::bad2:ff/128`、`2a10:50c0::1:ff/128`、`2a10:50c0::2:ff/128` | [adguard-dns.io](https://adguard-dns.io/en/public-dns.html) | AdGuard 公共 DNS（默认/家庭保护/无过滤）官方固定 IPv4/IPv6 地址 |

## v2.0 旗舰应用补全（国内核心服务、电商、金融与音视频）

将国内高频应用由零散单主机升级为完整第一方域名后缀与静态 CDN 集合，保留多业务共享域拆分（如 qq.com、baidu.com、sf-express.com），排除海外独立域与停放/广告域。

| 规则文件 | 匹配范围 | 核对依据 | 说明 |
| --- | --- | --- | --- |
| [菜鸟 · Cainiao](Surge/China/Cainiao.list) | `*.cainiao.com`、`*.cainiao.com.cn`、`*.cainiao-inc.com`、`*.guoguo-app.com` | [www.cainiao.com](https://www.cainiao.com/) | 菜鸟主域、菜鸟裹裹与官方基础设施域（ns4.taobao.com / DoH 核验） |
| [美团 · Meituan](Surge/China/Meituan.list) | `*.meituan.com`、`*.meituan.cn`、`*.sankuai.com`、`*.maoyan.com`、`*.mtyun.com` | [www.meituan.com](https://www.meituan.com/) | 美团全系域名、静态 CDN、三快科技、猫眼与美团云（dns1.sankuai.com / DoH 核验） |
| [大众点评 · Dianping](Surge/China/Dianping.list) | `*.dianping.com`、`*.dpfile.com`、`*.51ping.com` | [www.dianping.com](https://www.dianping.com/) | 大众点评主域、静态资源域与辅助域（DoH 核验） |
| [滴滴出行 · DiDi](Surge/China/DiDi.list) | `*.didiglobal.com`、`*.didichuxing.com`、`*.udache.com`、`*.xiaojukeji.com`、`*.didipay.com` | [www.didiglobal.com](https://www.didiglobal.com/) | 滴滴出行全系主域、静态资源、小桔科技与滴滴支付（ns1.didiwuxian.com / DoH 核验） |
| [携程 · Ctrip](Surge/China/Ctrip.list) | `*.ctrip.com`、`*.c-ctrip.com`、`*.ctrip.cn`、`*.ctripbuy.hk`、`*.ctripins.com` | [www.ctrip.com](https://www.ctrip.com/) | 携程国内全业务主域、静态资源 CDN 与保险域（DoH 核验） |
| [高德地图 · AMap](Surge/China/AMap.list) | `*.amap.com`、`*.autonavi.com`、`*.amapauto.com`、`*.gaode.com` | [www.amap.com](https://www.amap.com/) | 高德地图主域、车机导航与 AutoNavi 官方域（DoH 核验） |
| [饿了么 · Eleme](Surge/China/Eleme.list) | `*.ele.me`、`*.elemecdn.com`、`*.elenet.me` | [www.ele.me](https://www.ele.me/) | 饿了么全站主域、静态 CDN 与商户系统域（ns1.alibabadns.com / DoH 核验） |
| [China/Kuaishou](Surge/China/Kuaishou.list) | `m.kuaishou.com`、`v.kuaishou.com`、`open.kuaishou.com`、`*.kuaishou.cn`、`*.kwaicdn.com`、`*.kwimgs.com`、`*.yximgs.com`、`*.gifshow.com`、`*.ksapisrv.com`、`*.ksyun.com` | [www.kuaishou.com](https://www.kuaishou.com/) | 快手国内版核心主机、图床视频 CDN、API 与金山云（保留可灵归属 AI/KlingCN，不含海外 kwai.com，DoH 核验） |
| [铁路 12306 · ChinaRail](Surge/China/ChinaRail.list) | `*.12306.cn`、`*.95306.cn`、`*.china-railway.com.cn` | [www.12306.cn](https://www.12306.cn/) | 中国铁路 12306 客运、95306 货运与国铁集团官网（DoH 核验） |
| [今日头条 · Toutiao](Surge/China/Toutiao.list) | `*.toutiao.com`、`*.toutiaoapi.com`、`*.toutiaocdn.com`、`*.toutiaocdn.net`、`*.toutiaoimg.com`、`*.toutiaostatic.com`、`*.toutiaovod.com`、`*.pstatp.com`、`*.byteimg.com`、`*.bytedance.com`、`*.bytedance.net`、`*.bytetos.com`、`*.bytegoofy.com`、`*.bytescm.com`、`*.zijieapi.com` | [www.toutiao.com](https://www.toutiao.com/) | 今日头条与字节跳动国内基础接口、图片与静态资源域（DoH 核验） |
| [淘宝 · Taobao](Surge/Shopping/Taobao.list) | `*.taobao.com`、`*.taobaocdn.com`、`*.tbcdn.cn`、`*.tb.cn`、`*.taopiaopiao.com`、`*.etao.com` | [www.taobao.com](https://www.taobao.com/) | 淘宝全站主域、静态 CDN、短链、淘票票与一淘（DoH 核验） |
| [天猫 · Tmall](Surge/Shopping/Tmall.list) | `*.tmall.com`、`*.tmall.hk` | [www.tmall.com](https://www.tmall.com/) | 天猫国内站与天猫国际完整后缀（DoH 核验） |
| [京东 · JD](Surge/Shopping/JD.list) | `*.jd.com`、`*.jd.hk`、`*.360buy.com`、`*.jcloudcs.com`、`*.jdcdn.com`、`*.jdcloud.com`、`*.jdl.cn`、`*.jingxi.com`、`*.3.cn` | [www.jd.com](https://www.jd.com/) | 京东主站、京东国际、360buy 图片 CDN、京东云、京喜与 3.cn 短链（DoH 核验） |
| [拼多多 · Pinduoduo](Surge/Shopping/Pinduoduo.list) | `*.pinduoduo.com`、`*.yangkeduo.com`、`*.pddpic.com`、`*.pinduoduo.net`、`*.pddugc.com` | [www.pinduoduo.com](https://www.pinduoduo.com/) | 拼多多全站主域、移动端接口、图片 CDN 与 UGC 域（DoH 核验） |
| [阿里巴巴 1688 · 1688](Surge/Shopping/1688.list) | `*.1688.com` | [www.1688.com](https://www.1688.com/) | 阿里巴巴 1688 批发全站完整后缀（DoH 核验） |
| [闲鱼 · Xianyu](Surge/Shopping/Xianyu.list) | `*.goofish.com` | [www.goofish.com](https://www.goofish.com/) | 闲鱼全站完整后缀（DoH 核验） |
| [支付宝 · Alipay](Surge/Finance/Alipay.list) | `*.alipay.com`、`*.alipay.cn`、`*.alipayobjects.com`、`*.alipay-eco.com`、`*.antgroup.com`、`*.antfin.com`、`*.antfin-inc.com` | [www.alipay.com](https://www.alipay.com/) | 支付宝与蚂蚁集团官方域名及静态资源域（ns1.alipay.com / DoH 核验） |
| [斗鱼直播 · Douyu](Surge/Media/Douyu.list) | `*.douyu.com`、`*.douyucdn.cn`、`*.douyucdn2.cn`、`*.douyuscdn.com`、`*.douyutv.com`、`*.edgesrv.com` | [www.douyu.com](https://www.douyu.com/) | 斗鱼直播主域与视频/图片分发 CDN（DoH 核验） |
| [腾讯会议 · TencentMeeting](Surge/Productivity/TencentMeeting.list) | `*.meeting.tencent.com`、`*.voovmeeting.com`、`*.meeting.qq.com`、`*.wemeet.qq.com` | [meeting.tencent.com](https://meeting.tencent.com/) | 腾讯会议国内/国际版与 QQ 会议接入域（DoH 核验） |
| [Productivity/BaiduPan](Surge/Productivity/BaiduPan.list) | `*.pan.baidu.com`、`*.yun.baidu.com`、`*.pcs.baidu.com`、`*.baidupcs.com`、`*.eyun.baidu.com` | [pan.baidu.com](https://pan.baidu.com/) | 百度网盘主域、PCS 下载分发与企业网盘（DoH 核验） |
| [腾讯云 · TencentCloud](Surge/Cloud/TencentCloud.list) | `*.cloud.tencent.com`、`*.qcloud.com`、`*.qcloudcdn.com`、`*.qcloudimg.com`、`*.qcloudcos.com`、`*.tencentcloud.com`、`*.tencentcloudapi.com`、`*.tencent-cloud.net`、`*.tencent-cloud.com`、`*.dnspod.cn`、`*.dnspod.com`、`*.dnspod.net`、`*.tencentyun.com` | [cloud.tencent.com](https://cloud.tencent.com/) | 腾讯云主域、CDN、COS、API、DNSPod 与云解析完整后缀（DoH 核验） |
| [米哈游国服 · MiHoYo](Surge/Game/MiHoYo.list) | `*.mihoyo.com`、`*.miyoushe.com`、`*.yuanshen.com`、`*.bh3.com`、`*.bhsr.com` | [www.mihoyo.com](https://www.mihoyo.com/) | 米哈游国服、米游社、原神、崩坏3与崩坏：星穹铁道国服完整后缀（DoH 核验） |
| [Cloud/Aliyun](Surge/Cloud/Aliyun.list) | `developer.aliyun.com`、`wanwang.aliyun.com`、`beian.aliyun.com`、`market.aliyun.com`、`status.aliyun.com`、`*.console.aliyun.com`、`*.alibabacloud.com`、`*.aliyuncdn.com` | [www.aliyun.com](https://www.aliyun.com/) | 阿里云控制台后缀、核心主机、国际站与阿里云 CDN（保留通义千回归属 AI/Qwen，DoH 核验） |
| [China/QQ](Surge/China/QQ.list) | `*.qlogo.cn`、`*.gtimg.com`、`*.idqqimg.com`、`*.myapp.com`、`*.url.cn`、`*.qqmail.com`、`*.qzone.com`、`qq.com`、`ti.qq.com`、`connect.qq.com`、`graph.qq.com`、`ptlogin2.qq.com`、`ssl.ptlogin2.qq.com`、`xui.ptlogin2.qq.com`、`imgcache.qq.com`、`cgi.connect.qq.com`、`h5.qzone.qq.com`、`mobile.qq.com` | [im.qq.com](https://im.qq.com/) | QQ 与 QQ 空间图床 CDN、应用宝、短链、QQ 邮箱辅助域及核心非冲突 qq.com 主机（ns1.qq.com / DoH 核验） |
| [China/Baidu](Surge/China/Baidu.list) | `*.bdstatic.com`、`*.bdimg.com`、`*.baidustatic.com`、`*.bdurl.net`、`*.hao123.com`、`*.bcebos.com`、`*.baiducontent.com`、`*.shifen.com`、`sp0.baidu.com`、`suggestion.baidu.com`、`mbd.baidu.com` | [www.baidu.com](https://www.baidu.com/) | 百度静态资源 CDN、BOS 对象存储、Hao123、Shifen 与核心登录/搜索建议主机（ns1.baidu.com / DoH 核验） |
| [China/SFExpress](Surge/China/SFExpress.list) | `open.sf-express.com`、`ucmp.sf-express.com`、`*.sf-airlines.com`、`*.sf-cityrush.com`、`*.sf-tech.com.cn` | [www.sf-express.com](https://www.sf-express.com/) | 顺丰速运国内接口、顺丰航空、同城急送与顺丰科技（保留香港站归属 Logistics/SFHK，DoH 核验） |
| [Social/WeChat](Surge/Social/WeChat.list) | `*.servicewechat.com`、`*.weixinbridge.com`、`*.weixinsxy.com`、`*.wxapp.tc.qq.com` | [weixin.qq.com](https://weixin.qq.com/) | 微信小程序服务域、微信桥接与腾讯视频号资源域（ns1.qq.com / DoH 核验） |
| [Social/Weibo](Surge/Social/Weibo.list) | `*.sinaimg.cn`、`*.sinajs.cn`、`*.weibocdn.com`、`*.t.cn`、`*.sina.cn` | [weibo.com](https://weibo.com/) | 微博图床、静态脚本、CDN、t.cn 短链与手机新浪域（DoH 核验） |
| [Social/Xiaohongshu](Surge/Social/Xiaohongshu.list) | `*.xhscdn.net`、`*.xiaohongshu.cn` | [www.xiaohongshu.com](https://www.xiaohongshu.com/) | 小红书备用 CDN 与国内域（DoH 核验） |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.biliapi.com`、`*.biliapi.net`、`*.acg.tv`、`*.acgvideo.com`、`*.biligame.com`、`*.biligame.net`、`*.maoercdn.com` | [www.bilibili.com](https://www.bilibili.com/) | 哔哩哔哩 API、短链、视频分发、B 站游戏与猫耳 FM CDN（不含海外 biliintl.com，ns1.hdslb.net / DoH 核验） |
| [Media/Douyin](Surge/Media/Douyin.list) | `*.douyinpic.com`、`*.douyinstatic.com`、`*.douyinliving.com`、`*.douyinact.com`、`*.amemv.com`、`*.iesdouyin.com`、`*.ixigua.com`、`*.ixiguavideo.com`、`*.snssdk.com`、`*.zjcdn.com` | [www.douyin.com](https://www.douyin.com/) | 抖音图片/静态/直播/活动 CDN、西瓜视频与字节国内 SDK 接口（DoH 核验） |
| [Media/IQIYI](Surge/Media/IQIYI.list) | `*.71.am`、`*.71edge.com`、`*.qy.net`、`*.pps.tv`、`*.ppsimg.com`、`*.qiyipic.com`、`*.iqiyiedge.com` | [www.iqiyi.com](https://www.iqiyi.com/) | 爱奇艺 71.am 边缘分发、qy.net、PPS 与图片 CDN（ns1.iqiyi.com / ns1.iq.com 核验） |
| [Media/Youku](Surge/Media/Youku.list) | `*.soku.com`、`*.cibntv.net`、`*.kumiao.com`、`*.youku.tv` | [www.youku.com](https://www.youku.com/) | 优酷搜库、酷喵 TV 与 CIBN 播放域（dns1.youku.com / DoH 核验） |
| [Media/QQMusic](Surge/Media/QQMusic.list) | `*.tencentmusic.com`、`*.tmeoa.com`、`*.aqqmusic.tc.qq.com` | [y.qq.com](https://y.qq.com/) | 腾讯音乐集团与 QQ 音乐音频流分发域（DoH 核验） |
| [Media/NetEaseMusic](Surge/Media/NetEaseMusic.list) | `*.163yun.com`、`*.lf127.net`、`*.vod.126.net` | [music.163.com](https://music.163.com/) | 网易云音乐点播分发、静态资源与网易云基础设施域（ns1.nease.net / blogns1.netease.com 核验） |
| [Media/Huya](Surge/Media/Huya.list) | `*.msstatic.com`、`*.huyagame.cn`、`m.huya.com`、`api.huya.com`、`live.huya.com`、`v.huya.com` | [www.huya.com](https://www.huya.com/) | 虎牙直播静态 CDN、游戏中心与核心网页/API 主机（保留推流节点归属 HuyaLive，ns1.huyatvns.com / DoH 核验） |
| [Productivity/DingTalk](Surge/Productivity/DingTalk.list) | `*.dingtalkapps.com`、`*.dingtalk.cn`、`*.dingtalk.net`、`*.ddurl.to`、`*.laiwang.com` | [www.dingtalk.com](https://www.dingtalk.com/) | 钉钉应用、国内域、短链与来往历史域（ns4.taobao.com / ns1.alibabadns.com 核验） |
| [Productivity/Feishu](Surge/Productivity/Feishu.list) | `*.feishu.net`、`*.feishuapp.cn`、`*.feishupkg.com`、`*.anycross.com` | [www.feishu.cn](https://www.feishu.cn/) | 飞书国内辅助域、应用包与 AnyCross 集成平台（ns-mobile.bytedns.com / DoH 核验） |
| [京东支付 · JDPay](Surge/Finance/JDPay.list) | `*.jdpay.com` | [www.jdpay.com](https://www.jdpay.com/) | 京东支付独立域名完整后缀（jr.jd.com 已由 Shopping/JD 的 jd.com 后缀覆盖，DoH 核验） |
