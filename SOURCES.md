# 域名依据

本页记录收录依据。厂商网络清单、官方入口、资源引用和跳转的证明范围不同。后两类只能说明服务使用过相应主机，不能证明整域专属或实时可用。未取得足够依据的条目列在[待复核清单](REVIEW.md)。

带 `*.` 的条目表示本库使用 `DOMAIN-SUFFIX`，覆盖根域及所有子域。该标记不代表服务商公布了通配符。其余条目为 `DOMAIN` 精确匹配。链接仅供核对，规则运行时不依赖外部资料。

## [Apple · 企业网络主机清单](https://support.apple.com/en-us/101555)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Apple/AppleIntelligence](Surge/Apple/AppleIntelligence.list) | `apple-relay.apple.com`、`apple-relay.cloudflare.com`、`apple-relay.fastly-edge.com`、`cp4.cloudflare.com` |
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
| [Developer/Docker](Surge/Developer/Docker.list) | `docker-pinata-support.s3.amazonaws.com` |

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
| [Microsoft/Account](Surge/Microsoft/Account.list) | `account.live.com`、`login.live.com`、`login.microsoft.com`、`login.windows.net`、`*.auth.microsoft.com`、`*.msftidentity.com`、`*.msauth.net`、`*.msauthimages.net`、`*.msftauth.net`、`*.msftauthimages.net` |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `officecdn.microsoft.com`、`*.officeapps.live.com`、`*.online.office.com`、`office.live.com`、`officeclient.microsoft.com`、`office15client.microsoft.com`、`appsforoffice.microsoft.com` |
| [Microsoft/Teams](Surge/Microsoft/Teams.list) | `*.teams.microsoft.com`、`*.teams.cloud.microsoft` |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `outlook.office.com`、`outlook.office365.com`、`smtp.office365.com`、`outlook.cloud.microsoft`、`*.outlookmobile.com` |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `*.onenote.com` |
| [Microsoft/SharePoint](Surge/Microsoft/SharePoint.list) | `*.sharepoint.com`、`*.sharepointonline.com`、`spoprod-a.akamaihd.net` |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `graph.microsoft.com`、`graph.windows.net` |
| [Microsoft/PowerPlatform](Surge/Microsoft/PowerPlatform.list) | `*.flow.microsoft.com`、`*.powerapps.com`、`*.powerautomate.com` |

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
| [Developer/Maven](Surge/Developer/Maven.list) | `repo.maven.apache.org` | [repo.maven.apache.org](https://repo.maven.apache.org/maven2/) | 官方入口 repo.maven.apache.org |
| [Developer/NPM](Surge/Developer/NPM.list) | `*.npmjs.com` | [docs.npmjs.com](https://docs.npmjs.com/cli/v11/using-npm/registry) | 官方入口 docs.npmjs.com |
| [Developer/NPM](Surge/Developer/NPM.list) | `*.npmjs.org` | [docs.npmjs.com](https://docs.npmjs.com/cli/v11/using-npm/registry) | 资料或网页引用 registry.npmjs.org |
| [Developer/NuGet](Surge/Developer/NuGet.list) | `*.nuget.org` | [www.nuget.org](https://www.nuget.org) | 官方入口 www.nuget.org |
| [Developer/PyPI](Surge/Developer/PyPI.list) | `*.pypi.org` | [pypi.org](https://pypi.org) | 官方入口 pypi.org |
| [Developer/PyPI](Surge/Developer/PyPI.list) | `pypi.python.org` | [pypi.python.org](https://pypi.python.org) | pypi.python.org → pypi.org |
| [Developer/Rust](Surge/Developer/Rust.list) | `*.rust-lang.org` | [www.rust-lang.org](https://www.rust-lang.org) | www.rust-lang.org → rust-lang.org |
| [Developer/Rust](Surge/Developer/Rust.list) | `*.rustup.rs` | [rustup.rs](https://rustup.rs) | 官方入口 rustup.rs |
| [Developer/StackOverflow](Surge/Developer/StackOverflow.list) | `*.stackoverflow.com` | [stackoverflow.com](https://stackoverflow.com) | 官方入口 stackoverflow.com |
| [Developer/Unity](Surge/Developer/Unity.list) | `*.unity.com` | [unity.com](https://unity.com) | 官方入口 unity.com |
| [Developer/Unity](Surge/Developer/Unity.list) | `*.unity3d.com` | [unity3d.com](https://unity3d.com) | unity3d.com → unity.com |
| [Developer/UnrealEngine](Surge/Developer/UnrealEngine.list) | `*.unrealengine.com` | [www.unrealengine.com](https://www.unrealengine.com) | 官方入口 www.unrealengine.com |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `*.vscode-cdn.net` | [vscode.dev](https://vscode.dev) | 资料或网页引用 main.vscode-cdn.net |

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
| [哔哩哔哩 · Bilibili](Surge/Media/Bilibili.list) | `*.bilibili.com` | [www.bilibili.com](https://www.bilibili.com/blackboard/aboutUs.html) | 官方入口 www.bilibili.com |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.bilibili.tv` | [www.bilibili.tv](https://www.bilibili.tv) | 官方入口 www.bilibili.tv |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.hdslb.com` | [www.bilibili.tv](https://www.bilibili.tv) | 资料或网页引用 s1.hdslb.com |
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
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `copilot.microsoft.com` | [copilot.microsoft.com](https://copilot.microsoft.com) | copilot.microsoft.com → copilot.com |
| [Microsoft/Edge](Surge/Microsoft/Edge.list) | `edge.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) | 资料或网页引用 edge.microsoft.com |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `config.office.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/overview) | 资料或网页引用 config.office.com |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `office.com` | [office.com](https://office.com) | office.com → m365.cloud.microsoft |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `www.office.com` | [www.office.com](https://www.office.com) | www.office.com → m365.cloud.microsoft |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `*.1drv.ms` | [support.microsoft.com](https://support.microsoft.com/en-us/office/share-onedrive-files-and-folders-9fcc2f7d-de0c-4cec-93b0-a82024800c07) | 微软支持文档明确列为 OneDrive 短链 |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `*.onedrive.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) | 资料或网页引用 onedrive.com |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `onedrive.live.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) | 资料或网页引用 onedrive.live.com |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `outlook.live.com` | [outlook.live.com](https://outlook.live.com) | 官方入口 outlook.live.com |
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
| [华为云空间 · HuaweiCloudDrive](Surge/China/HuaweiCloudDrive.list) | `cloud.huawei.com` | [cloud.huawei.com](https://cloud.huawei.com) | 官网入口 |
| [快手 · Kuaishou](Surge/China/Kuaishou.list) | `live.kuaishou.com` | [live.kuaishou.com](https://live.kuaishou.com) | 官网入口 |
| [China/Kuaishou](Surge/China/Kuaishou.list) | `www.kuaishou.com` | [www.kuaishou.com](https://www.kuaishou.com) | 官网入口 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `email.163.com` | [email.163.com](https://email.163.com) | 官网入口 |
| [China/NetEaseMail](Surge/China/NetEaseMail.list) | `mail.163.com` | [mail.163.com](https://mail.163.com) | 官网入口 |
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

### 金融与支付

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [交通银行 · BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `pbank.95559.com.cn`、`ebank.95559.com.cn` | [www.bankcomm.com](https://www.bankcomm.com/BankCommSite/default.shtml) | 官网或文档列出的主机 |

### 购物

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [亚马逊 · Amazon](Surge/Shopping/Amazon.list) | `www.amazon.com` | [www.aboutamazon.ca](https://www.aboutamazon.ca/) | 官网或文档列出的主机 |
| [Apple 官方商城 · AppleStore](Surge/Shopping/AppleStore.list) | `store.apple.com`、`secure.store.apple.com`、`store.storeimages.cdn-apple.com`、`store.storevideos.cdn-apple.com` | [www.apple.com](https://www.apple.com/store) | 官网或文档列出的主机 |
| [Shopping/JD](Surge/Shopping/JD.list) | `*.360buyimg.com` | [www.jd.com](https://www.jd.com) | 官网页面引用多组 360buyimg 静态资源分片 |
| [Shopping/Rakuten](Surge/Shopping/Rakuten.list) | `www.rakuten.co.jp` | [www.rakuten.co.jp](https://www.rakuten.co.jp) | 官网入口 |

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
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `console.firebase.google.com` | [console.firebase.google.com](https://console.firebase.google.com) | 入口跳转至 accounts.google.com |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebase.google.com` | [firebase.google.com](https://firebase.google.com) | 官网入口 |

### 网络测速

| 规则文件 | 精确主机 | 来源 | 核对方式 |
| --- | --- | --- | --- |
| [SpeedTest/Cloudflare](Surge/SpeedTest/Cloudflare.list) | `speed.cloudflare.com` | [speed.cloudflare.com](https://speed.cloudflare.com) | 官网入口 |

## 第四阶段

本批只收录精确主机。已由旧后缀覆盖的主机另列在[服务细分规则](SPECIFIC.md)。

### AI

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [AI/Grok-Platform](Surge/AI/Grok-Platform.list) | `*.x.ai` | [docs.x.ai](https://docs.x.ai/) | xAI 官方主站、控制台、文档与开放 API（x.ai、www.x.ai、api.x.ai、console.x.ai、docs.x.ai、accounts.x.ai 均通过 DoH 核验） |
| [月之暗面开放平台 · Kimi-API](Surge/AI/Kimi-API.list) | `api.moonshot.cn` | [platform.kimi.com](https://platform.kimi.com/docs/guide/start-using-kimi-api) |
| [AI/Kimi-API](Surge/AI/Kimi-API.list) | `platform.moonshot.cn` | [platform.moonshot.cn](https://platform.moonshot.cn) |
| [AI/MiniMax-API](Surge/AI/MiniMax-API.list) | `api.minimax.io`、`api-us.minimax.io`、`platform.minimax.io` | [platform.minimax.io](https://platform.minimax.io/docs/api-reference/text-openai-api) |
| [AI/MiniMax](Surge/AI/MiniMax.list) | `www.minimax.io` | [www.minimax.io](https://www.minimax.io) |
| [AI/NotebookLM](Surge/AI/NotebookLM.list) | `notebooklm.google.com`、`notebook.google.com` | [notebooklm.google.com](https://notebooklm.google.com) |
| [阿里云百炼接口 · Qwen-API](Surge/AI/Qwen-API.list) | `dashscope-intl.aliyuncs.com`、`dashscope.aliyuncs.com` | [help.aliyun.com](https://help.aliyun.com/zh/model-studio/compatibility-of-openai-with-dashscope) |
| [AI/Runway](Surge/AI/Runway.list) | `runwayml.com` | [runwayml.com](https://runwayml.com) |
| [AI/Runway](Surge/AI/Runway.list) | `app.runwayml.com` | [app.runwayml.com](https://app.runwayml.com) |
| [文心一言 · Wenxin](Surge/AI/Wenxin.list) | `yiyan.baidu.com`、`wenxin.baidu.com` | [yiyan.baidu.com](https://yiyan.baidu.com) |

### 游戏

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Game/GOG](Surge/Game/GOG.list) | `www.gog.com`、`login.gog.com`、`api.gog.com`、`images.gog.com` | [www.gog.com](https://www.gog.com) |
| [Game/GOGDownload](Surge/Game/GOGDownload.list) | `webinstallers.gog-statics.com` | [www.gog.com](https://www.gog.com) |
| [Game/GOGGalaxy](Surge/Game/GOGGalaxy.list) | `auth.gog.com`、`content-system.gog.com`、`gogalaxy.gog-statics.com` | [www.gog.com](https://www.gog.com/galaxy) |
| [王者荣耀 · HonorOfKings](Surge/Game/HonorOfKings.list) | `pvp.qq.com` | [pvp.qq.com](https://pvp.qq.com) |
| [英雄联盟国服 · LoLCN](Surge/Game/LoLCN.list) | `lol.qq.com` | [lol.qq.com](https://lol.qq.com) |
| [Game/Luna](Surge/Game/Luna.list) | `gaming.amazon.com` | [gaming.amazon.com](https://gaming.amazon.com) |
| [Game/Luna](Surge/Game/Luna.list) | `luna.amazon.com` | [luna.amazon.com](https://luna.amazon.com) |
| [绝地求生国服 · PUBGCN](Surge/Game/PUBGCN.list) | `pubg.qq.com` | [pubg.qq.com](https://pubg.qq.com) |
| [腾讯游戏 · TencentGames](Surge/Game/TencentGames.list) | `game.qq.com` | [game.qq.com](https://game.qq.com) |
| [无畏契约国服 · ValorantCN](Surge/Game/ValorantCN.list) | `val.qq.com` | [val.qq.com](https://val.qq.com) |
| [Game/Warframe](Surge/Game/Warframe.list) | `www.warframe.com`、`store.warframe.com` | [www.warframe.com](https://www.warframe.com/download) |
| [Game/WarframeDownload](Surge/Game/WarframeDownload.list) | `content.warframe.com` | [www.warframe.com](https://www.warframe.com/download) |

### 流媒体

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [虎牙直播 · Huya](Surge/Media/Huya.list) | `www.huya.com` | [www.huya.com](https://www.huya.com) |
| [虎牙开播与分发 · HuyaLive](Surge/Media/HuyaLive.list) | `al.flv.huya.com`、`al.hls.huya.com`、`hs.flv.huya.com`、`hs.hls.huya.com`、`tx.flv.huya.com`、`tx.hls.huya.com` | [www.huya.com](https://www.huya.com) |

### 音乐与音频

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Music/AmazonMusic](Surge/Music/AmazonMusic.list) | `music.amazon.com` | [music.amazon.com](https://music.amazon.com) |
| [Music/LineMusic](Surge/Music/LineMusic.list) | `music.line.me` | [music.line.me](https://music.line.me) |

### DNS 与时间服务

| 文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Network/AWSTime](Surge/Network/AWSTime.list) | `time.aws.com` | [docs.aws.amazon.com](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/set-time.html) |
| [Network/CloudflareTime](Surge/Network/CloudflareTime.list) | `time.cloudflare.com` | [developers.cloudflare.com](https://developers.cloudflare.com/time-services/ntp/usage/) |
| [Network/GoogleTime](Surge/Network/GoogleTime.list) | `time.google.com`、`time1.google.com`、`time2.google.com`、`time3.google.com`、`time4.google.com` | [developers.google.com](https://developers.google.com/time/guides) |
| [Network/NIST](Surge/Network/NIST.list) | `time.nist.gov` | [www.nist.gov](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/internet-time-service-its) |
| [Network/NIST](Surge/Network/NIST.list) | `time-a-b.nist.gov`、`time-b-b.nist.gov`、`time-a-g.nist.gov`、`time-a-wwv.nist.gov` | [tf.nist.gov](https://tf.nist.gov/tf-cgi/servers.cgi) |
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
| [北京市交通委 · BeijingTransport](Surge/Transit/BeijingTransport.list) | `jtw.beijing.gov.cn`、`service.jtw.beijing.gov.cn` | [jtw.beijing.gov.cn](https://jtw.beijing.gov.cn/) | 入口、引用 |
| [Bolt](Surge/Transit/Bolt.list) | `bolt.eu`、`assets.homepage.bolt.eu` | [bolt.eu](https://bolt.eu/) | 入口、引用 |
| [Grab](Surge/Transit/Grab.list) | `www.grab.com`、`assets.grab.com`、`grabmaps.grab.com`、`help.grab.com` | [www.grab.com](https://www.grab.com/) | 入口、引用 |
| [香港九巴 · KMB](Surge/Transit/KMB.list) | `data.etabus.gov.hk` | [data.etabus.gov.hk](https://data.etabus.gov.hk/v1/transport/kmb/route/) | 香港政府公开的九巴路线数据 |
| [上海市交通委 · ShanghaiTransport](Surge/Transit/ShanghaiTransport.list) | `jtw.sh.gov.cn`、`cx.jtw.sh.gov.cn` | [jtw.sh.gov.cn](https://jtw.sh.gov.cn/) | 入口、引用 |
| [优步 · Uber](Surge/Transit/Uber.list) | `www.uber.com`、`auth.uber.com`、`help.uber.com`、`m.uber.com`、`riders.uber.com` | [www.ubereats.com](https://www.ubereats.com/) | Uber Eats 页面及账号配置引用，部分主机为多项业务共用 |

### 航空与航班

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |

### 旅行与住宿

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [乐天旅行 · RakutenTravel](Surge/Travel/RakutenTravel.list) | `travel.rakuten.co.jp`、`search.travel.rakuten.co.jp`、`bus.travel.rakuten.co.jp`、`cars.travel.rakuten.co.jp`、`mypage.travel.rakuten.co.jp`、`img.travel.rakuten.co.jp` | [travel.rakuten.co.jp](https://travel.rakuten.co.jp/) | 入口、引用 |

### 餐饮与外卖

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [Bolt 外卖 · BoltFood](Surge/Food/BoltFood.list) | `food.bolt.eu` | [food.bolt.eu](https://food.bolt.eu/) | 入口 |
| [Grab 外卖 · GrabFood](Surge/Food/GrabFood.list) | `food.grab.com` | [food.grab.com](https://food.grab.com/) | 入口 |
| [UberEats](Surge/Food/UberEats.list) | `eats.uber.com` | [www.ubereats.com](https://www.ubereats.com/) | 入口、引用 |

### 快递与物流

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [DHL](Surge/Logistics/DHL.list) | `mydhl.express.dhl` | [mydhl.express.dhl](https://mydhl.express.dhl/) | 入口 |
| [顺丰香港 · SFHK](Surge/Logistics/SFHK.list) | `htm.sf-express.com`、`hk.sf-express.com` | [htm.sf-express.com](https://htm.sf-express.com/hk/tc/dynamic_function/waybill/) | 入口、引用 |

### 政务与公共服务

| 文件 | 精确主机 | 核对链接 | 依据 |
| --- | --- | --- | --- |
| [首都之窗 · BeijingGov](Surge/PublicService/BeijingGov.list) | `www.beijing.gov.cn`、`banshi.beijing.gov.cn`、`zhengce.beijing.gov.cn` | [www.beijing.gov.cn](https://www.beijing.gov.cn/) | 入口、引用 |
| [澳大利亚 myGov · GovAU](Surge/PublicService/GovAU.list) | `www.australia.gov.au`、`my.gov.au`、`login.my.gov.au`、`apigw.my.gov.au` | [www.australia.gov.au](https://www.australia.gov.au/) | 入口、跳转、引用 |
| [加拿大政府 · GovCA](Surge/PublicService/GovCA.list) | `www.canada.ca` | [www.canada.ca](https://www.canada.ca/) | 入口 |
| [中国政府网 · GovCN](Surge/PublicService/GovCN.list) | `www.gov.cn`、`sousuo.www.gov.cn`、`liuyan.www.gov.cn`、`user.www.gov.cn` | [www.gov.cn](https://www.gov.cn/) | 入口、引用 |
| [国家政务服务平台 · GovernmentServices](Surge/PublicService/GovernmentServices.list) | `gjzwfw.www.gov.cn` | [gjzwfw.www.gov.cn](https://gjzwfw.www.gov.cn/) | 入口、引用 |
| [香港政府一站通 · GovHK](Surge/PublicService/GovHK.list) | `www.gov.hk` | [www.gov.hk](https://www.gov.hk/) | 入口 |
| [澳门政府入口 · GovMO](Surge/PublicService/GovMO.list) | `www.gov.mo`、`app.gov.mo`、`data.gov.mo` | [www.gov.mo](https://www.gov.mo/) | 入口、引用 |
| [新加坡政府 · GovSG](Surge/PublicService/GovSG.list) | `www.gov.sg` | [www.gov.sg](https://www.gov.sg/) | 入口 |
| [我的E政府 · GovTW](Surge/PublicService/GovTW.list) | `www.gov.tw`、`api.www.gov.tw` | [www.gov.tw](https://www.gov.tw/) | 入口、引用 |
| [英国政府 · GovUK](Surge/PublicService/GovUK.list) | `www.gov.uk` | [www.gov.uk](https://www.gov.uk/) | 入口 |
| [美国政府 · GovUS](Surge/PublicService/GovUS.list) | `www.usa.gov`、`search.usa.gov` | [www.usa.gov](https://www.usa.gov/) | 入口、引用 |
| [增值税发票查验 · InvoiceCheck](Surge/PublicService/InvoiceCheck.list) | `inv-veri.chinatax.gov.cn` | [inv-veri.chinatax.gov.cn](https://inv-veri.chinatax.gov.cn/) | 入口 |
| [上海一网通办 · ShanghaiGov](Surge/PublicService/ShanghaiGov.list) | `zwdt.sh.gov.cn` | [zwdt.sh.gov.cn](https://zwdt.sh.gov.cn/) | 入口 |
| [国家税务总局 · TaxCN](Surge/PublicService/TaxCN.list) | `www.chinatax.gov.cn`、`etax.chinatax.gov.cn`、`12366.chinatax.gov.cn`、`fgk.chinatax.gov.cn` | [www.chinatax.gov.cn](https://www.chinatax.gov.cn/) | 入口、引用 |

## 第八阶段

本阶段新增精确主机。各项可选细分的依据另列在[细分目录](SPECIFIC.md)。

### 游戏

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [我的世界中国版 · MinecraftCN](Surge/Game/MinecraftCN.list) | `mc.163.com`、`mc.res.netease.com` | [mc.163.com](https://mc.163.com/) |
| [Steamworks](Surge/Game/Steamworks.list) | `partner.steam-api.com`、`partner.steamgames.com`、`partner.steampowered.com` | [partner.steamgames.com](https://partner.steamgames.com/doc/webapi_overview) |
| [魔兽世界国服 · WoWCN](Surge/Game/WoWCN.list) | `wow.blizzard.cn`、`wow.res.netease.com` | [wow.blizzard.cn](https://wow.blizzard.cn/) |

### 流媒体

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |

### 社交通讯

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [LINE](Surge/Social/LINE.list) | `line.me`、`www.line.me`、`access.line.me`、`liff.line.me`、`store.line.me` | [www.line.me](https://www.line.me/en/) |
| [LINE](Surge/Social/LINE.list) | `*.line-scdn.net`、`*.line-apps.com` | [developers.line.biz](https://developers.line.biz/en/reference/messaging-api/) |

### AI

| 规则文件 | 精确主机 | 核对链接 |
| --- | --- | --- |
| [腾讯混元 · Hunyuan](Surge/AI/Hunyuan.list) | `hunyuan.tencent.com`、`api.hunyuan.tencent.com` | [hunyuan.tencent.com](https://hunyuan.tencent.com/) |
| [可灵国内 · KlingCN](Surge/AI/KlingCN.list) | `klingai.kuaishou.com` | [klingai.kuaishou.com](https://klingai.kuaishou.com/) |
| [Runway开发接口 · RunwayAPI](Surge/AI/RunwayAPI.list) | `api.dev.runwayml.com` | [docs.dev.runwayml.com](https://docs.dev.runwayml.com/api/) |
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

### Microsoft

| 规则文件 | 精确主机 | 依据 |
| --- | --- | --- |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `admin.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `compliance.microsoft.com`、`defender.microsoft.com`、`protection.office.com`、`purview.microsoft.com`、`security.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `account.activedirectory.windowsazure.com`、`accounts.accesscontrol.windows.net`、`enterpriseregistration.windows.net` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `activation.sls.microsoft.com`、`officespeech.platform.bing.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `crl.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) |

## 第十三阶段

本阶段补充第一方官方服务 IP（Telegram DC 与四大公共 DNS，均附 `no-resolve`）、实测核验的重点服务缺口及 294 个经 HTTPS 实测跳转或直达的裸域入口。

### 官方服务 IP 与重点缺口

| 规则文件 | 匹配范围 | 查阅链接 | 核对方式 |
| --- | --- | --- | --- |
| [Social/Telegram](Surge/Social/Telegram.list) | `91.105.192.0/23`、`91.108.4.0/22`、`91.108.8.0/22`、`91.108.12.0/22`、`91.108.16.0/22`、`91.108.20.0/22`、`91.108.56.0/22`、`149.154.160.0/20`、`185.76.151.0/24`、`2001:67c:4e8::/48`、`2001:b28:f23c::/48`、`2001:b28:f23d::/48`、`2001:b28:f23f::/48`、`2a0a:f280::/32` | [core.telegram.org](https://core.telegram.org/resources/cidr.txt) | Telegram 官方公布的 DC IPv4/IPv6 网段清单 |
| [Apple/Push](Surge/Apple/Push.list) | `init-p01md.apple.com`、`*.courier-push-apple.com.akadns.net`、`*.push-apple.com.akadns.net`、`17.57.144.0/22`、`17.188.20.0/23`、`17.188.128.0/18`、`17.249.0.0/16`、`17.252.0.0/16`、`2403:300:a42::/48`、`2403:300:a51::/48`、`2620:149:a44::/48`、`2a01:b740:a42::/48` | [support.apple.com/102266](https://support.apple.com/en-us/102266)、[support.apple.com/101555](https://support.apple.com/en-us/101555) | Apple 官方公布的 APNs 专用 IPv4/IPv6 网段与 DoH 实测 APNs 初始化及 CNAME 专属域 |
| [Network/CloudflareDNS](Surge/Network/CloudflareDNS.list) | `1.0.0.1/32`、`1.1.1.1/32`、`2606:4700:4700::1001/128`、`2606:4700:4700::1111/128` | [developers.cloudflare.com](https://developers.cloudflare.com/1.1.1.1/ip-addresses/)、[DoH](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/)、[Setup](https://developers.cloudflare.com/1.1.1.1/setup/) | Cloudflare 1.1.1.1 官方文档 |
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
| [AI/MiniMax](Surge/AI/MiniMax.list) | `minimax.io` | [minimax.io](https://minimax.io/) | HTTPS 302 跳转至 www.minimax.io |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `apple.com` | [apple.com](https://apple.com/) | HTTPS 301 跳转至 www.apple.com |
| [China/Baidu](Surge/China/Baidu.list) | `baidu.com` | [baidu.com](https://baidu.com/) | HTTPS 301 跳转至 www.baidu.com |
| [China/Kuaishou](Surge/China/Kuaishou.list) | `kuaishou.com` | [kuaishou.com](https://kuaishou.com/) | HTTPS 301 跳转至 www.kuaishou.com |
| [Cloud/Aliyun](Surge/Cloud/Aliyun.list) | `aliyun.com` | [alibabacloud.com](https://alibabacloud.com/)、[aliyun.com](https://aliyun.com/) | HTTPS 301 跳转至 www.alibabacloud.com；HTTPS 301 跳转至 www.aliyun.com |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `cloudflare.com` | [cloudflare.com](https://cloudflare.com/) | HTTPS 301 跳转至 www.cloudflare.com |
| [Game/GOG](Surge/Game/GOG.list) | `gog.com` | [gog.com](https://gog.com/) | HTTPS 301 跳转至 www.gog.com |
| [Game/Warframe](Surge/Game/Warframe.list) | `warframe.com` | [warframe.com](https://warframe.com/) | HTTPS 302 跳转至 www.warframe.com |
| [Google/Search](Surge/Google/Search.list) | `google.com`、`google.com.hk` | [google.co.jp](https://google.co.jp/)、[google.co.uk](https://google.co.uk/)、[google.com](https://google.com/)、[google.com.hk](https://google.com.hk/) | HTTPS 301 跳转至 www.google.co.jp；HTTPS 301 跳转至 www.google.co.uk；HTTPS 301 跳转至 www.google.com；HTTPS 301 跳转至 www.google.com.hk |
| [Media/Huya](Surge/Media/Huya.list) | `huya.com` | [huya.com](https://huya.com/) | HTTPS 302 跳转至 www.huya.com |
| [PublicService/GovAU](Surge/PublicService/GovAU.list) | `australia.gov.au` | [australia.gov.au](https://australia.gov.au/) | HTTPS 302 跳转至 www.australia.gov.au |
| [PublicService/GovCA](Surge/PublicService/GovCA.list) | `canada.ca` | [canada.ca](https://canada.ca/) | HTTPS 302 跳转至 www.canada.ca |
| [PublicService/GovMO](Surge/PublicService/GovMO.list) | `gov.mo` | [gov.mo](https://gov.mo/) | HTTPS 301 跳转至 www.gov.mo |
| [PublicService/GovSG](Surge/PublicService/GovSG.list) | `gov.sg` | [gov.sg](https://gov.sg/) | HTTPS 301 跳转至 www.gov.sg |
| [PublicService/GovTW](Surge/PublicService/GovTW.list) | `gov.tw` | [gov.tw](https://gov.tw/) | HTTPS 302 跳转至 www.gov.tw |
| [PublicService/GovUK](Surge/PublicService/GovUK.list) | `gov.uk` | [gov.uk](https://gov.uk/) | HTTPS 301 跳转至 www.gov.uk |
| [PublicService/GovUS](Surge/PublicService/GovUS.list) | `usa.gov` | [usa.gov](https://usa.gov/) | HTTPS 302 跳转至 www.usa.gov |
| [Shopping/Amazon](Surge/Shopping/Amazon.list) | `amazon.com` | [amazon.ca](https://amazon.ca/)、[amazon.co.jp](https://amazon.co.jp/)、[amazon.co.uk](https://amazon.co.uk/)、[amazon.com](https://amazon.com/)、[amazon.com.au](https://amazon.com.au/)、[amazon.de](https://amazon.de/)、[amazon.es](https://amazon.es/)、[amazon.fr](https://amazon.fr/)、[amazon.in](https://amazon.in/)、[amazon.it](https://amazon.it/)、[amazon.sg](https://amazon.sg/) | HTTPS 301 跳转至 www.amazon.ca；HTTPS 301 跳转至 www.amazon.co.jp；HTTPS 301 跳转至 www.amazon.co.uk；HTTPS 301 跳转至 www.amazon.com；HTTPS 301 跳转至 www.amazon.com.au；HTTPS 301 跳转至 www.amazon.de；HTTPS 301 跳转至 www.amazon.es；HTTPS 301 跳转至 www.amazon.fr；HTTPS 301 跳转至 www.amazon.in；HTTPS 301 跳转至 www.amazon.it；HTTPS 301 跳转至同服务入口 |
| [Shopping/Rakuten](Surge/Shopping/Rakuten.list) | `rakuten.co.jp` | [rakuten.co.jp](https://rakuten.co.jp/) | HTTPS 301 跳转至 www.rakuten.co.jp |
| [Transit/Grab](Surge/Transit/Grab.list) | `grab.com` | [grab.com](https://grab.com/) | HTTPS 302 跳转至 www.grab.com |
| [Transit/Uber](Surge/Transit/Uber.list) | `uber.com` | [uber.com](https://uber.com/) | HTTPS 301 跳转至 www.uber.com |

### www 入口补齐（HTTPS 实测跳转或直达）

| 规则文件 | 匹配范围 | 查阅链接 | 核对方式 |
| --- | --- | --- | --- |
| [AI/Runway](Surge/AI/Runway.list) | `www.runwayml.com` | [www.runway.com](https://www.runway.com/)、[www.runwayml.com](https://www.runwayml.com/) | HTTPS 301 跳转至 runway.com；HTTPS 301 跳转至 runwayml.com |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `www.proton.me` | [www.proton.me](https://www.proton.me/) | HTTPS 301 跳转至 proton.me |
| [Transit/Bolt](Surge/Transit/Bolt.list) | `www.bolt.eu` | [www.bolt.eu](https://www.bolt.eu/) | HTTPS 301 跳转至 bolt.eu |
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

## 服务覆盖复查

本节记录新增主库规则。官网引用包括页面资源、入口链接和跳转。共享平台只收录有依据的具体主机。已由原后缀覆盖的具体主机见 [精确主机表](tools/exact_hosts.csv) 与 [细分目录](SPECIFIC.md)。

### AI 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [AI/OpenAI-API](Surge/AI/OpenAI-API.list) | `developers.openai.com` | [developers.openai.com](https://developers.openai.com/) | 官方站点 |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `academy.openai.com` | [developers.openai.com](https://developers.openai.com/) | 官网链接或资源引用 |

### Airlines 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Apple 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `*.apps-marketplace.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 网页及第三方应用市场安装 |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `iforgot.apple.com` | [support.apple.com](https://support.apple.com) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `cdsassets.apple.com` | [support.apple.com](https://support.apple.com/en-us/102515) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `help.apple.com` | [support.apple.com](https://support.apple.com/guide/icloud/add-a-domain-you-own-mma75578f02a/icloud) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `discussions.apple.com` | [www.apple.com](https://www.apple.com/legal/privacy/data/en/apple-maps/) | 官网链接或资源引用 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `locate.apple.com` | [www.apple.com.cn](https://www.apple.com.cn/) | 官网链接或资源引用 |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `businessconnect.apple.com` | [maps.apple.com](https://maps.apple.com/) | 官网链接或资源引用 |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `xp-cdn.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/Developer](Surge/Apple/Developer.list) | `feedbackassistant.apple.com`、`mfi.apple.com`、`opensource.apple.com` | [developer.apple.com](https://developer.apple.com/icloud/cloudkit/) | 官网链接或资源引用 |
| [Apple/AppleEnterprise](Surge/Apple/AppleEnterprise.list) | `icons.axm-usercontent-apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `token.safebrowsing.apple` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `appldnld.apple.com.edgesuite.net` | [support.apple.com](https://support.apple.com/en-us/101555) | 官方网络清单或接口文档 |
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
| [华为 · Huawei](Surge/China/Huawei.list) | `www.huawei.com` | [www.huawei.com](https://www.huawei.com/cn/) | 官方站点 |
| [华为 · Huawei](Surge/China/Huawei.list) | `consumer.huawei.com`、`developer.huawei.com`、`info.support.huawei.com`、`support.huawei.com`、`www-file.huawei.com` | [www.huawei.com](https://www.huawei.com/cn/) | 官网链接或资源引用 |
| [网易账号 · NetEaseAccount](Surge/China/NetEaseAccount.list) | `dl.reg.163.com`、`q.reg.163.com`、`reg.163.com`、`urswebzj.nosdn.127.net` | [email.163.com](https://email.163.com) | 官网链接或资源引用 |
| [网易账号 · NetEaseAccount](Surge/China/NetEaseAccount.list) | `urswebzj-v6.nosdn.127.net` | [mail.yeah.net](https://mail.yeah.net) | 官网链接或资源引用 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `ir3.mail.163.com`、`mimg.127.net`、`r.mail.163.com`、`scanlogin.mail.163.com` | [email.163.com](https://email.163.com) | 官网链接或资源引用 |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `iplocator.mail.163.com` | [mail.yeah.net](https://mail.yeah.net) | 官网链接或资源引用 |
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
| [微信读书 · WeRead](Surge/China/WeRead.list) | `weread.qq.com` | [weread.qq.com](https://weread.qq.com/) | 官方站点 |
| [微信读书 · WeRead](Surge/China/WeRead.list) | `cdn.weread.qq.com`、`weread-1258476243.file.myqcloud.com`、`wfqqreader-1252317822.image.myqcloud.com` | [weread.qq.com](https://weread.qq.com/) | 官网链接或资源引用 |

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
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `status.firebase.google.com` | [firebase.google.com](https://firebase.google.com/docs/cloud-messaging/network-configuration) | 官网链接或资源引用 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebaseinstallations.googleapis.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebase.googleapis.com`、`firebaseappcheck.googleapis.com`、`firebaseappdistribution.googleapis.com`、`firebaseapphosting.googleapis.com`、`firebasedatabase.googleapis.com`、`firebasedataconnect.googleapis.com`、`firebasehosting.googleapis.com`、`firebaseml.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `firebaserules.googleapis.com`、`firebasestorage.googleapis.com`、`identitytoolkit.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |

### Developer 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `github-cloud.s3.amazonaws.com` | [docs.github.com](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) | 官方网络清单或接口文档 |
| [英伟达开发者 · NVIDIA](Surge/Developer/NVIDIA.list) | `developer.nvidia.cn` | [developer.nvidia.com](https://developer.nvidia.com/cuda-downloads) | 官网链接或资源引用 |
| [Python语言 · Python](Surge/Developer/Python.list) | `packaging.python.org` | [pypi.org](https://pypi.org) | 官网链接或资源引用 |
| [Python语言 · Python](Surge/Developer/Python.list) | `www.python.org` | [www.python.org](https://www.python.org/) | 官方站点 |
| [Python语言 · Python](Surge/Developer/Python.list) | `devguide.python.org`、`docs.python.org`、`peps.python.org`、`status.python.org`、`wiki.python.org` | [www.python.org](https://www.python.org/) | 官网链接或资源引用 |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `ubuntu.com` | [ubuntu.com](https://ubuntu.com/) | 官方站点 |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `assets.ubuntu.com`、`cn.ubuntu.com`、`documentation.ubuntu.com` | [ubuntu.com](https://ubuntu.com/) | 官网链接或资源引用 |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `releases.ubuntu.com` | [ubuntu.com](https://ubuntu.com/download) | 官网链接或资源引用 |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `vscode-sync-insiders.trafficmanager.net`、`vscode-sync.trafficmanager.net`、`vscode.download.prss.microsoft.com` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | 官方网络清单或接口文档 |

### Finance 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Food 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Game 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Google 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Google/Accounts](Surge/Google/Accounts.list) | `myactivity.google.com` | [support.google.com](https://support.google.com/youtube/answer/2524549) | 官网链接或资源引用 |
| [Google/Accounts](Surge/Google/Accounts.list) | `people.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [Google/Accounts](Surge/Google/Accounts.list) | `admin.googleapis.com`、`vault.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis) | 官方网络清单或接口文档 |
| [安卓系统 · Android](Surge/Google/Android.list) | `developer.android.google.cn` | [developers.google.cn](https://developers.google.cn/identity/protocols/oauth2/web-server?hl=zh-cn) | 官网链接或资源引用 |
| [安卓系统 · Android](Surge/Google/Android.list) | `android-safebrowsing.google.com`、`android.apis.google.com`、`android.googleapis.com`、`androidmanagement.googleapis.com`、`device-provisioning.googleapis.com` | [support.google.com](https://support.google.com/work/android/answer/10513641) | 官方网络清单或接口文档 |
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

### Logistics 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Media 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [腾讯视频 · TencentVideo](Surge/Media/TencentVideo.list) | `film.qq.com`、`puui.qpic.cn`、`tv.puui.qpic.cn`、`vfiles.gtimg.cn`、`vm.gtimg.cn`、`vmmp.qpic.cn` | [v.qq.com](https://v.qq.com/channel/movie) | 官网链接或资源引用 |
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
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `business.bing.com`、`r.bing.com`、`th.bing.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/WindowsUpdate](Surge/Microsoft/WindowsUpdate.list) | `mscrl.microsoft.com`、`oneocsp.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [微软安全防护 · Defender](Surge/Microsoft/Defender.list) | `checkappexec.microsoft.com`、`data-edge.smartscreen.microsoft.com`、`definitionupdates.microsoft.com`、`nav-edge.smartscreen.microsoft.com`、`ping-edge.smartscreen.microsoft.com`、`wdcp.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Edge](Surge/Microsoft/Edge.list) | `config.edge.skype.com`、`edgepasskeysenclave.microsoft.com`、`edgeservices.bing.com`、`msedge.api.cdp.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Support](Surge/Microsoft/Support.list) | `docs.microsoft.com`、`msdn.microsoft.com`、`technet.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `o15.officeredir.microsoft.com`、`officepreviewredir.microsoft.com`、`officeredir.microsoft.com`、`r.office.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `substrate.office.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `officehomeblobs.blob.core.windows.net` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `storage.live.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
| [Microsoft/PowerPlatform](Surge/Microsoft/PowerPlatform.list) | `api.admin.powerplatform.microsoft.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/power-platform/admin/online-requirements) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `uhf.microsoft.com` | [account.microsoft.com](https://account.microsoft.com/) | 官网链接或资源引用 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `download.visualstudio.microsoft.com` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | 官方网络清单或接口文档 |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `apis.live.net`、`g.live.com`、`go.microsoft.com`、`www.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311) | 官方网络清单或接口文档 |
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
| [Windows 系统服务 · Windows](Surge/Microsoft/Windows.list) | `adl.windows.com`、`fs.microsoft.com`、`inference.location.live.net` | [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 官方网络清单或接口文档 |

### Music 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Network 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Network/NIST](Surge/Network/NIST.list) | `time-b-g.nist.gov`、`time-b-wwv.nist.gov`、`time-c-b.nist.gov`、`time-c-g.nist.gov`、`time-c-wwv.nist.gov`、`time-d-b.nist.gov`、`time-d-g.nist.gov`、`time-d-wwv.nist.gov` | [tf.nist.gov](https://tf.nist.gov/tf-cgi/servers.cgi) | 官方授时节点 |
| [Network/NIST](Surge/Network/NIST.list) | `time-e-b.nist.gov`、`time-e-g.nist.gov`、`time-e-wwv.nist.gov`、`time-f-g.nist.gov` | [tf.nist.gov](https://tf.nist.gov/tf-cgi/servers.cgi) | 官方授时节点 |

### Productivity 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [百度网盘 · BaiduPan](Surge/Productivity/BaiduPan.list) | `pcsdata.baidu.com` | [yun.baidu.com](https://yun.baidu.com/union/) | 官网链接或资源引用 |
| [Proton协作与存储 · Proton](Surge/Productivity/Proton.list) | `calendar.proton.me`、`drive.proton.me`、`meet.proton.me`、`pass.proton.me`、`status.proton.me`、`wallet.proton.me` | [proton.me](https://proton.me/support/what-is-difference-between-proton-domains) | 官网链接或资源引用 |

### PublicService 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [加拿大政府 · GovCA](Surge/PublicService/GovCA.list) | `open.canada.ca` | [www.canada.ca](https://www.canada.ca/en.html) | 官网链接或资源引用 |
| [我的E政府 · GovTW](Surge/PublicService/GovTW.list) | `ws.www.gov.tw` | [www.gov.tw](https://www.gov.tw/) | 官网链接或资源引用 |

### Shopping 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Social 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### SpeedTest 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Transit 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

### Travel 服务核对

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |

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
| [Media/DisneyPlus](Surge/Media/DisneyPlus.list) | `*.disney.com`、`*.disney.io`、`*.disneystreaming.com`、`*.dssedge.com`、`*.starott.com`、`*.starplus.com` | [www.disneyplus.com](https://www.disneyplus.com/) | Disney+ 官方域名、流媒体边缘节点、Star+ 与账号注册 CDN（NS1 p09.nsone.net / DoH 核验） |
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
| [Network/GoogleDNS](Surge/Network/GoogleDNS.list) | `dns.google.com`、`2001:4860:4860::64/128`、`2001:4860:4860::6464/128` | [developers.google.com](https://developers.google.com/speed/public-dns) | Google Public DNS 备用域名与 DNS64 官方 IPv6 地址 |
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

## v2.0 全库后缀与 CDN 补全（第一批：AI / 购物 / 金融 / 云计算 / 开发 / 测速 / 网络）

将单品牌独占主域由零散精确主机统一升级为完整第一方后缀，并补齐经 Google DoH 与权威 NS 核验的静态 CDN 及辅助域；共享基础设施与多租户平台严格保持原精确边界。

| 规则文件 | 匹配范围 | 核对依据 | 说明 |
| --- | --- | --- | --- |
| [AI/AssemblyAI](Surge/AI/AssemblyAI.list) | `*.assemblyai.com` | [assemblyai.com](https://assemblyai.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [FLUX · BlackForestLabs](Surge/AI/BlackForestLabs.list) | `*.bfl.ai` | [bfl.ai](https://bfl.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Cerebras](Surge/AI/Cerebras.list) | `*.cerebras.ai` | [cerebras.ai](https://cerebras.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/ChatGPT](Surge/AI/ChatGPT.list) | `*.openaimerge.com` | [chatgpt.com](https://chatgpt.com/) | ChatGPT 静态资源 CDN 后缀（DoH 核验） |
| [AI/Civitai](Surge/AI/Civitai.list) | `*.civitai.com` | [civitai.com](https://civitai.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Cohere](Surge/AI/Cohere.list) | `*.cohere.com` | [cohere.com](https://cohere.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Coze](Surge/AI/Coze.list) | `*.coze.com` | [coze.com](https://coze.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/DeepMind](Surge/AI/DeepMind.list) | `*.deepmind.google` | [deepmind.google](https://deepmind.google/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Deepgram](Surge/AI/Deepgram.list) | `*.deepgram.com` | [deepgram.com](https://deepgram.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Dify](Surge/AI/Dify.list) | `*.dify.ai` | [dify.ai](https://dify.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/ElevenLabs](Surge/AI/ElevenLabs.list) | `*.elevenlabs.io` | [elevenlabs.io](https://elevenlabs.io/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Exa](Surge/AI/Exa.list) | `*.exa.ai` | [exa.ai](https://exa.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [fal平台 · Fal](Surge/AI/Fal.list) | `*.fal.ai`、`*.fal.run` | [fal.ai](https://fal.ai/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [AI/Fireworks](Surge/AI/Fireworks.list) | `*.fireworks.ai` | [fireworks.ai](https://fireworks.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Fish语音 · FishAudio](Surge/AI/FishAudio.list) | `*.fish.audio` | [fish.audio](https://fish.audio/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Genspark](Surge/AI/Genspark.list) | `*.genspark.ai` | [genspark.ai](https://genspark.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/GoogleLabs](Surge/AI/GoogleLabs.list) | `*.labs.google` | [labs.google](https://labs.google/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Groq](Surge/AI/Groq.list) | `*.groq.com` | [groq.com](https://groq.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Ideogram](Surge/AI/Ideogram.list) | `*.ideogram.ai` | [ideogram.ai](https://ideogram.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Kimi-API](Surge/AI/Kimi-API.list) | `*.kimi.ai`、`*.moonshot.ai` | [kimi.ai](https://kimi.ai/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [可灵 · Kling](Surge/AI/Kling.list) | `*.klingai.com` | [klingai.com](https://klingai.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/LMStudio](Surge/AI/LMStudio.list) | `*.lmstudio.ai` | [lmstudio.ai](https://lmstudio.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Lovable](Surge/AI/Lovable.list) | `*.lovable.dev` | [lovable.dev](https://lovable.dev/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Luma](Surge/AI/Luma.list) | `*.lumalabs.ai` | [lumalabs.ai](https://lumalabs.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Manus](Surge/AI/Manus.list) | `*.manus.im` | [manus.im](https://manus.im/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [MiniMax 国内 · MiniMaxCN](Surge/AI/MiniMaxCN.list) | `*.minimax.cn`、`*.minimaxi.com` | [minimax.cn](https://minimax.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [AI/Ollama](Surge/AI/Ollama.list) | `*.ollama.com` | [ollama.com](https://ollama.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/OpenRouter](Surge/AI/OpenRouter.list) | `*.openrouter.ai` | [openrouter.ai](https://openrouter.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/OpenWebUI](Surge/AI/OpenWebUI.list) | `*.openwebui.com` | [openwebui.com](https://openwebui.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Pika](Surge/AI/Pika.list) | `*.pika.art` | [pika.art](https://pika.art/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [通义千问网页版 · Qianwen](Surge/AI/Qianwen.list) | `*.qianwen.com` | [qianwen.com](https://qianwen.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Replicate](Surge/AI/Replicate.list) | `*.replicate.com` | [replicate.com](https://replicate.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Runway](Surge/AI/Runway.list) | `*.runway.com` | [runway.com](https://runway.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/SambaNova](Surge/AI/SambaNova.list) | `*.sambanova.ai` | [sambanova.ai](https://sambanova.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [硅基流动 · SiliconFlow](Surge/AI/SiliconFlow.list) | `*.siliconflow.com` | [siliconflow.com](https://siliconflow.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [硅基流动国内 · SiliconFlowCN](Surge/AI/SiliconFlowCN.list) | `*.siliconflow.cn` | [siliconflow.cn](https://siliconflow.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [讯飞星火 · Spark](Surge/AI/Spark.list) | `*.xfyun.cn` | [xfyun.cn](https://xfyun.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Stability](Surge/AI/Stability.list) | `*.stability.ai` | [stability.ai](https://stability.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [阶跃星辰 · StepFun](Surge/AI/StepFun.list) | `*.stepfun.com` | [stepfun.com](https://stepfun.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Suno](Surge/AI/Suno.list) | `*.suno.com` | [suno.com](https://suno.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Tavily](Surge/AI/Tavily.list) | `*.tavily.com` | [tavily.com](https://tavily.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/Together](Surge/AI/Together.list) | `*.together.ai` | [together.ai](https://together.ai/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [AI/V0](Surge/AI/V0.list) | `*.v0.app` | [v0.app](https://v0.app/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [智谱清言 · Zhipu](Surge/AI/Zhipu.list) | `*.bigmodel.cn`、`*.chatglm.cn`、`*.z.ai` | [bigmodel.cn](https://bigmodel.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `*.digitalocean.com`、`*.do.co` | [digitalocean.com](https://digitalocean.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Cloud/FlyIO](Surge/Cloud/FlyIO.list) | `*.fly.io` | [fly.io](https://fly.io/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `*.heroku.com` | [heroku.com](https://heroku.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Hetzner](Surge/Cloud/Hetzner.list) | `*.hetzner.cloud`、`*.hetzner.com` | [hetzner.cloud](https://hetzner.cloud/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [华为云 · HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `*.huaweicloud.com` | [huaweicloud.com](https://huaweicloud.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `*.linode.com` | [linode.com](https://linode.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `*.netlify.com` | [netlify.com](https://netlify.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/OVH](Surge/Cloud/OVH.list) | `*.ovhcloud.com` | [ovhcloud.com](https://ovhcloud.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/OracleCloud](Surge/Cloud/OracleCloud.list) | `*.oracle.com` | [oracle.com](https://oracle.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [七牛云 · Qiniu](Surge/Cloud/Qiniu.list) | `*.qiniu.com`、`*.qiniuapi.com` | [qiniu.com](https://qiniu.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Cloud/Railway](Surge/Cloud/Railway.list) | `*.railway.com` | [railway.com](https://railway.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Render](Surge/Cloud/Render.list) | `*.render.com` | [render.com](https://render.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Supabase](Surge/Cloud/Supabase.list) | `*.supabase.com` | [supabase.com](https://supabase.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [又拍云 · Upyun](Surge/Cloud/Upyun.list) | `*.upyun.com` | [upyun.com](https://upyun.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Cloud/Vercel](Surge/Cloud/Vercel.list) | `*.vercel.com`、`*.vercel-dns.com`、`*.vercel-status.com`、`*.zeit.co` | [vercel.com](https://vercel.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [火山引擎 · Volcengine](Surge/Cloud/Volcengine.list) | `*.volccdn.com`、`*.volcengine.com` | [volccdn.com](https://volccdn.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [PHP依赖管理 · Composer](Surge/Developer/Composer.list) | `*.getcomposer.org` | [getcomposer.org](https://getcomposer.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Debian系统 · Debian](Surge/Developer/Debian.list) | `*.debian.org` | [debian.org](https://debian.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Developer/Docker](Surge/Developer/Docker.list) | `*.dhi.io`、`*.dockerstatic.com` | [dhi.io](https://dhi.io/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [火狐浏览器 · Firefox](Surge/Developer/Firefox.list) | `*.firefox.com`、`*.firefoxusercontent.com` | [firefox.com](https://firefox.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Developer/JetBrains](Surge/Developer/JetBrains.list) | `*.jetbrains.net` | [jetbrains.net](https://jetbrains.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [容器编排 · Kubernetes](Surge/Developer/Kubernetes.list) | `*.k8s.io`、`*.kubernetes.io` | [k8s.io](https://k8s.io/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Linux内核 · LinuxKernel](Surge/Developer/LinuxKernel.list) | `*.kernel.org` | [kernel.org](https://kernel.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Developer/Maven](Surge/Developer/Maven.list) | `*.maven.org` | [maven.org](https://maven.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Mozilla开发者 · Mozilla](Surge/Developer/Mozilla.list) | `*.mozilla.org`、`*.mozilla.net`、`*.mozilla.com`、`*.mozgcp.net` | [mozilla.org](https://mozilla.org/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Developer/NVIDIA](Surge/Developer/NVIDIA.list) | `*.nvidia.com`、`*.geforce.com` | [nvidia.com](https://nvidia.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Node.js运行时 · NodeJS](Surge/Developer/NodeJS.list) | `*.nodejs.org` | [nodejs.org](https://nodejs.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [PHP语言 · PHP](Surge/Developer/PHP.list) | `*.php.net` | [php.net](https://php.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [pnpm软件包管理 · PNPM](Surge/Developer/PNPM.list) | `*.pnpm.io` | [pnpm.io](https://pnpm.io/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [PHP软件包 · Packagist](Surge/Developer/Packagist.list) | `*.packagist.org` | [packagist.org](https://packagist.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Developer/PyPI](Surge/Developer/PyPI.list) | `*.pythonhosted.org` | [pypi.org](https://pypi.org/) | PyPI 软件包分发与文档托管后缀（DoH 核验） |
| [深度学习框架 · PyTorch](Surge/Developer/PyTorch.list) | `*.pytorch.org` | [pytorch.org](https://pytorch.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Ruby语言 · Ruby](Surge/Developer/Ruby.list) | `*.ruby-lang.org` | [ruby-lang.org](https://ruby-lang.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Ruby软件包 · RubyGems](Surge/Developer/RubyGems.list) | `*.rubygems.org` | [rubygems.org](https://rubygems.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [机器学习框架 · TensorFlow](Surge/Developer/TensorFlow.list) | `*.tensorflow.org` | [tensorflow.org](https://tensorflow.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `*.visualstudio.com`、`*.vscode.dev`、`*.vsmarketplacebadges.dev` | [visualstudio.com](https://visualstudio.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Yarn软件包管理 · Yarn](Surge/Developer/Yarn.list) | `*.yarnpkg.com` | [yarnpkg.com](https://yarnpkg.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国农业银行 · ABC](Surge/Finance/ABC.list) | `*.abchina.com`、`*.abchina.com.cn` | [abchina.com](https://abchina.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `*.adyen.com` | [adyen.com](https://adyen.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Finance/Airwallex](Surge/Finance/Airwallex.list) | `*.airwallex.com` | [airwallex.com](https://airwallex.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [支付宝香港 · AlipayHK](Surge/Finance/AlipayHK.list) | `*.alipay.hk`、`*.alipayhk.com` | [alipay.hk](https://alipay.hk/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Finance/AlipayPlus](Surge/Finance/AlipayPlus.list) | `*.alipayplus.com` | [alipayplus.com](https://alipayplus.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Finance/Amex](Surge/Finance/Amex.list) | `*.americanexpress.com` | [americanexpress.com](https://americanexpress.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国银行 · BankOfChina](Surge/Finance/BankOfChina.list) | `*.bankofchina.com`、`*.boc.cn` | [bankofchina.com](https://bankofchina.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Finance/BankOfCommunications](Surge/Finance/BankOfCommunications.list) | `*.bankcomm.cn`、`*.bankcomm.com` | [bankcomm.cn](https://bankcomm.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [中国建设银行 · CCB](Surge/Finance/CCB.list) | `*.ccb.com`、`*.ccb.com.cn` | [ccb.com](https://ccb.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [中信银行 · CITIC](Surge/Finance/CITIC.list) | `*.citicbank.com` | [citicbank.com](https://citicbank.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国民生银行 · CMBC](Surge/Finance/CMBC.list) | `*.cmbc.com.cn` | [cmbc.com.cn](https://cmbc.com.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [招商银行 · ChinaMerchantsBank](Surge/Finance/ChinaMerchantsBank.list) | `*.cmbchina.com` | [cmbchina.com](https://cmbchina.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国工商银行 · ICBC](Surge/Finance/ICBC.list) | `*.icbc.com.cn` | [icbc.com.cn](https://icbc.com.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Finance/Mastercard](Surge/Finance/Mastercard.list) | `*.mastercard.com` | [mastercard.com](https://mastercard.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国邮政储蓄银行 · PSBC](Surge/Finance/PSBC.list) | `*.psbc.com` | [psbc.com](https://psbc.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `*.paypal.com`、`*.paypal.me`、`*.paypalobjects.com` | [paypal.com](https://paypal.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Finance/Payoneer](Surge/Finance/Payoneer.list) | `*.payoneer.com` | [payoneer.com](https://payoneer.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [浦发银行 · SPDB](Surge/Finance/SPDB.list) | `*.spdb.com.cn` | [spdb.com.cn](https://spdb.com.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `*.stripe.com`、`*.stripe.network`、`*.stripecdn.com` | [stripe.com](https://stripe.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [财付通 · Tenpay](Surge/Finance/Tenpay.list) | `*.tenpay.com` | [tenpay.com](https://tenpay.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国银联 · UnionPay](Surge/Finance/UnionPay.list) | `*.unionpay.com`、`*.unionpayintl.com` | [unionpay.com](https://unionpay.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Finance/Visa](Surge/Finance/Visa.list) | `*.visa.com` | [visa.com](https://visa.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Visa 中国 · VisaCN](Surge/Finance/VisaCN.list) | `*.visa.cn`、`*.visa.com.cn` | [visa.cn](https://visa.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [微信支付 · WeChatPay](Surge/Finance/WeChatPay.list) | `*.wechatpay.cn` | [wechatpay.cn](https://wechatpay.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Finance/Wise](Surge/Finance/Wise.list) | `*.wise-sandbox.com`、`*.wise.com`、`*.transferwise.com` | [wise-sandbox.com](https://wise-sandbox.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Network/AliDNS](Surge/Network/AliDNS.list) | `*.alidns.com` | [alidns.com](https://alidns.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Network/CloudflareDNS](Surge/Network/CloudflareDNS.list) | `*.cloudflare-dns.com` | [cloudflare-dns.com](https://cloudflare-dns.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Network/GoogleDNS](Surge/Network/GoogleDNS.list) | `*.dns.google` | [dns.google](https://dns.google/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Network/NTPPool](Surge/Network/NTPPool.list) | `*.pool.ntp.org` | [www.ntppool.org](https://www.ntppool.org/) | NTP Pool 全球区域授时池后缀（a.ntpns.org / DoH 核验） |
| [Network/Quad9](Surge/Network/Quad9.list) | `*.quad9.net` | [quad9.net](https://quad9.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [速卖通 · AliExpress](Surge/Shopping/AliExpress.list) | `*.aliexpress.com`、`*.aliexpress.us` | [aliexpress.com](https://aliexpress.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Shopping/Amazon](Surge/Shopping/Amazon.list) | `*.amazon.ca`、`*.amazon.co.jp`、`*.amazon.co.uk`、`*.amazon.com.au`、`*.amazon.de`、`*.amazon.es`、`*.amazon.fr`、`*.amazon.in`、`*.amazon.it`、`*.amazon.sg`、`*.ssl-images-amazon.com`、`*.amzn.to`、`*.amzn.eu`、`*.a.co` | [amazon.ca](https://amazon.ca/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Shopping/BestBuy](Surge/Shopping/BestBuy.list) | `*.bestbuy.com`、`*.bbystatic.com` | [bestbuy.com](https://bestbuy.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Shopping/Costco](Surge/Shopping/Costco.list) | `*.costco.com` | [costco.com](https://costco.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [当当网 · Dangdang](Surge/Shopping/Dangdang.list) | `*.dangdang.com` | [dangdang.com](https://dangdang.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Shopping/Etsy](Surge/Shopping/Etsy.list) | `*.etsy.com`、`*.etsystatic.com` | [etsy.com](https://etsy.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [华为商城 · HuaweiStore](Surge/Shopping/HuaweiStore.list) | `*.vmall.com`、`*.vmallres.com` | [vmall.com](https://vmall.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Shopping/Lazada](Surge/Shopping/Lazada.list) | `*.lazada.co.th`、`*.lazada.sg`、`*.lazada.com.my`、`*.lazada.com.ph`、`*.lazada.vn`、`*.lazada.co.id`、`*.lazcdn.com` | [lazada.co.th](https://lazada.co.th/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Shopping/Mercari](Surge/Shopping/Mercari.list) | `*.mercari.com`、`*.mercari.jp`、`*.mercdn.net` | [mercari.com](https://mercari.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [什么值得买 · SMZDM](Surge/Shopping/SMZDM.list) | `*.smzdm.com` | [smzdm.com](https://smzdm.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Shopping/Shein](Surge/Shopping/Shein.list) | `*.shein.com`、`*.ltwebstatic.com` | [shein.com](https://shein.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [苏宁易购 · Suning](Surge/Shopping/Suning.list) | `*.suning.com` | [suning.com](https://suning.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Shopping/Temu](Surge/Shopping/Temu.list) | `*.temu.com`、`*.kwcdn.com` | [temu.com](https://temu.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [唯品会 · Vipshop](Surge/Shopping/Vipshop.list) | `*.vip.com` | [vip.com](https://vip.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Shopping/Walmart](Surge/Shopping/Walmart.list) | `*.walmart.com`、`*.walmartimages.com` | [walmart.com](https://walmart.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `*.ebay.co.uk`、`*.ebay.com`、`*.ebayimg.com`、`*.ebay.de`、`*.ebay.com.au`、`*.ebay.ca`、`*.ebaystatic.com`、`*.ebaycdn.net`、`*.ebayrtm.com` | [ebay.co.uk](https://ebay.co.uk/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [SpeedTest/Fast](Surge/SpeedTest/Fast.list) | `*.fast.com` | [fast.com](https://fast.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/GoogleFiber](Surge/SpeedTest/GoogleFiber.list) | `*.googlefiber.net` | [googlefiber.net](https://googlefiber.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/LibreSpeed](Surge/SpeedTest/LibreSpeed.list) | `*.librespeed.org` | [librespeed.org](https://librespeed.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/MLab](Surge/SpeedTest/MLab.list) | `*.measurementlab.net` | [measurementlab.net](https://measurementlab.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/MSpeed](Surge/SpeedTest/MSpeed.list) | `*.speedtest.im` | [speedtest.im](https://speedtest.im/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/Meter](Surge/SpeedTest/Meter.list) | `*.meter.net` | [meter.net](https://meter.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/NPerf](Surge/SpeedTest/NPerf.list) | `*.nperf.com` | [nperf.com](https://nperf.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/Ookla](Surge/SpeedTest/Ookla.list) | `*.cdnst.net`、`*.speedtest.net`、`*.ooklaserver.net`、`*.ookla.com` | [cdnst.net](https://cdnst.net/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [SpeedTest/SpeedOfMe](Surge/SpeedTest/SpeedOfMe.list) | `*.speedof.me` | [speedof.me](https://speedof.me/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/SpeedtestCN](Surge/SpeedTest/SpeedtestCN.list) | `*.speedtest.cn` | [speedtest.cn](https://speedtest.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [SpeedTest/TestMy](Surge/SpeedTest/TestMy.list) | `*.testmy.net` | [testmy.net](https://testmy.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |

## v2.0 全库后缀与 CDN 补全（第二批：流媒体 / 音乐 / 游戏 / 社交 / 国内服务 / 办公 / 知识库）

将流媒体、音乐、游戏、社交与国内硬件/内容平台的单品牌独占主域统一升级为完整后缀，并补齐经 Google DoH 与权威 NS 核验的静态 CDN 及辅助域。

| 规则文件 | 匹配范围 | 核对依据 | 说明 |
| --- | --- | --- | --- |
| [中国移动 · ChinaMobile](Surge/China/ChinaMobile.list) | `*.10086.cn` | [10086.cn](https://10086.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [中国联通 · ChinaUnicom](Surge/China/ChinaUnicom.list) | `*.10010.com` | [10010.com](https://10010.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [豆瓣 · Douban](Surge/China/Douban.list) | `*.douban.com`、`*.doubanio.com` | [douban.com](https://douban.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [荣耀 · Honor](Surge/China/Honor.list) | `*.honor.com` | [honor.com](https://honor.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [China/Huawei](Surge/China/Huawei.list) | `*.hicloud.com`、`*.dbankcdn.com`、`*.harmonyos.com` | [consumer.huawei.com](https://consumer.huawei.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [IT之家 · ITHome](Surge/China/ITHome.list) | `*.ithome.com` | [ithome.com](https://ithome.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [China/NetEaseMail](Surge/China/NetEaseMail.list) | `*.yeah.net` | [yeah.net](https://yeah.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [OPPO手机 · OPPO](Surge/China/OPPO.list) | `*.oppo.com`、`*.oppomobile.com`、`*.heytap.com`、`*.heytapimage.com`、`*.heytapdl.com`、`*.coloros.com` | [oppo.com](https://oppo.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [vivo手机 · Vivo](Surge/China/Vivo.list) | `*.vivo.com`、`*.vivo.com.cn`、`*.vivoglobal.com` | [vivo.com](https://vivo.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [小米云服务 · XiaomiCloud](Surge/China/XiaomiCloud.list) | `*.mi.com`、`*.xiaomi.com`、`*.xiaomi.net`、`*.mi-img.com`、`*.miui.com`、`*.miwifi.com` | [mi.com](https://mi.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [迅雷 · Xunlei](Surge/China/Xunlei.list) | `*.xunlei.com`、`*.sandai.net`、`*.xycdn.com` | [xunlei.com](https://xunlei.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Game/Bungie](Surge/Game/Bungie.list) | `*.bungie.net` | [bungie.net](https://bungie.net/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/Faceit](Surge/Game/Faceit.list) | `*.faceit-cdn.net`、`*.faceit.com` | [faceit-cdn.net](https://faceit-cdn.net/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [糖豆人 · FallGuys](Surge/Game/FallGuys.list) | `*.fallguys.com` | [fallguys.com](https://fallguys.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/FinalFantasyXIV](Surge/Game/FinalFantasyXIV.list) | `*.finalfantasyxiv.com` | [finalfantasyxiv.com](https://finalfantasyxiv.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [堡垒之夜 · Fortnite](Surge/Game/Fortnite.list) | `*.fortnite.com` | [fortnite.com](https://fortnite.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/GeForceNow](Surge/Game/GeForceNow.list) | `*.geforcenow.com` | [geforcenow.com](https://geforcenow.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/GuildWars2](Surge/Game/GuildWars2.list) | `*.guildwars2.com`、`*.arena.net` | [guildwars2.com](https://guildwars2.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Game/HumbleBundle](Surge/Game/HumbleBundle.list) | `*.humblebundle.com` | [humblebundle.com](https://humblebundle.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/Itch](Surge/Game/Itch.list) | `*.itch.io` | [itch.io](https://itch.io/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [osu! · Osu](Surge/Game/Osu.list) | `*.ppy.sh` | [ppy.sh](https://ppy.sh/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/PUBG](Surge/Game/PUBG.list) | `*.pubg.com` | [pubg.com](https://pubg.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [绝地求生手游 · PUBGMobile](Surge/Game/PUBGMobile.list) | `*.pubgmobile.com` | [pubgmobile.com](https://pubgmobile.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [火箭联盟 · RocketLeague](Surge/Game/RocketLeague.list) | `*.rocketleague.com` | [rocketleague.com](https://rocketleague.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/Rockstar](Surge/Game/Rockstar.list) | `*.rockstargames.com`、`*.rsg.sc` | [rockstargames.com](https://rockstargames.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Game/SquareEnix](Surge/Game/SquareEnix.list) | `*.square-enix-games.com`、`*.square-enix.com` | [square-enix-games.com](https://square-enix-games.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [蒸汽平台 · SteamChina](Surge/Game/SteamChina.list) | `*.steamchina.com` | [steamchina.com](https://steamchina.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/TapTap](Surge/Game/TapTap.list) | `*.taptap.io` | [taptap.io](https://taptap.io/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [TapTap 国内 · TapTapCN](Surge/Game/TapTapCN.list) | `*.taptap.cn` | [taptap.cn](https://taptap.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Game/WeGame](Surge/Game/WeGame.list) | `*.wegame.com.cn`、`*.wegame.com` | [wegame.com.cn](https://wegame.com.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [战舰世界 · WorldOfWarships](Surge/Game/WorldOfWarships.list) | `*.worldofwarships.asia`、`*.worldofwarships.com`、`*.worldofwarships.eu` | [worldofwarships.asia](https://worldofwarships.asia/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [鸣潮 · WutheringWaves](Surge/Game/WutheringWaves.list) | `*.kurogames.com` | [wutheringwaves.kurogames.com](https://wutheringwaves.kurogames.com/) | 库洛游戏鸣潮官方主域（DoH 核验） |
| [Knowledge/Wikimedia](Surge/Knowledge/Wikimedia.list) | `*.wikibooks.org`、`*.wikifunctions.org`、`*.wikimediafoundation.org`、`*.wikiquote.org`、`*.wikiversity.org`、`*.wikivoyage.org`、`*.wiktionary.org` | [wikibooks.org](https://wikibooks.org/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Abema](Surge/Media/Abema.list) | `*.abema-tv.com`、`*.abema.io`、`*.ameba.jp` | [abema-tv.com](https://abema-tv.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [AcFun 弹幕视频网 · AcFun](Surge/Media/AcFun.list) | `*.acfun.cn`、`*.aixifan.com` | [acfun.cn](https://acfun.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/BBCiPlayer](Surge/Media/BBCiPlayer.list) | `*.bbc.co.uk`、`*.bbci.co.uk`、`*.bbc.com`、`*.bbc.net.uk` | [bbc.co.uk](https://bbc.co.uk/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [BIGO直播 · BigoLive](Surge/Media/BigoLive.list) | `*.bigo.tv` | [bigo.tv](https://bigo.tv/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `*.b23.tv`、`*.bstarstatic.com` | [b23.tv](https://b23.tv/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/BritBox](Surge/Media/BritBox.list) | `*.britbox.com` | [britbox.com](https://britbox.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [央视网 · CCTV](Surge/Media/CCTV.list) | `*.cctv.cn`、`*.cctv.com`、`*.cctvpic.com` | [cctv.cn](https://cctv.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Catchplay](Surge/Media/Catchplay.list) | `*.catchplay.com` | [catchplay.com](https://catchplay.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Channel4](Surge/Media/Channel4.list) | `*.channel4.com`、`*.c4assets.com` | [channel4.com](https://channel4.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Crunchyroll](Surge/Media/Crunchyroll.list) | `*.vrv.co` | [www.crunchyroll.com](https://www.crunchyroll.com/) | Crunchyroll 关联视频分发域（DoH 核验） |
| [Media/DAZN](Surge/Media/DAZN.list) | `*.dazn.com`、`*.dazndn.com` | [dazn.com](https://dazn.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Dailymotion](Surge/Media/Dailymotion.list) | `*.dailymotion.com`、`*.dmcdn.net`、`*.dai.ly` | [dailymotion.com](https://dailymotion.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/DiscoveryPlus](Surge/Media/DiscoveryPlus.list) | `*.discoveryplus.com` | [discoveryplus.com](https://discoveryplus.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Douyin](Surge/Media/Douyin.list) | `*.open-douyin.com` | [open-douyin.com](https://open-douyin.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/ESPN](Surge/Media/ESPN.list) | `*.espn.com`、`*.espncdn.com`、`*.espn.net` | [espn.com](https://espn.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Emby](Surge/Media/Emby.list) | `*.emby.media` | [emby.media](https://emby.media/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/FOD](Surge/Media/FOD.list) | `*.fujitv.co.jp` | [fujitv.co.jp](https://fujitv.co.jp/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Vudu · FandangoAtHome](Surge/Media/FandangoAtHome.list) | `*.vudu.com` | [vudu.com](https://vudu.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Fubo](Surge/Media/Fubo.list) | `*.fubo.tv` | [fubo.tv](https://fubo.tv/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Hotstar](Surge/Media/Hotstar.list) | `*.hotstar.com` | [hotstar.com](https://hotstar.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/ITVX](Surge/Media/ITVX.list) | `*.itv.com` | [itv.com](https://itv.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Jellyfin](Surge/Media/Jellyfin.list) | `*.jellyfin.org` | [jellyfin.org](https://jellyfin.org/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/JioCinema](Surge/Media/JioCinema.list) | `*.jiocinema.com` | [jiocinema.com](https://jiocinema.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Kick](Surge/Media/Kick.list) | `*.kick.com` | [kick.com](https://kick.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/LineTV](Surge/Media/LineTV.list) | `*.linetv.tw` | [linetv.tw](https://linetv.tw/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/MyTVSuper](Surge/Media/MyTVSuper.list) | `*.mytvsuper.com` | [mytvsuper.com](https://mytvsuper.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/ParamountPlus](Surge/Media/ParamountPlus.list) | `*.paramountplus.com`、`*.cbsivideo.com`、`*.cbsaavideo.com`、`*.pplusstatic.com` | [paramountplus.com](https://paramountplus.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Peacock](Surge/Media/Peacock.list) | `*.peacocktv.com` | [peacocktv.com](https://peacocktv.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Philo](Surge/Media/Philo.list) | `*.philo.com` | [philo.com](https://philo.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Plex](Surge/Media/Plex.list) | `*.plex.tv`、`*.plex.direct` | [plex.tv](https://plex.tv/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Pluto](Surge/Media/Pluto.list) | `*.pluto.tv` | [pluto.tv](https://pluto.tv/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Roku](Surge/Media/Roku.list) | `*.roku.com` | [roku.com](https://roku.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Sling电视 · SlingTV](Surge/Media/SlingTV.list) | `*.sling.com` | [sling.com](https://sling.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Streamable](Surge/Media/Streamable.list) | `*.streamable.com` | [streamable.com](https://streamable.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/TVer](Surge/Media/TVer.list) | `*.tver.jp` | [tver.jp](https://tver.jp/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Tidal](Surge/Media/Tidal.list) | `*.tidalhifi.com` | [tidalhifi.com](https://tidalhifi.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Tubi](Surge/Media/Tubi.list) | `*.tubitv.com` | [tubitv.com](https://tubitv.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [土豆视频 · Tudou](Surge/Media/Tudou.list) | `*.tudou.com` | [tudou.com](https://tudou.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/UNext](Surge/Media/UNext.list) | `*.unext.jp` | [unext.jp](https://unext.jp/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Viki](Surge/Media/Viki.list) | `*.viki.com` | [viki.com](https://viki.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Media/Vimeo](Surge/Media/Vimeo.list) | `*.vimeo.com`、`*.vimeocdn.com`、`*.vhx.tv` | [vimeo.com](https://vimeo.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Viu](Surge/Media/Viu.list) | `*.viu.com`、`*.viu.tv` | [viu.com](https://viu.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Media/Wowow](Surge/Media/Wowow.list) | `*.wowow.co.jp` | [wowow.co.jp](https://wowow.co.jp/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [央视频 · Yangshipin](Surge/Media/Yangshipin.list) | `*.yangshipin.cn` | [yangshipin.cn](https://yangshipin.cn/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [儿童版 · YouTubeKids](Surge/Media/YouTubeKids.list) | `*.youtubekids.com` | [youtubekids.com](https://youtubekids.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Audible](Surge/Music/Audible.list) | `*.audible.co.jp`、`*.audible.co.uk`、`*.audible.com`、`*.audible.de` | [audible.co.jp](https://audible.co.jp/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Music/Audiomack](Surge/Music/Audiomack.list) | `*.audiomack.com` | [audiomack.com](https://audiomack.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Bandcamp](Surge/Music/Bandcamp.list) | `*.bandcamp.com`、`*.bcbits.com` | [bandcamp.com](https://bandcamp.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Music/Castbox](Surge/Music/Castbox.list) | `*.castbox.fm` | [castbox.fm](https://castbox.fm/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Genie](Surge/Music/Genie.list) | `*.genie.co.kr` | [genie.co.kr](https://genie.co.kr/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/IHeart](Surge/Music/IHeart.list) | `*.iheart.com` | [iheart.com](https://iheart.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Joox](Surge/Music/Joox.list) | `*.i-joox.com`、`*.joox.com` | [i-joox.com](https://i-joox.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Music/Kugou](Surge/Music/Kugou.list) | `*.kugou.com`、`*.kgimg.com` | [kugou.com](https://kugou.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Music/Lizhi](Surge/Music/Lizhi.list) | `*.lizhi.fm` | [lizhi.fm](https://lizhi.fm/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Melon](Surge/Music/Melon.list) | `*.melon.co.kr`、`*.melon.com` | [melon.co.kr](https://melon.co.kr/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Music/Migu](Surge/Music/Migu.list) | `*.migu.cn`、`*.cmvideo.cn` | [migu.cn](https://migu.cn/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Music/Mixcloud](Surge/Music/Mixcloud.list) | `*.mixcloud.com` | [mixcloud.com](https://mixcloud.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Pandora](Surge/Music/Pandora.list) | `*.pandora.com` | [pandora.com](https://pandora.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/PocketCasts](Surge/Music/PocketCasts.list) | `*.pocketcasts.com` | [pocketcasts.com](https://pocketcasts.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Qobuz](Surge/Music/Qobuz.list) | `*.qobuz.com` | [qobuz.com](https://qobuz.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Shazam](Surge/Music/Shazam.list) | `*.shazam.com` | [shazam.com](https://shazam.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Xiaoyuzhou](Surge/Music/Xiaoyuzhou.list) | `*.xiaoyuzhoufm.com` | [xiaoyuzhoufm.com](https://xiaoyuzhoufm.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Music/Ximalaya](Surge/Music/Ximalaya.list) | `*.ximalaya.com`、`*.xmcdn.com` | [ximalaya.com](https://ximalaya.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `*.protonmail.com`、`*.pm.me`、`*.protonstatus.com` | [protonmail.com](https://protonmail.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `*.slack-imgs.com` | [slack-imgs.com](https://slack-imgs.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Social/Element](Surge/Social/Element.list) | `*.element.io` | [element.io](https://element.io/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Jitsi会议 · JitsiMeet](Surge/Social/JitsiMeet.list) | `*.jit.si`、`*.jitsi.net` | [jit.si](https://jit.si/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Social/Kakao](Surge/Social/Kakao.list) | `*.kakao.com`、`*.kakaocdn.net`、`*.kakaocorp.com`、`*.daum.net`、`*.daumcdn.net` | [kakao.com](https://kakao.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Mastodon.social · MastodonSocial](Surge/Social/MastodonSocial.list) | `*.mastodon.social` | [mastodon.social](https://mastodon.social/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Social/Matrix](Surge/Social/Matrix.list) | `*.matrix.org`、`*.matrix.to` | [matrix.org](https://matrix.org/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Social/Viber](Surge/Social/Viber.list) | `*.viber.com`、`*.viber.me` | [viber.com](https://viber.com/) | 单品牌独占主域升级为完整第一方后缀并补齐静态 CDN 与辅助域（DoH / NS 核验） |
| [Social/Webex](Surge/Social/Webex.list) | `*.webex.com` | [webex.com](https://webex.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |
| [Social/Whereby](Surge/Social/Whereby.list) | `*.whereby.com` | [whereby.com](https://whereby.com/) | 单品牌独占主域由精确主机升级为完整第一方后缀（DoH 核验） |

## v2.0 全库后缀与 CDN 补全（第三批：航空 / 交通 / 旅行 / 餐饮 / 物流 / 政务）

将 6 个生活与公共服务分类中的单品牌/单机构独占主域升级为完整第一方后缀，并补齐航旅图片 CDN；共享政务根域（gov.cn / gov.hk / gov.sg / gov.tw / gov.uk / canada.ca / sh.gov.cn / beijing.gov.cn 等）与跨业务共享域严格保持原精确边界。

| 规则文件 | 匹配范围 | 核对依据 | 说明 |
| --- | --- | --- | --- |
| [全日空 · ANA](Surge/Airlines/ANA.list) | `*.ana.co.jp` | [ana.co.jp](https://ana.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [亚洲航空 · AirAsia](Surge/Airlines/AirAsia.list) | `*.airasia.com` | [airasia.com](https://airasia.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [加拿大航空 · AirCanada](Surge/Airlines/AirCanada.list) | `*.aircanada.com` | [aircanada.com](https://aircanada.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中国国航 · AirChina](Surge/Airlines/AirChina.list) | `*.airchina.com.cn` | [airchina.com.cn](https://airchina.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新西兰航空 · AirNewZealand](Surge/Airlines/AirNewZealand.list) | `*.airnewzealand.com` | [airnewzealand.com](https://airnewzealand.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [美国航空 · AmericanAir](Surge/Airlines/AmericanAir.list) | `*.aa.com` | [aa.com](https://aa.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [英国航空 · BritishAirways](Surge/Airlines/BritishAirways.list) | `*.britishairways.com` | [britishairways.com](https://britishairways.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [国泰航空 · Cathay](Surge/Airlines/Cathay.list) | `*.cathaypacific.com` | [cathaypacific.com](https://cathaypacific.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中华航空 · ChinaAirlines](Surge/Airlines/ChinaAirlines.list) | `*.china-airlines.com` | [china-airlines.com](https://china-airlines.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [东方航空 · ChinaEastern](Surge/Airlines/ChinaEastern.list) | `*.ceair.com` | [ceair.com](https://ceair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [南方航空 · ChinaSouthern](Surge/Airlines/ChinaSouthern.list) | `*.csair.com` | [csair.com](https://csair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [达美航空 · Delta](Surge/Airlines/Delta.list) | `*.delta.com` | [delta.com](https://delta.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [长荣航空 · EVA](Surge/Airlines/EVA.list) | `*.evaair.com` | [evaair.com](https://evaair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [易捷航空 · EasyJet](Surge/Airlines/EasyJet.list) | `*.easyjet.com` | [easyjet.com](https://easyjet.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [阿联酋航空 · Emirates](Surge/Airlines/Emirates.list) | `*.emirates.com` | [emirates.com](https://emirates.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Airlines/FlightAware](Surge/Airlines/FlightAware.list) | `*.flightaware.com` | [flightaware.com](https://flightaware.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Airlines/Flightradar24](Surge/Airlines/Flightradar24.list) | `*.flightradar24.com` | [flightradar24.com](https://flightradar24.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [海南航空 · HainanAir](Surge/Airlines/HainanAir.list) | `*.hainanairlines.com`、`*.hnair.com` | [hainanairlines.com](https://hainanairlines.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [香港航空 · HongKongAirlines](Surge/Airlines/HongKongAirlines.list) | `*.hongkongairlines.com` | [hongkongairlines.com](https://hongkongairlines.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [日本航空 · JAL](Surge/Airlines/JAL.list) | `*.jal.co.jp` | [jal.co.jp](https://jal.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [汉莎航空 · Lufthansa](Surge/Airlines/Lufthansa.list) | `*.lufthansa.com` | [lufthansa.com](https://lufthansa.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [乐桃航空 · Peach](Surge/Airlines/Peach.list) | `*.flypeach.com` | [flypeach.com](https://flypeach.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [瑞安航空 · Ryanair](Surge/Airlines/Ryanair.list) | `*.ryanair.com` | [ryanair.com](https://ryanair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [酷航 · Scoot](Surge/Airlines/Scoot.list) | `*.flyscoot.com` | [flyscoot.com](https://flyscoot.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [深圳航空 · ShenzhenAir](Surge/Airlines/ShenzhenAir.list) | `*.shenzhenair.com` | [shenzhenair.com](https://shenzhenair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [四川航空 · SichuanAir](Surge/Airlines/SichuanAir.list) | `*.sichuanair.com` | [sichuanair.com](https://sichuanair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新加坡航空 · SingaporeAir](Surge/Airlines/SingaporeAir.list) | `*.singaporeair.com` | [singaporeair.com](https://singaporeair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [西南航空 · Southwest](Surge/Airlines/Southwest.list) | `*.southwest.com` | [southwest.com](https://southwest.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [春秋航空 · SpringAir](Surge/Airlines/SpringAir.list) | `*.ch.com`、`*.springairlines.com` | [ch.com](https://ch.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [土耳其航空 · TurkishAirlines](Surge/Airlines/TurkishAirlines.list) | `*.turkishairlines.com` | [turkishairlines.com](https://turkishairlines.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [航旅纵横 · Umetrip](Surge/Airlines/Umetrip.list) | `*.umetrip.com`、`*.umetrip.com.cn` | [umetrip.com](https://umetrip.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [美联航 · United](Surge/Airlines/United.list) | `*.united.com` | [united.com](https://united.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [飞常准 · VariFlight](Surge/Airlines/VariFlight.list) | `*.variflight.com` | [variflight.com](https://variflight.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [厦门航空 · XiamenAir](Surge/Airlines/XiamenAir.list) | `*.xiamenair.com` | [xiamenair.com](https://xiamenair.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Airlines/Zipair](Surge/Airlines/Zipair.list) | `*.zipair.net` | [zipair.net](https://zipair.net/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/Deliveroo](Surge/Food/Deliveroo.list) | `*.deliveroo.co.uk` | [deliveroo.co.uk](https://deliveroo.co.uk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [叮咚买菜 · Dingdong](Surge/Food/Dingdong.list) | `*.100.me` | [100.me](https://100.me/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [达美乐 · Dominos](Surge/Food/Dominos.list) | `*.dominos.com` | [dominos.com](https://dominos.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/DoorDash](Surge/Food/DoorDash.list) | `*.doordash.com` | [doordash.com](https://doordash.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [全家中国 · FamilyMart](Surge/Food/FamilyMart.list) | `*.familymart.com.cn` | [familymart.com.cn](https://familymart.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/Foodpanda](Surge/Food/Foodpanda.list) | `*.foodpanda.com`、`*.foodpanda.com.tw`、`*.foodpanda.hk`、`*.foodpanda.my`、`*.foodpanda.sg` | [foodpanda.com](https://foodpanda.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [Food/Grubhub](Surge/Food/Grubhub.list) | `*.grubhub.com` | [grubhub.com](https://grubhub.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [海底捞 · Haidilao](Surge/Food/Haidilao.list) | `*.haidilao.com` | [haidilao.com](https://haidilao.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [盒马 · Hema](Surge/Food/Hema.list) | `*.freshippo.com` | [freshippo.com](https://freshippo.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [喜茶 · HeyTea](Surge/Food/HeyTea.list) | `*.heytea.com` | [heytea.com](https://heytea.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/JustEat](Surge/Food/JustEat.list) | `*.just-eat.co.uk` | [just-eat.co.uk](https://just-eat.co.uk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [肯德基中国 · KFCChina](Surge/Food/KFCChina.list) | `*.kfc.com.cn` | [kfc.com.cn](https://kfc.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [瑞幸咖啡 · Luckin](Surge/Food/Luckin.list) | `*.lkcoffee.com` | [lkcoffee.com](https://lkcoffee.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [麦当劳 · McDonalds](Surge/Food/McDonalds.list) | `*.mcdonalds.com` | [mcdonalds.com](https://mcdonalds.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [麦当劳中国 · McDonaldsChina](Surge/Food/McDonaldsChina.list) | `*.mcdonalds.com.cn` | [mcdonalds.com.cn](https://mcdonalds.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/OpenTable](Surge/Food/OpenTable.list) | `*.opentable.ca`、`*.opentable.co.uk`、`*.opentable.com` | [opentable.ca](https://opentable.ca/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [必胜客中国 · PizzaHutChina](Surge/Food/PizzaHutChina.list) | `*.pizzahut.com.cn` | [pizzahut.com.cn](https://pizzahut.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [星巴克 · Starbucks](Surge/Food/Starbucks.list) | `*.starbucks.com` | [starbucks.com](https://starbucks.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [星巴克中国 · StarbucksChina](Surge/Food/StarbucksChina.list) | `*.starbucks.com.cn` | [starbucks.com.cn](https://starbucks.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [赛百味 · Subway](Surge/Food/Subway.list) | `*.subway.com` | [subway.com](https://subway.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [食べログ · Tabelog](Surge/Food/Tabelog.list) | `*.tabelog.com` | [tabelog.com](https://tabelog.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/TimHortons](Surge/Food/TimHortons.list) | `*.timhortons.com` | [timhortons.com](https://timhortons.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Food/UberEats](Surge/Food/UberEats.list) | `*.ubereats.com` | [ubereats.com](https://ubereats.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [澳大利亚邮政 · AustraliaPost](Surge/Logistics/AustraliaPost.list) | `*.auspost.com.au` | [auspost.com.au](https://auspost.com.au/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [加拿大邮政 · CanadaPost](Surge/Logistics/CanadaPost.list) | `*.canadapost-postescanada.ca` | [canadapost-postescanada.ca](https://canadapost-postescanada.ca/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中国邮政 · ChinaPost](Surge/Logistics/ChinaPost.list) | `*.chinapost.com.cn` | [chinapost.com.cn](https://chinapost.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中华邮政 · ChunghwaPost](Surge/Logistics/ChunghwaPost.list) | `*.post.gov.tw` | [post.gov.tw](https://post.gov.tw/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Logistics/DHL](Surge/Logistics/DHL.list) | `*.dhl.com` | [dhl.com](https://dhl.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Logistics/DPD](Surge/Logistics/DPD.list) | `*.dpd.com` | [dpd.com](https://dpd.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [德邦快递 · Deppon](Surge/Logistics/Deppon.list) | `*.deppon.com` | [deppon.com](https://deppon.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [邮政速递 · EMS](Surge/Logistics/EMS.list) | `*.ems.com.cn` | [ems.com.cn](https://ems.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Logistics/FedEx](Surge/Logistics/FedEx.list) | `*.fedex.com` | [fedex.com](https://fedex.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [京东物流 · JDL](Surge/Logistics/JDL.list) | `*.jdl.com` | [jdl.com](https://jdl.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [极兔速递 · JNT](Surge/Logistics/JNT.list) | `*.jtexpress.cn`、`*.jtexpress.com` | [jtexpress.cn](https://jtexpress.cn/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [日本邮便 · JapanPost](Surge/Logistics/JapanPost.list) | `*.japanpost.jp` | [japanpost.jp](https://japanpost.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [韩国邮政 · KoreaPost](Surge/Logistics/KoreaPost.list) | `*.epost.go.kr` | [epost.go.kr](https://epost.go.kr/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [快递100 · Kuaidi100](Surge/Logistics/Kuaidi100.list) | `*.kuaidi100.com` | [kuaidi100.com](https://kuaidi100.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [法国邮政 · LaPoste](Surge/Logistics/LaPoste.list) | `*.laposte.fr` | [laposte.fr](https://laposte.fr/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [皇家邮政 · RoyalMail](Surge/Logistics/RoyalMail.list) | `*.royalmail.com` | [royalmail.com](https://royalmail.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [顺丰国际 · SFInternational](Surge/Logistics/SFInternational.list) | `*.sf-international.com` | [sf-international.com](https://sf-international.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [申通快递 · STO](Surge/Logistics/STO.list) | `*.sto.cn` | [sto.cn](https://sto.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [佐川急便 · Sagawa](Surge/Logistics/Sagawa.list) | `*.sagawa-exp.co.jp` | [sagawa-exp.co.jp](https://sagawa-exp.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新加坡邮政 · SingPost](Surge/Logistics/SingPost.list) | `*.singpost.com` | [singpost.com](https://singpost.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [17TRACK · Tracking17](Surge/Logistics/Tracking17.list) | `*.17track.net` | [17track.net](https://17track.net/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Logistics/UPS](Surge/Logistics/UPS.list) | `*.ups.com` | [ups.com](https://ups.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [美国邮政 · USPS](Surge/Logistics/USPS.list) | `*.usps.com` | [usps.com](https://usps.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [圆通速递 · YTO](Surge/Logistics/YTO.list) | `*.yto.net.cn`、`*.yto56.com.cn` | [yto.net.cn](https://yto.net.cn/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [雅玛多 · Yamato](Surge/Logistics/Yamato.list) | `*.kuronekoyamato.co.jp` | [kuronekoyamato.co.jp](https://kuronekoyamato.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [韵达快递 · Yunda](Surge/Logistics/Yunda.list) | `*.yundaex.com` | [yundaex.com](https://yundaex.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中通快递 · ZTO](Surge/Logistics/ZTO.list) | `*.zto.com` | [zto.com](https://zto.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中国气象局 · CMA](Surge/PublicService/CMA.list) | `*.cma.cn`、`*.cma.gov.cn` | [cma.cn](https://cma.cn/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [台湾气象署 · CWA](Surge/PublicService/CWA.list) | `*.cwa.gov.tw` | [cwa.gov.tw](https://cwa.gov.tw/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [PublicService/GovernmentServices](Surge/PublicService/GovernmentServices.list) | `*.gjzwfw.gov.cn` | [gjzwfw.gov.cn](https://gjzwfw.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [广东政务服务网 · GuangdongGov](Surge/PublicService/GuangdongGov.list) | `*.gdzwfw.gov.cn` | [gdzwfw.gov.cn](https://gdzwfw.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [香港天文台 · HKO](Surge/PublicService/HKO.list) | `*.hko.gov.hk`、`*.weather.gov.hk` | [hko.gov.hk](https://hko.gov.hk/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [新加坡HealthHub · HealthHubSG](Surge/PublicService/HealthHubSG.list) | `*.healthhub.sg` | [healthhub.sg](https://healthhub.sg/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [国家医疗保障局 · HealthcareCN](Surge/PublicService/HealthcareCN.list) | `*.nhsa.gov.cn` | [nhsa.gov.cn](https://nhsa.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [智方便 · IAMSmart](Surge/PublicService/IAMSmart.list) | `*.iamsmart.gov.hk` | [iamsmart.gov.hk](https://iamsmart.gov.hk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [国家移民管理局 · ImmigrationCN](Surge/PublicService/ImmigrationCN.list) | `*.nia.gov.cn` | [nia.gov.cn](https://nia.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [日本气象厅 · JMA](Surge/PublicService/JMA.list) | `*.jma.go.jp` | [jma.go.jp](https://jma.go.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [江苏政务服务 · JiangsuGov](Surge/PublicService/JiangsuGov.list) | `*.jszwfw.gov.cn` | [jszwfw.gov.cn](https://jszwfw.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [中国法律服务网 · LegalAid](Surge/PublicService/LegalAid.list) | `*.12348.gov.cn` | [12348.gov.cn](https://12348.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新加坡LifeSG · LifeSG](Surge/PublicService/LifeSG.list) | `*.life.gov.sg` | [life.gov.sg](https://life.gov.sg/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [澳大利亚气象局 · MeteorologyAU](Surge/PublicService/MeteorologyAU.list) | `*.bom.gov.au` | [bom.gov.au](https://bom.gov.au/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [英国国家医疗服务 · NHS](Surge/PublicService/NHS.list) | `*.nhs.uk` | [www.nhs.uk](https://www.nhs.uk/) | 英国国家医疗服务体系 NHS 官方全站后缀（ns1.nhs.uk / DoH 核验） |
| [中央气象台 · NMC](Surge/PublicService/NMC.list) | `*.nmc.cn` | [nmc.cn](https://nmc.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [PublicService/ShanghaiGov](Surge/PublicService/ShanghaiGov.list) | `*.shanghai.gov.cn` | [shanghai.gov.cn](https://shanghai.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新加坡 Singpass · Singpass](Surge/PublicService/Singpass.list) | `*.singpass.gov.sg` | [singpass.gov.sg](https://singpass.gov.sg/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [国家社会保险公共服务平台 · SocialInsurance](Surge/PublicService/SocialInsurance.list) | `*.12333.gov.cn` | [12333.gov.cn](https://12333.gov.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [国家电网 95598 · StateGrid](Surge/PublicService/StateGrid.list) | `*.95598.cn` | [95598.cn](https://95598.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [北京交管服务 · Traffic12123](Surge/PublicService/Traffic12123.list) | `*.122.gov.cn` | [gab.122.gov.cn](https://gab.122.gov.cn/) | 中国交管 12123 全国各省市平台完整后缀（DoH 核验） |
| [中国天气网 · WeatherChina](Surge/PublicService/WeatherChina.list) | `*.weather.com.cn` | [weather.com.cn](https://weather.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新加坡气象署 · WeatherSG](Surge/PublicService/WeatherSG.list) | `*.weather.gov.sg` | [weather.gov.sg](https://weather.gov.sg/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [美国天气预报 · WeatherUS](Surge/PublicService/WeatherUS.list) | `*.weather.gov` | [weather.gov](https://weather.gov/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [美铁 · Amtrak](Surge/Transit/Amtrak.list) | `*.amtrak.com` | [amtrak.com](https://amtrak.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [安飞士 · Avis](Surge/Transit/Avis.list) | `*.avis.com` | [avis.com](https://avis.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [湾区捷运 · BART](Surge/Transit/BART.list) | `*.bart.gov` | [bart.gov](https://bart.gov/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [北京公交 · BeijingBus](Surge/Transit/BeijingBus.list) | `*.bjbus.com` | [bjbus.com](https://bjbus.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [曹操出行 · Caocao](Surge/Transit/Caocao.list) | `*.caocao.com.cn`、`*.caocaokeji.cn` | [caocao.com.cn](https://caocao.com.cn/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [Transit/Citymapper](Surge/Transit/Citymapper.list) | `*.citymapper.com` | [citymapper.com](https://citymapper.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [德铁 · DeutscheBahn](Surge/Transit/DeutscheBahn.list) | `*.bahn.de` | [bahn.de](https://bahn.de/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [一嗨租车 · EHi](Surge/Transit/EHi.list) | `*.1hai.cn` | [1hai.cn](https://1hai.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [日本铁路订票 · EkiNet](Surge/Transit/EkiNet.list) | `*.eki-net.com` | [eki-net.com](https://eki-net.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/Enterprise](Surge/Transit/Enterprise.list) | `*.enterprise.com` | [enterprise.com](https://enterprise.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [日本GO出租车 · GoTaxi](Surge/Transit/GoTaxi.list) | `*.goinc.jp` | [goinc.jp](https://goinc.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/Gojek](Surge/Transit/Gojek.list) | `*.gojek.com` | [gojek.com](https://gojek.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [赫兹 · Hertz](Surge/Transit/Hertz.list) | `*.hertz.com` | [hertz.com](https://hertz.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [货拉拉 · Huolala](Surge/Transit/Huolala.list) | `*.huolala.cn` | [huolala.cn](https://huolala.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [意大利Italo · Italo](Surge/Transit/Italo.list) | `*.italotreno.com` | [italotreno.com](https://italotreno.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [JR 东海 · JRCentral](Surge/Transit/JRCentral.list) | `*.jr-central.co.jp` | [jr-central.co.jp](https://jr-central.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [JR 东日本 · JREast](Surge/Transit/JREast.list) | `*.jreast.co.jp` | [jreast.co.jp](https://jreast.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [JR 西日本 · JRWest](Surge/Transit/JRWest.list) | `*.westjr.co.jp` | [westjr.co.jp](https://westjr.co.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [日本铁路通票 · JapanRailPass](Surge/Transit/JapanRailPass.list) | `*.japanrailpass-reservation.net` | [japanrailpass-reservation.net](https://japanrailpass-reservation.net/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/KMB](Surge/Transit/KMB.list) | `*.kmb.hk` | [kmb.hk](https://kmb.hk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/Lalamove](Surge/Transit/Lalamove.list) | `*.lalamove.com` | [lalamove.com](https://lalamove.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/Lyft](Surge/Transit/Lyft.list) | `*.lyft.com` | [lyft.com](https://lyft.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [纽约大都会运输署 · MTA](Surge/Transit/MTA.list) | `*.mta.info` | [mta.info](https://mta.info/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [港铁 · MTR](Surge/Transit/MTR.list) | `*.mtr.com.hk` | [mtr.com.hk](https://mtr.com.hk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [澳门交通事务局 · MacauTransport](Surge/Transit/MacauTransport.list) | `*.dsat.gov.mo` | [dsat.gov.mo](https://dsat.gov.mo/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [杭州地铁 · MetroHZ](Surge/Transit/MetroHZ.list) | `*.hzmetro.com` | [hzmetro.com](https://hzmetro.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [荷兰铁路 · NS](Surge/Transit/NS.list) | `*.ns.nl` | [ns.nl](https://ns.nl/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [英国国家铁路 · NationalRail](Surge/Transit/NationalRail.list) | `*.nationalrail.co.uk` | [nationalrail.co.uk](https://nationalrail.co.uk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [奥地利联邦铁路 · OeBB](Surge/Transit/OeBB.list) | `*.oebb.at`、`*.oebbtickets.at` | [oebb.at](https://oebb.at/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [巴黎公交 · RATP](Surge/Transit/RATP.list) | `*.ratp.fr` | [ratp.fr](https://ratp.fr/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [西班牙国家铁路 · Renfe](Surge/Transit/Renfe.list) | `*.renfe.com` | [renfe.com](https://renfe.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新加坡SMRT · SMRT](Surge/Transit/SMRT.list) | `*.smrt.com.sg` | [smrt.com.sg](https://smrt.com.sg/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [神州租车 · Shenzhou](Surge/Transit/Shenzhou.list) | `*.zuche.com`、`*.zuchecdn.com` | [zuche.com](https://zuche.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [新加坡SimplyGo · SimplyGo](Surge/Transit/SimplyGo.list) | `*.simplygo.com.sg` | [simplygo.com.sg](https://simplygo.com.sg/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Sixt租车 · Sixt](Surge/Transit/Sixt.list) | `*.sixt.com` | [sixt.com](https://sixt.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [新干线SmartEX · SmartEX](Surge/Transit/SmartEX.list) | `*.smart-ex.jp` | [smart-ex.jp](https://smart-ex.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [移动Suica · SuicaMobile](Surge/Transit/SuicaMobile.list) | `*.mobilesuica.com` | [mobilesuica.com](https://mobilesuica.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [台湾高铁 · THSR](Surge/Transit/THSR.list) | `*.thsrc.com.tw` | [thsrc.com.tw](https://thsrc.com.tw/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [台北捷运 · TaipeiMetro](Surge/Transit/TaipeiMetro.list) | `*.metro.taipei` | [metro.taipei](https://metro.taipei/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [台湾铁路 · TaiwanRail](Surge/Transit/TaiwanRail.list) | `*.railway.gov.tw` | [railway.gov.tw](https://railway.gov.tw/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [伦敦交通局 · TfL](Surge/Transit/TfL.list) | `*.tfl.gov.uk` | [tfl.gov.uk](https://tfl.gov.uk/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [东京地铁 · TokyoMetro](Surge/Transit/TokyoMetro.list) | `*.tokyometro.jp` | [tokyometro.jp](https://tokyometro.jp/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/Trainline](Surge/Transit/Trainline.list) | `*.thetrainline.com` | [thetrainline.com](https://thetrainline.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Transit/Zipcar](Surge/Transit/Zipcar.list) | `*.zipcar.com` | [zipcar.com](https://zipcar.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [雅高 · Accor](Surge/Travel/Accor.list) | `*.accor.com` | [accor.com](https://accor.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Travel/Agoda](Surge/Travel/Agoda.list) | `*.agoda.com`、`*.agoda.net` | [agoda.com](https://agoda.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [爱彼迎 · Airbnb](Surge/Travel/Airbnb.list) | `*.airbnb.com`、`*.muscache.com` | [airbnb.com](https://airbnb.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [爱彼迎中国 · AirbnbCN](Surge/Travel/AirbnbCN.list) | `*.airbnb.cn` | [airbnb.cn](https://airbnb.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Booking.com · Booking](Surge/Travel/Booking.list) | `*.booking.com`、`*.bstatic.com` | [booking.com](https://booking.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [Travel/Expedia](Surge/Travel/Expedia.list) | `*.expedia.com`、`*.trvl-media.com` | [expedia.com](https://expedia.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [飞猪 · Fliggy](Surge/Travel/Fliggy.list) | `*.fliggy.com` | [fliggy.com](https://fliggy.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [华住 · HWorld](Surge/Travel/HWorld.list) | `*.huazhu.com`、`*.hworld.com` | [huazhu.com](https://huazhu.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [希尔顿 · Hilton](Surge/Travel/Hilton.list) | `*.hilton.com` | [hilton.com](https://hilton.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [希尔顿中国 · HiltonCN](Surge/Travel/HiltonCN.list) | `*.hilton.com.cn` | [hilton.com.cn](https://hilton.com.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [首旅如家 · HomeInn](Surge/Travel/HomeInn.list) | `*.bthhotels.com` | [bthhotels.com](https://bthhotels.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Travel/Hostelworld](Surge/Travel/Hostelworld.list) | `*.hostelworld.com` | [hostelworld.com](https://hostelworld.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Hotels.com · Hotels](Surge/Travel/Hotels.list) | `*.hotels.com` | [hotels.com](https://hotels.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Hotels.com 中国 · HotelsCN](Surge/Travel/HotelsCN.list) | `*.hotels.cn` | [hotels.cn](https://hotels.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [凯悦 · Hyatt](Surge/Travel/Hyatt.list) | `*.hyatt.com` | [hyatt.com](https://hyatt.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [锦江 · JinJiang](Surge/Travel/JinJiang.list) | `*.jinjianghotels.com` | [jinjianghotels.com](https://jinjianghotels.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Travel/KKday](Surge/Travel/KKday.list) | `*.kkday.com` | [kkday.com](https://kkday.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [客路 · Klook](Surge/Travel/Klook.list) | `*.klook.com` | [klook.com](https://klook.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [马蜂窝 · Mafengwo](Surge/Travel/Mafengwo.list) | `*.mafengwo.cn` | [mafengwo.cn](https://mafengwo.cn/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [万豪 · Marriott](Surge/Travel/Marriott.list) | `*.marriott.com` | [marriott.com](https://marriott.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [去哪儿 · Qunar](Surge/Travel/Qunar.list) | `*.qunar.com`、`*.qunarzz.com` | [qunar.com](https://qunar.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [Travel/RakutenTravel](Surge/Travel/RakutenTravel.list) | `*.rakuten.com` | [rakuten.com](https://rakuten.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [天巡 · Skyscanner](Surge/Travel/Skyscanner.list) | `*.skyscanner.com`、`*.skyscanner.net` | [skyscanner.com](https://skyscanner.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [同程旅行 · Tongcheng](Surge/Travel/Tongcheng.list) | `*.ly.com` | [ly.com](https://ly.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Travel/Traveloka](Surge/Travel/Traveloka.list) | `*.traveloka.com` | [traveloka.com](https://traveloka.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |
| [Trip.com · TripCom](Surge/Travel/TripCom.list) | `*.trip.com`、`*.tripcdn.com` | [trip.com](https://trip.com/) | 单品牌/单机构独占主域升级为完整第一方后缀并补齐静态 CDN（DoH / NS 核验） |
| [途家 · Tujia](Surge/Travel/Tujia.list) | `*.tujia.com` | [tujia.com](https://tujia.com/) | 单品牌/单机构独占主域由精确主机升级为完整后缀（DoH 核验） |

## 第十六阶段 · 全库深度发现与独立核验升级（Apple / Google / Microsoft）

基于 Apple 101555、Microsoft 365 官方端点清单、权威 NS 及活区 DoH 独立核验，补齐三大生态遗漏的第一方后缀与官方主机，并修正 `BJMTR` 过宽公共二级后缀。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [京港地铁 · BJMTR](Surge/Transit/BJMTR.list) | `*.mtr.bj.cn` | [mtr.bj.cn](https://www.mtr.bj.cn/) | 修正过宽公共二级后缀 bj.cn 为京港地铁独占域 mtr.bj.cn（DoH 核验） |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `*.apple.co`、`*.apple.news`、`*.apple.com.cn`、`*.aaplimg.com`、`*.beatsbydre.com`、`*.apple-pay.com`、`iphonesubmissions.apple.com`、`supportmetrics.apple.com`、`metrics.apple.com`、`books.apple.com`、`fitness.apple.com`、`news.apple.com`、`news-edge.apple.com`、`news-client.apple.com`、`news-events.apple.com`、`applepay.cdn-apple.com`、`research.apple.com`、`machinelearning.apple.com`、`privacy.apple.com`、`security.apple.com`、`beta.apple.com`、`apple.com.akadns.net` | [support.apple.com](https://support.apple.com/en-us/101555) | Apple 官方网络清单（101555）及 *.ns.apple.com 权威域补全（DoH 核验） |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `*.appstore.com`、`ns.itunes.apple.com`、`sandbox.itunes.apple.com`、`client-api.itunes.apple.com`、`search.itunes.apple.com`、`sp.itunes.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | App Store 官方主机与 appstore.com 独占域补全（DoH 核验） |
| [Apple/AppleMaps](Surge/Apple/AppleMaps.list) | `*.ls.apple.com`、`gs-loc.apple.com`、`gs-loc-cn.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | Apple 地图与位置服务官方后缀 ls.apple.com 及定位主机补全（DoH 核验） |
| [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `amp-api.music.apple.com`、`amp-api-edge.music.apple.com`、`aod.itunes.apple.com`、`aod-ssl.itunes.apple.com`、`mvod.itunes.apple.com`、`streamingaudio.itunes.apple.com`、`musicstatus.itunes.apple.com`、`classical.music.apple.com`、`radio.itunes.apple.com` | [music.apple.com](https://music.apple.com/) | Apple Music / Classical / 音频流官方接口与媒体主机补全（DoH 核验） |
| [Apple/AppleTV](Surge/Apple/AppleTV.list) | `hls.itunes.apple.com`、`utscf.apple.com` | [tv.apple.com](https://tv.apple.com/) | Apple TV+ 流媒体与配置接口补全（DoH 核验） |
| [Apple/iCloud](Surge/Apple/iCloud.list) | `*.me.com`、`*.mac.com`、`*.apple-icloud.cn`、`*.icloud-sandbox.com` | [support.apple.com](https://support.apple.com/en-us/101555) | iCloud 历史邮箱域（me.com/mac.com）及云上贵州/沙箱官方域补全（DoH / NS 核验） |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `*.itunes.com`、`swquery.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | 升级 itunes.com 为完整第一方后缀并补全 swquery.apple.com（DoH 核验） |
| [Apple iMessage 与 FaceTime · Messaging](Surge/Apple/Messaging.list) | `facetime.apple.com`、`imessage.apple.com` | [support.apple.com](https://support.apple.com/en-us/101555) | FaceTime 与 iMessage 官方入口主机补全（DoH 核验） |
| [Apple/AppleIntelligence](Surge/Apple/AppleIntelligence.list) | `*.apple-dns.net` | [support.apple.com](https://support.apple.com/en-us/101555) | Apple 专用中继与第一方 DNS 后缀 apple-dns.net（a.ns.apple.com，DoH 核验） |
| [安卓系统 · Android](Surge/Google/Android.list) | `*.android.com`、`*.googlezip.net`、`*.androidify.com`、`wearos.google.com` | [www.android.com](https://www.android.com/) | Android 官方主域与 OTA 压缩域升级完整后缀（ns*.google.com，DoH 核验） |
| [谷歌浏览器 · Chrome](Surge/Google/Chrome.list) | `*.chrome.com`、`*.chromium.org`、`*.chromestatus.com`、`*.chromecast.com`、`*.chromeenterprise.google`、`*.chromebook.com`、`chrome.google.com`、`safebrowsing.googleapis.com`、`optimizationguide-pa.googleapis.com`、`clientservices.googleapis.com` | [www.google.com/chrome](https://www.google.com/chrome/) | Chrome / Chromium / Chromecast 官方域与核心安全/更新接口补全（DoH / NS 核验） |
| [Google/Gmail](Surge/Google/Gmail.list) | `*.googlemail.com`、`inbox.google.com` | [mail.google.com](https://mail.google.com/) | Gmail 官方备用域 googlemail.com 与入口补全（DoH / NS 核验） |
| [Google/Play](Surge/Google/Play.list) | `play.app.goo.gl`、`playatoms-pa.googleapis.com` | [play.google.com](https://play.google.com/) | Google Play 短链与官方接口补全（DoH 核验） |
| [Google/Cloud](Surge/Google/Cloud.list) | `*.cloud.google`、`*.googlecloud.com` | [cloud.google.com](https://cloud.google.com/) | Google Cloud 官方品牌后缀补全（ns*.google.com，DoH 核验） |
| [Google/Developers](Surge/Google/Developers.list) | `*.googlesource.com`、`*.opensource.google`、`*.fuchsia.dev`、`*.flutter.dev`、`*.dart.dev`、`*.angular.dev`、`*.angular.io`、`*.web.dev`、`*.material.io`、`*.bazel.build`、`*.protobuf.dev` | [developers.google.com](https://developers.google.com/) | Google 官方开源与开发者生态域补全（DoH / NS 核验） |
| [Google/Search](Surge/Google/Search.list) | `*.google.ae`、`*.google.at`、`*.google.be`、`*.google.ca`、`*.google.ch`、`*.google.co.id`、`*.google.co.il`、`*.google.co.in`、`*.google.co.jp`、`*.google.co.kr`、`*.google.co.nz`、`*.google.co.th`、`*.google.co.uk`、`*.google.co.ve`、`*.google.co.za`、`*.google.com.ar`、`*.google.com.au`、`*.google.com.br`、`*.google.com.co`、`*.google.com.eg`、`*.google.com.mx`、`*.google.com.my`、`*.google.com.ng`、`*.google.com.ph`、`*.google.com.pk`、`*.google.com.sa`、`*.google.com.sg`、`*.google.com.tr`、`*.google.com.tw`、`*.google.com.vn`、`*.google.cz`、`*.google.de`、`*.google.dk`、`*.google.es`、`*.google.fi`、`*.google.fr`、`*.google.gr`、`*.google.ie`、`*.google.it`、`*.google.nl`、`*.google.no`、`*.google.pl`、`*.google.pt`、`*.google.ro`、`*.google.se`、`*.g.co`、`*.g.page`、`*.googleblog.com`、`*.withgoogle.com`、`*.abc.xyz`、`*.about.google`、`*.safety.google`、`*.wellbeing.google`、`*.blog.google`、`goo.gl`、`trends.google.com`、`news.google.com`、`books.google.com`、`finance.google.com`、`flights.google.com`、`shopping.google.com`、`images.google.com`、`patents.google.com`、`artsandculture.google.com`、`earth.google.com`、`store.google.com` | [www.google.com](https://www.google.com/) | Google 各地区搜索 ccTLD 升级完整后缀，并补全官方短链与核心入口（DoH / NS 核验） |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `*.gvt1.com`、`*.gvt2.com`、`*.gvt3.com`、`*.1e100.net`、`*.pki.goog`、`*.recaptcha.net`、`*.ampproject.org`、`*.ampproject.net`、`*.xn--ngstr-lra8j.com`、`*.blogger.com`、`*.blogspot.com`、`*.waze.com`、`*.fitbit.com`、`*.nest.com`、`*.kaggle.com`、`*.waymo.com`、`*.registry.google`、`*.domains.google` | [about.google](https://about.google/products/) | Google 核心分发 CDN（gvt1/2/3、1e100、xn--ngstr-lra8j）、PKI/reCAPTCHA 与旗下官方产品域补全（不含广告追踪域，DoH / NS 核验） |
| [Microsoft/Account](Surge/Microsoft/Account.list) | `*.microsoftonline.com`、`*.microsoftonline-p.com`、`*.microsoftonline-p.net`、`*.microsoftazuread-sso.com`、`*.aadrm.com`、`*.azurerms.com`、`*.phonefactor.net`、`*.hip.live.com`、`login.windows-ppe.net` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7) | Microsoft 365 官方端点清单与 Entra ID 认证域升级补全（DoH / azure-dns 核验） |
| [Microsoft/Bing](Surge/Microsoft/Bing.list) | `*.bing.net`、`*.bingapis.com`、`*.virtualearth.net`、`*.appex.bing.com`、`*.bing.com.cn` | [www.bing.com](https://www.bing.com/) | Bing 搜索接口、资源域与 Bing 地图 virtualearth.net 补全（DoH / azure-dns 核验） |
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `*.copilot.com`、`*.cortana.ai` | [copilot.microsoft.com](https://copilot.microsoft.com/) | Microsoft Copilot 与 Cortana 官方后缀升级补全（DoH / azure-dns 核验） |
| [微软资讯 · MSN](Surge/Microsoft/MSN.list) | `*.msn.com`、`*.s-msn.com`、`*.msn.cn` | [www.msn.com](https://www.msn.com/) | MSN 主域与静态资源域升级完整后缀（DoH / azure-dns 核验） |
| [Microsoft/Office](Surge/Microsoft/Office.list) | `*.office.net`、`*.microsoft365.com`、`*.msocdn.com`、`*.o365weve.com`、`*.sway.com`、`*.sway-cdn.com`、`*.sway-extensions.com`、`*.onenote.net`、`*.yammer.com`、`*.yammerusercontent.com`、`*.assets-yammer.com`、`*.svc.ms`、`*.microsoftusercontent.com`、`*.usercontent.microsoft`、`*.static.microsoft`、`*.aria.microsoft.com`、`*.events.data.microsoft.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7) | Microsoft 365 官方端点清单中的 Office/Sway/Yammer/静态资源完整后缀补全（DoH / azure-dns 核验） |
| [Microsoft/OneDrive](Surge/Microsoft/OneDrive.list) | `*.1drv.com`、`*.sfx.ms`、`*.livefilestore.com` | [onedrive.live.com](https://onedrive.live.com/) | OneDrive 官方存储与下载后缀 1drv.com / sfx.ms / livefilestore.com 升级补全（DoH / azure-dns 核验） |
| [Microsoft/Outlook](Surge/Microsoft/Outlook.list) | `*.outlook.com`、`*.hotmail.com`、`*.acompli.net`、`*.mx.microsoft` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7) | Outlook / Hotmail / Outlook Mobile（acompli.net）官方域升级补全（DoH / azure-dns 核验） |
| [Microsoft/Teams](Surge/Microsoft/Teams.list) | `*.skypeassets.com`、`*.lync.com`、`*.sfbassets.com`、`skype.com`、`www.skype.com`、`login.skype.com`、`go.skype.com`、`web.skype.com` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7) | Microsoft Teams / Skype / Lync 官方通信域补全（DoH / azure-dns 核验） |
| [Windows 系统服务 · Windows](Surge/Microsoft/Windows.list) | `*.msftconnecttest.com`、`*.msftncsi.com`、`*.wns.windows.com`、`*.activity.windows.com`、`*.gfx.ms` | [endpoints.office.com](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7) | Windows 联网检测（NCSI）、推送（WNS）与资源域补全（DoH / azure-dns 核验） |
| [微软共享服务 · SharedServices](Surge/Microsoft/SharedServices.list) | `*.aka.ms`、`*.aspnetcdn.com`、`*.s-microsoft.com`、`*.getmicrosoftkey.com`、`*.microsoft.com.cn`、`*.msidentity.com` | [www.microsoft.com](https://www.microsoft.com/) | Microsoft 官方短链 aka.ms、静态资源与基础域升级补全（DoH / azure-dns 核验） |
| [Microsoft/Azure](Surge/Microsoft/Azure.list) | `*.azure.net`、`*.azure-apim.net`、`*.azure.cn`、`portal.cloudappsecurity.com`、`*.informationprotection.azure.com` | [azure.microsoft.com](https://azure.microsoft.com/) | Azure 官方服务域与 M365 安全控制台补全（保留多租户边界，DoH / azure-dns 核验） |

## 第十六阶段 · 全库深度发现与独立核验升级（Social / Media / Music）

基于 TLS SAN、CSP 响应头、权威 NS 集群与活区 DoH 独立核验，补齐社交、流媒体与音乐三大类 67 份服务遗漏的第一方域名与 CDN，剔除停放页、死域与第三方域。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Social/X](Surge/Social/X.list) | `*.twittercommunity.com`、`*.twitpic.com`、`*.twitterflightschool.com`、`*.xadsacademy.com`、`*.twtrdns.net` | [x.com](https://x.com/) | X / Twitter 开发者社区、历史图床、广告学院及权威 DNS 域补全（DoH / HTTP 跳转 / NS 核验） |
| [LINE](Surge/Social/LINE.list) | `*.line-beta.me`、`*.gcld-line.com`、`*.line-objects-dev.com` | [line.me](https://line.me/) | LINE 第一方测试与云对象域补全（linecorp.com / naver.jp NS，DoH 核验） |
| [Social/Discord](Surge/Social/Discord.list) | `*.discord-activities.com`、`*.watchanimeattheoffice.com` | [discord.com](https://discord.com/) | Discord 官方 Activities 与同 NS 集群第一方域补全（sima/gabe.ns.cloudflare.com，DoH 核验） |
| [Social/Facebook](Surge/Social/Facebook.list) | `*.fb.audio`、`*.fburl.com`、`*.accountkit.com` | [www.facebook.com](https://www.facebook.com/) | Meta / Facebook 音频、短链与认证域补全（*.ns.facebook.com，DoH 核验） |
| [Social/WhatsApp](Surge/Social/WhatsApp.list) | `*.whatsapp.cc`、`*.whatsapp.info` | [www.whatsapp.com](https://www.whatsapp.com/) | WhatsApp 官方附属域补全（*.ns.facebook.com / MarkMonitor，DoH 核验） |
| [Social/Reddit](Surge/Social/Reddit.list) | `*.redditmail.com`、`*.reddithelp.com`、`*.redditforbusiness.com`、`*.redditspace.com` | [www.reddit.com](https://www.reddit.com/) | Reddit 官方帮助、商业、邮件与活动域补全（DoH 核验） |
| [Social/Snapchat](Surge/Social/Snapchat.list) | `*.bitmoji.com`、`*.lensstudio.com`、`*.snapar.com`、`*.sc-corp.net`、`*.spectacles.com`、`*.feelinsonice.com`、`*.snapmap.com` | [www.snapchat.com](https://www.snapchat.com/) | Snapchat TLS SAN 与 CSP 实测发现的 Bitmoji / Lens Studio / Snap AR / Snap Map 域补全（DoH 核验） |
| [Social/LinkedIn](Surge/Social/LinkedIn.list) | `*.lynda.com`、`*.slidesharecdn.com`、`*.linkedin.at` | [www.linkedin.com](https://www.linkedin.com/) | LinkedIn CSP 实测关联域（Lynda / SlideShare CDN / 地区域）补全（DoH / azure-dns 核验） |
| [Social/Pinterest](Surge/Social/Pinterest.list) | `*.pinterest.at`、`*.pinterest.be`、`*.pinterest.cl`、`*.pinterest.co.kr`、`*.pinterest.com.mx`、`*.pinterest.dk`、`*.pinterest.ie`、`*.pinterest.nz`、`*.pinterest.ph`、`*.pinterest.pt`、`*.pinterest.se`、`*.pinterest.ch`、`*.pinterest.nl` | [www.pinterest.com](https://www.pinterest.com/) | Pinterest TLS SAN 实测各地区第一方 ccTLD 补全（ns*.pinterest.com，DoH 核验） |
| [Social/Bluesky](Surge/Social/Bluesky.list) | `*.atproto.com` | [bsky.app](https://bsky.app/) | Bluesky 官方 AT Protocol 协议域补全（bsky.app 页面引用，DoH 核验） |
| [Social/Signal](Surge/Social/Signal.list) | `*.signalfoundation.org`、`*.signalusers.org` | [signal.org](https://signal.org/) | Signal 基金会与官方支持/用户域补全（同 Cloudflare NS，DoH 核验） |
| [Social/Telegram](Surge/Social/Telegram.list) | `*.stel.com` | [telegram.org](https://telegram.org/) | Telegram 官方静态与安全登录域 stel.com 补全（同 googledomains NS，DoH 核验） |
| [微信 · WeChat](Surge/Social/WeChat.list) | `weixin110.qq.com`、`mmbiz.qpic.cn` | [weixin.qq.com](https://weixin.qq.com/) | 微信安全中心（weixin110.qq.com）与公众号图片 CDN（mmbiz.qpic.cn）补全（DoH 核验） |
| [微博 · Weibo](Surge/Social/Weibo.list) | `*.krcom.cn`、`*.wbimg.cn`、`*.wcdn.cn`、`*.weibo.com.cn` | [weibo.com](https://weibo.com/) | 微博 TLS SAN 实测发现的图片/视频 CDN 与备用域补全（ns*.sina.com.cn，DoH 核验） |
| [小红书 · Xiaohongshu](Surge/Social/Xiaohongshu.list) | `*.xhs.cn`、`*.xiaohongshu.net` | [www.xiaohongshu.com](https://www.xiaohongshu.com/) | 小红书短域与备用域补全（DoH 核验） |
| [知乎 · Zhihu](Surge/Social/Zhihu.list) | `*.zhihu.cn` | [www.zhihu.com](https://www.zhihu.com/) | 知乎国内短域 zhihu.cn 补全（DoH 核验） |
| [Social/Kakao](Surge/Social/Kakao.list) | `*.kakaobank.com`、`*.kakaopay.com`、`*.kakaogames.com`、`*.kakaotalk.com`、`*.kakao.co.kr`、`*.tistory.com`、`*.brunch.co.kr` | [www.kakao.com](https://www.kakao.com/) | Kakao 生态（KakaoTalk / Bank / Pay / Games / Daum Tistory & Brunch）第一方域补全（ns*.kakao.com / daum.net，DoH 核验） |
| [Media/TikTok](Surge/Media/TikTok.list) | `*.bytedapm.com`、`*.byteicdn.com`、`*.byteintl.com`、`*.byteintl.net`、`*.byteintlapi.com`、`*.byteintlstatic.com`、`*.bytehwm-row.com`、`*.ttlivecdn.com`、`*.ttoverseaus.net`、`*.byteoversea.net`、`*.tiktokglobalshop.com`、`*.tiktokshop.com` | [www.tiktok.com](https://www.tiktok.com/) | TikTok 页面 CSP 实测发现的海外字节 CDN / API / 直播与 TikTok Shop 第一方域补全（同 Akamai NS 集群，DoH 核验） |
| [Media/YouTube](Surge/Media/YouTube.list) | `yt4.googleusercontent.com`、`*.withyoutube.com`、`*.youtubefanfest.com`、`*.youtubemobilesupport.com`、`jnn-pa.googleapis.com` | [www.youtube.com](https://www.youtube.com/) | YouTube 官方附属域、头像资源主机及播放反爬校验接口补全（ns*.google.com，DoH 核验） |
| [网飞 · Netflix](Surge/Media/Netflix.list) | `*.netflix.com.sg` | [www.netflix.com](https://www.netflix.com/) | Netflix 新加坡区域域补全（ns.netflix.net，DoH 核验） |
| [迪士尼+ · DisneyPlus](Surge/Media/DisneyPlus.list) | `*.disney.co.uk`、`*.disney.co.jp`、`*.disney.asia`、`*.disney.my`、`*.disney.sg`、`*.go.com` | [www.disneyplus.com](https://www.disneyplus.com/) | Disney 官方地区域与集团主域 go.com 补全（twdcns.com / disneyinternational.net，DoH 核验） |
| [Media/HBO](Surge/Media/HBO.list) | `*.warnermediacdn.com`、`*.warnerbros.com`、`*.wb.com`、`*.hbomax.eu` | [www.max.com](https://www.max.com/) | Max / HBO 页面实测 WarnerMedia CDN 与华纳官方域补全（DoH / NS 核验） |
| [Media/Hulu](Surge/Media/Hulu.list) | `*.huluqa.com`、`*.huluaction.com`、`*.huluapp.com`、`*.hulugo.com`、`*.myhulu.com` | [www.hulu.com](https://www.hulu.com/) | Hulu 官方应用与跳转域补全（cscdns / akam.net，DoH 核验） |
| [Media/Spotify](Surge/Media/Spotify.list) | `*.spotifynewsroom.jp` | [open.spotify.com](https://open.spotify.com/) | Spotify 日本官方新闻中心域补全（nsone 同集群，DoH 核验） |
| [Media/Twitch](Surge/Media/Twitch.list) | `*.twitchcon.com`、`*.twitch.a2z.com` | [www.twitch.tv](https://www.twitch.tv/) | TwitchCon 与 Amazon/Twitch 内部服务后缀补全（DoH 核验） |
| [Media/DAZN](Surge/Media/DAZN.list) | `*.indazn.com`、`*.indaznlab.com` | [www.dazn.com](https://www.dazn.com/) | DAZN 页面实测发现的播放与 API 域 indazn.com 补全（DoH 核验） |
| [Media/Crunchyroll](Surge/Media/Crunchyroll.list) | `*.funimation.com`、`*.funimationsvc.com`、`*.crunchyrollsvc.com` | [www.crunchyroll.com](https://www.crunchyroll.com/) | Crunchyroll 服务端点与合并的 Funimation 官方域补全（DoH 核验） |
| [Media/ParamountPlus](Surge/Media/ParamountPlus.list) | `*.cbsi.com`、`*.cbsnews.com`、`*.cbs.com`、`*.paramount.com`、`*.paramount.tech`、`*.viacom.com`、`*.viacomcbs.com` | [www.paramountplus.com](https://www.paramountplus.com/) | Paramount+ / CBS / Viacom 官方同 NS 集群域补全（p09.nsone.net，DoH 核验） |
| [Media/Peacock](Surge/Media/Peacock.list) | `*.nbcuni.com`、`*.nbcuniversal.com`、`*.nbc.com` | [www.peacocktv.com](https://www.peacocktv.com/) | Peacock / NBCUniversal 官方主域补全（页面实测引用，DoH 核验） |
| [Media/Abema](Surge/Media/Abema.list) | `*.amebame.com`、`*.ameblo.jp`、`abematv.akamaized.net` | [abema.tv](https://abema.tv/) | Abema / CyberAgent Ameba 官方域与 Akamai 播放主机补全（DoH 核验） |
| [Media/Niconico](Surge/Media/Niconico.list) | `*.nicoseiga.jp`、`*.nicomanga.jp`、`*.dmc.nico`、`*.nico.ms`、`*.nicodic.jp`、`*.dwango.co.jp` | [www.nicovideo.jp](https://www.nicovideo.jp/) | Niconico / Dwango 视频流（dmc.nico）、短链（nico.ms）及静画/漫画域补全（DoH 核验） |
| [Media/TVer](Surge/Media/TVer.list) | `*.tver.co.jp`、`*.screens-lab.jp` | [tver.jp](https://tver.jp/) | TVer 株式会社与官方媒体域补全（DoH 核验） |
| [Media/UNext](Surge/Media/UNext.list) | `*.nxtv.jp` | [video.unext.jp](https://video.unext.jp/) | U-NEXT 媒体流与认证域 nxtv.jp 补全（ns*.unext.jp，DoH 核验） |
| [Media/MyTVSuper](Surge/Media/MyTVSuper.list) | `*.tvb.com`、`*.tvbanywhere.com`、`*.tvbusa.com`、`*.bigbigchannel.com.hk` | [www.mytvsuper.com](https://www.mytvsuper.com/) | TVB / myTV SUPER 官方域补全（DoH 核验） |
| [Media/LineTV](Surge/Media/LineTV.list) | `*.chocotv.com.tw` | [www.linetv.tw](https://www.linetv.tw/) | LINE TV 台湾运营方巧克科技原服务域补全（DoH 核验） |
| [哔哩哔哩 · Bilibili](Surge/Media/Bilibili.list) | `*.bilibili.cn`、`*.bili22.cn`、`*.bili23.cn`、`*.bili33.cn`、`*.bili2233.cn`、`*.bilicomic.com`、`*.bilicomics.com` | [www.bilibili.com](https://www.bilibili.com/) | B站 TLS SAN 实测 bilibili.cn 及官方短域/漫画域补全（DoH 核验） |
| [抖音 · Douyin](Surge/Media/Douyin.list) | `*.bytedns.net`、`*.bytednsdoc.com`、`*.bytegecko.com`、`*.zjbyte.com`、`*.huoshan.com`、`*.huoshanzhibo.com` | [www.douyin.com](https://www.douyin.com/) | 抖音 / 火山版与字节国内静态/资源域补全（vip*.alidns.com，DoH 核验） |
| [爱奇艺 · IQIYI](Surge/Media/IQIYI.list) | `*.71edge.net`、`*.iqiyiedge.net`、`*.suike.cn`、`*.gitv.cn`、`*.gitv.tv` | [www.iqiyi.com](https://www.iqiyi.com/) | 爱奇艺边缘 CDN、随刻及银河奇异果（GITV）官方域补全（DoH 核验） |
| [芒果 TV · MangoTV](Surge/Media/MangoTV.list) | `*.hunantv.com`、`*.imgo.tv`、`*.hifuntv.com`、`*.mgtv.cn` | [www.mgtv.com](https://www.mgtv.com/) | 芒果 TV TLS SAN 实测发现的湖南卫视/快乐阳光/IMGO 官方域补全（DoH 核验） |
| [虎牙直播 · Huya](Surge/Media/Huya.list) | `*.huya.info`、`*.huyakeji.com`、`*.duowan.com`、`*.yy.com`、`*.yystatic.com`、`*.huyalive.com` | [www.huya.com](https://www.huya.com/) | 虎牙 TLS SAN / CSP 实测发现的虎牙与 YY/多玩国内关联域补全（DoH 核验） |
| [优酷 · Youku](Surge/Media/Youku.list) | `*.alibaba-dme.com`、`*.hujing-dme.com`、`*.iytcdn.com` | [www.youku.com](https://www.youku.com/) | 优酷 TLS SAN 实测发现的阿里大文娱/虎鲸文娱与播放 CDN 域补全（alibabadns，DoH 核验） |
| [腾讯视频 · TencentVideo](Surge/Media/TencentVideo.list) | `*.vqq.com` | [v.qq.com](https://v.qq.com/) | 腾讯视频短域 vqq.com 补全（DoH 核验） |
| [QQ 音乐 · QQMusic](Surge/Media/QQMusic.list) | `*.kuwo.cn`、`*.koowo.com`、`y.gtimg.cn`、`dl.stream.qqmusic.qq.com`、`ws.stream.qqmusic.qq.com`、`isure.stream.qqmusic.qq.com` | [y.qq.com](https://y.qq.com/) | QQ 音乐音频流主机、静态资源与同属腾讯音乐（TME）的酷我音乐域补全（DoH 核验） |
| [央视网 · CCTV](Surge/Media/CCTV.list) | `*.cntv.cn`、`*.cntv.com.cn`、`*.cnr.cn`、`*.cctv.com.cn` | [www.cctv.com](https://www.cctv.com/) | 央视网 / CNTV / 央广网官方域补全（DoH 核验） |
| [央视频 · Yangshipin](Surge/Media/Yangshipin.list) | `*.yangshipin.com` | [www.yangshipin.cn](https://www.yangshipin.cn/) | 央视频 .com 官方域补全（DoH 核验） |
| [Media/Vimeo](Surge/Media/Vimeo.list) | `*.livestream.com`、`*.vimeopro.com` | [vimeo.com](https://vimeo.com/) | Vimeo 旗下 Livestream 与 Vimeo Pro 域补全（DoH 核验） |
| [Media/Plex](Surge/Media/Plex.list) | `*.plexapp.com`、`*.plex.bz`、`*.plex.services` | [www.plex.tv](https://www.plex.tv/) | Plex 官方服务端点与元数据域补全（DoH 核验） |
| [Media/BBCiPlayer](Surge/Media/BBCiPlayer.list) | `*.bbc.in`、`*.bbcverticals.com`、`*.bidi.net.uk` | [www.bbc.co.uk/iplayer](https://www.bbc.co.uk/iplayer) | BBC 短链与 BBC iPlayer 媒体流基础设施域补全（bbcdns.net，DoH 核验） |
| [Media/Hotstar](Surge/Media/Hotstar.list) | `*.hotstarext.com`、`*.hotstar-cdn.net`、`*.hotstar-labs.com` | [www.hotstar.com](https://www.hotstar.com/) | Hotstar 媒体 CDN 与扩展接口域补全（DoH 核验） |
| [Media/ITVX](Surge/Media/ITVX.list) | `*.itvstatic.com` | [www.itv.com](https://www.itv.com/) | ITVX 静态资源域补全（DoH 核验） |
| [Media/Roku](Surge/Media/Roku.list) | `*.rokutime.com`、`*.ravm.tv` | [www.roku.com](https://www.roku.com/) | Roku 官方服务域补全（DoH 核验） |
| [Media/Tubi](Surge/Media/Tubi.list) | `*.tubi.io`、`*.tubi.video` | [tubitv.com](https://tubitv.com/) | Tubi 视频与 API 域补全（DoH 核验） |
| [Sling电视 · SlingTV](Surge/Media/SlingTV.list) | `*.movetv.com`、`*.dishworld.com` | [www.sling.com](https://www.sling.com/) | Sling TV 底层流媒体平台 MoveTV / DishWorld 域补全（DoH 核验） |
| [Media/Pluto](Surge/Media/Pluto.list) | `*.plutotv.net` | [pluto.tv](https://pluto.tv/) | Pluto TV 媒体与配置域补全（viacomtech.net，DoH 核验） |
| [Media/BritBox](Surge/Media/BritBox.list) | `*.britbox.co.uk` | [www.britbox.com](https://www.britbox.com/) | BritBox 英国官方域补全（DoH 核验） |
| [Media/DiscoveryPlus](Surge/Media/DiscoveryPlus.list) | `*.discoveryplus.co.uk`、`*.discoveryplus.in`、`*.discovery.com`、`*.disco-api.com`、`*.dnitv.com` | [www.discoveryplus.com](https://www.discoveryplus.com/) | Discovery+ 区域域与播放接口 disco-api.com / dnitv.com 补全（DoH 核验） |
| [Media/Viki](Surge/Media/Viki.list) | `*.viki.io`、`*.soompi.com`、`*.soompi.io` | [www.viki.com](https://www.viki.com/) | Rakuten Viki 与旗下 Soompi 官方域补全（DoH 核验） |
| [Media/Emby](Surge/Media/Emby.list) | `*.mb3admin.com`、`*.embydata.com` | [emby.media](https://emby.media/) | Emby Premiere 授权验证（mb3admin.com）与数据域补全（同 Cloudflare NS，DoH 核验） |
| [Music/Kugou](Surge/Music/Kugou.list) | `*.kugou.net`、`*.fanxing.com` | [www.kugou.com](https://www.kugou.com/) | 酷狗音乐与繁星直播第一方域补全（*.kugou.net NS，DoH 核验） |
| [Music/Ximalaya](Surge/Music/Ximalaya.list) | `*.ximalayaos.com` | [www.ximalaya.com](https://www.ximalaya.com/) | 喜马拉雅官方生态域补全（页面实测引用，DoH 核验） |
| [Music/Migu](Surge/Music/Migu.list) | `*.miguvideo.com`、`*.migucloud.com` | [www.migu.cn](https://www.migu.cn/) | 咪咕视频与咪咕云官方域补全（DoH 核验） |
| [Music/Genie](Surge/Music/Genie.list) | `*.ktmusic.co.kr` | [www.genie.co.kr](https://www.genie.co.kr/) | Genie Music 运营方 KT Music 官方域补全（DoH 核验） |
| [Music/Pandora](Surge/Music/Pandora.list) | `*.p-cdn.us`、`*.p-cdn.com` | [www.pandora.com](https://www.pandora.com/) | Pandora 官方音频与静态资源 CDN 补全（ns*.p-cdn.us/com，DoH 核验） |
| [Music/IHeart](Surge/Music/IHeart.list) | `*.iheartradio.com`、`*.iheartmedia.com`、`*.ihrhls.com` | [www.iheart.com](https://www.iheart.com/) | iHeartRadio 官方主域与 HLS 音频流域补全（ultradns 同集群，DoH 核验） |
| [Music/PocketCasts](Surge/Music/PocketCasts.list) | `*.pca.st`、`*.shiftyjelly.com` | [pocketcasts.com](https://pocketcasts.com/) | Pocket Casts 短链 pca.st 与原开发商域补全（DoH 核验） |
| [Music/Audible](Surge/Music/Audible.list) | `*.audible.ca`、`*.audible.com.au`、`*.audible.fr`、`*.audible.it`、`*.audible.es`、`*.audible.in` | [www.audible.com](https://www.audible.com/) | Audible 全球各地区第一方站点补全（amzndns，DoH 核验） |
| [Music/Shazam](Surge/Music/Shazam.list) | `*.shz.am` | [www.shazam.com](https://www.shazam.com/) | Shazam 官方短链 shz.am 补全（DoH 核验） |
| [Music/Xiaoyuzhou](Surge/Music/Xiaoyuzhou.list) | `*.xyzcdn.net` | [www.xiaoyuzhoufm.com](https://www.xiaoyuzhoufm.com/) | 小宇宙播客静态资源 CDN 补全（DoH 核验） |
| [Music/Lizhi](Surge/Music/Lizhi.list) | `*.lizhifm.com` | [www.lizhi.fm](https://www.lizhi.fm/) | 荔枝 FM 官方主域补全（DoH 核验） |

## 第十六阶段 · 全库深度发现与独立核验升级（AI / Developer / Cloud / Network / Knowledge / SpeedTest）

基于 TLS SAN、CSP、HTTP 跳转与权威 NS 独立核验，补齐 AI、开发、云计算、网络、知识库与测速 6 大类 67 份服务的第一方域名，严格剔除非官方与停放域名。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [AI/Grok](Surge/AI/Grok.list) | `*.grokipedia.com`、`*.grokbot.com` | [grok.com](https://grok.com/) | xAI Grok 官方子产品域（grokipedia.com 与 grok.com 同 Cloudflare NS；grokbot.com 308 跳转至 https://x.ai/bot，DoH 核验） |
| [AI/OpenAI](Surge/AI/OpenAI.list) | `*.chat.com`、`community.openai.com`、`cookbook.openai.com`、`labs.openai.com` | [openai.com](https://openai.com/) | OpenAI 官方收购短域 chat.com（同 Cloudflare NS）及社区/文档主机补全（DoH 核验） |
| [AI/Claude](Surge/AI/Claude.list) | `*.clau.de`、`*.claudemcpcontent.com` | [claude.ai](https://claude.ai/) | Anthropic Claude 官方短域与 MCP 内容域补全（同 randy/isla.ns.cloudflare.com，DoH 核验） |
| [AI/Anthropic](Surge/AI/Anthropic.list) | `*.anthropic.ai` | [www.anthropic.com](https://www.anthropic.com/) | Anthropic 官方 .ai 品牌域补全（MarkMonitor，DoH 核验） |
| [AI/Perplexity](Surge/AI/Perplexity.list) | `*.pplx.ai`、`*.perplexity.com` | [www.perplexity.ai](https://www.perplexity.ai/) | Perplexity 官方短域 pplx.ai 与 .com 域补全（同 jessica/emerson.ns.cloudflare.com，DoH 核验） |
| [AI/Poe](Surge/AI/Poe.list) | `*.poecdn.net`、`*.poeusercontent.com`、`*.quoracdn.net` | [poe.com](https://poe.com/) | Poe TLS SAN 实测发现的静态与附件资源 CDN 补全（DoH 核验） |
| [AI/Midjourney](Surge/AI/Midjourney.list) | `*.mj.run` | [www.midjourney.com](https://www.midjourney.com/) | Midjourney 官方短链域 mj.run 补全（DoH 核验） |
| [Character.ai · CharacterAI](Surge/AI/CharacterAI.list) | `*.c.ai` | [character.ai](https://character.ai/) | Character.ai 官方短域 c.ai 补全（DoH 核验） |
| [AI/HuggingFace](Surge/AI/HuggingFace.list) | `*.huggingface.com`、`*.gradio.app` | [huggingface.co](https://huggingface.co/) | Hugging Face .com 域与旗下 Gradio 官方域补全（DoH 核验） |
| [AI/Cursor](Surge/AI/Cursor.list) | `*.anysphere.co`、`*.anysphere.inc`、`*.cursor-cdn.com` | [www.cursor.com](https://www.cursor.com/) | Cursor 母公司 Anysphere 与资源 CDN 域补全（DoH 核验） |
| [Windsurf](Surge/AI/Windsurf.list) | `*.codeiumdata.com`、`*.exafunction.com` | [windsurf.com](https://windsurf.com/) | Windsurf / Codeium 官方数据与母公司域补全（DoH 核验） |
| [Kimi 智能助手 · Kimi](Surge/AI/Kimi.list) | `moonshot.cn`、`www.moonshot.cn` | [kimi.moonshot.cn](https://kimi.moonshot.cn/) | 月之暗面官网主域（与 Kimi-API 保持精确拆分，DoH 核验） |
| [DeepL](Surge/AI/DeepL.list) | `*.deepl-partners.com` | [www.deepl.com](https://www.deepl.com/) | DeepL 官网页面实测引用第一方域补全（DoH 核验） |
| [Bolt.new · Bolt](Surge/AI/Bolt.list) | `*.webcontainer.io`、`*.webcontainer-api.io`、`*.stackblitz.io` | [bolt.new](https://bolt.new/) | Bolt.new / StackBlitz WebContainer 运行时官方域补全（同 zoe/igor.ns.cloudflare.com，DoH 核验） |
| [Replit](Surge/AI/Replit.list) | `*.repl.it`、`*.replitcdn.com` | [replit.com](https://replit.com/) | Replit 官方短域与静态资源 CDN 补全（DoH 核验） |
| [AI/ElevenLabs](Surge/AI/ElevenLabs.list) | `*.elevenlabs.com` | [elevenlabs.io](https://elevenlabs.io/) | ElevenLabs .com 官方域补全（DoH 核验） |
| [AI/Cohere](Surge/AI/Cohere.list) | `*.cohere.ai` | [cohere.com](https://cohere.com/) | Cohere .ai 官方域补全（DoH 核验） |
| [AI/Ollama](Surge/AI/Ollama.list) | `*.ollama.ai` | [ollama.com](https://ollama.com/) | Ollama .ai 官方域补全（DoH 核验） |
| [AI/V0](Surge/AI/V0.list) | `*.v0.dev` | [v0.dev](https://v0.dev/) | Vercel v0 官方主域 v0.dev 补全（vercel-dns.com，DoH 核验） |
| [Developer/GitHub](Surge/Developer/GitHub.list) | `*.githubnext.com`、`*.github.community`、`*.github.new`、`*.git.io`、`*.gh.io`、`*.dependabot.com`、`*.githubuniverse.com`、`*.opensource.guide`、`*.octocaptcha.com`、`*.myoctocat.com` | [github.com](https://github.com/) | GitHub CSP 实测及官方生态域（GitHub Next / Dependabot / OctoCaptcha / 短链等，nsone/azure-dns，DoH 核验） |
| [Developer/GitLab](Surge/Developer/GitLab.list) | `*.gitlab.net`、`*.gitlab.org`、`*.gitter.im` | [gitlab.com](https://gitlab.com/) | GitLab 基础设施/源码域与 Gitter 官方域补全（同 Cloudflare NS，DoH 核验） |
| [Developer/Bitbucket](Surge/Developer/Bitbucket.list) | `*.bytebucket.org`、`*.bitbucket.com` | [bitbucket.org](https://bitbucket.org/) | Bitbucket CSP / TLS SAN 实测附件域 bytebucket.org 与 bitbucket.com 补全（DoH 核验） |
| [Developer/Crates](Surge/Developer/Crates.list) | `*.docs.rs`、`*.rustsec.org` | [crates.io](https://crates.io/) | Rust Crates 官方文档站 docs.rs 与安全公告站 rustsec.org 补全（crates.io 页面引用，DoH 核验） |
| [Developer/JetBrains](Surge/Developer/JetBrains.list) | `*.jb.gg`、`*.kotlinlang.org`、`*.ktor.io`、`*.intellij.net` | [www.jetbrains.com](https://www.jetbrains.com/) | JetBrains 短链 jb.gg、Kotlin / Ktor 与 IntelliJ 官方域补全（DoH 核验） |
| [Mozilla开发者 · Mozilla](Surge/Developer/Mozilla.list) | `*.mozillafoundation.org`、`*.thunderbird.net`、`*.mozilla.ai`、`*.mozilla.vc`、`*.mozaws.net`、`*.allizom.org` | [www.mozilla.org](https://www.mozilla.org/) | Mozilla 基金会、Thunderbird 与基础设施域补全（mozilla.org 页面引用，DoH 核验） |
| [Sentry](Surge/Developer/Sentry.list) | `*.getsentry.net`、`*.sentry.dev`、`*.sentry-cdn.com` | [sentry.io](https://sentry.io/) | Sentry CSP 实测发现的 SDK CDN 与开发域补全（DoH 核验） |
| [英伟达开发者 · NVIDIA](Surge/Developer/NVIDIA.list) | `*.nvidia.co.jp`、`*.nvidia.co.kr`、`*.nvidia.asia`、`*.nvidia.be`、`*.nvidia.in`、`*.nvidia.eu`、`*.nvidia.de`、`*.nvidia.fr`、`*.nvidia.co.uk`、`*.nvidia.tw`、`*.mellanox.com`、`*.gputechconf.com` | [www.nvidia.com](https://www.nvidia.com/) | NVIDIA TLS SAN 实测全球各地区站点、Mellanox 与 GTC 官方域补全（nsone 同集群，DoH 核验） |
| [Developer/Docker](Surge/Developer/Docker.list) | `*.compose-spec.io`、`*.mobyproject.org` | [www.docker.com](https://www.docker.com/) | Docker 生态 Compose 规范与 Moby 项目官方域补全（DoH 核验） |
| [Developer/NPM](Surge/Developer/NPM.list) | `*.npm.community` | [www.npmjs.com](https://www.npmjs.com/) | npm 官方社区域补全（nsone 同 GitHub/npm 集群，DoH 核验） |
| [Python语言 · Python](Surge/Developer/Python.list) | `python.org`、`bugs.python.org`、`discuss.python.org` | [www.python.org](https://www.python.org/) | Python 官网裸域、社区与缺陷追踪主机补全（与 PyPI 保持精确拆分，DoH 核验） |
| [Developer/StackOverflow](Surge/Developer/StackOverflow.list) | `*.stackexchange.com`、`*.sstatic.net`、`*.stackoverflow.blog`、`*.serverfault.com`、`*.superuser.com`、`*.askubuntu.com`、`*.mathoverflow.net`、`*.stackapps.com`、`*.stackoverflow.co` | [stackoverflow.com](https://stackoverflow.com/) | Stack Exchange 全系站点与静态资源域 sstatic.net 补全（同 damian/sureena.ns.cloudflare.com，DoH 核验） |
| [Tailscale](Surge/Developer/Tailscale.list) | `*.tailscale.dev` | [tailscale.com](https://tailscale.com/) | Tailscale 官方开发者域补全（DoH 核验） |
| [Postman](Surge/Developer/Postman.list) | `*.pstmn.io`、`*.postman.co` | [www.postman.com](https://www.postman.com/) | Postman 官方短域与云端服务域补全（DoH 核验） |
| [Raycast](Surge/Developer/Raycast.list) | `*.ray.so`、`*.raycast.app` | [www.raycast.com](https://www.raycast.com/) | Raycast 官方代码分享工具 ray.so 与应用域补全（DoH 核验） |
| [Debian系统 · Debian](Surge/Developer/Debian.list) | `*.debian.net` | [www.debian.org](https://www.debian.org/) | Debian 项目社区与镜像基础设施域 debian.net 补全（DoH 核验） |
| [Ubuntu系统 · Ubuntu](Surge/Developer/Ubuntu.list) | `*.canonical.com`、`*.launchpad.net`、`*.launchpadlibrarian.net`、`*.snapcraft.io`、`archive.ubuntu.com`、`security.ubuntu.com`、`packages.ubuntu.com`、`changelogs.ubuntu.com`、`discourse.ubuntu.com`、`wiki.ubuntu.com`、`www.ubuntu.com`、`cdimage.ubuntu.com`、`cloud-images.ubuntu.com`、`old-releases.ubuntu.com`、`ports.ubuntu.com`、`esm.ubuntu.com`、`motd.ubuntu.com` | [ubuntu.com](https://ubuntu.com/) | Ubuntu 软件源（archive/security/ports/cdimage）、Canonical、Launchpad 与 Snapcraft 补全（ns*.canonical.com，DoH 核验） |
| [容器编排 · Kubernetes](Surge/Developer/Kubernetes.list) | `*.k8s.dev`、`*.cncf.io` | [kubernetes.io](https://kubernetes.io/) | Kubernetes 社区域 k8s.dev 与 CNCF 官方域补全（DoH 核验） |
| [Node.js运行时 · NodeJS](Surge/Developer/NodeJS.list) | `*.openjsf.org` | [nodejs.org](https://nodejs.org/) | OpenJS 基金会官方域补全（DoH 核验） |
| [Developer/Maven](Surge/Developer/Maven.list) | `*.sonatype.org`、`*.sonatype.com` | [central.sonatype.com](https://central.sonatype.com/) | Maven Central 运营方 Sonatype 官方域补全（DoH 核验） |
| [PHP软件包 · Packagist](Surge/Developer/Packagist.list) | `*.packagist.com` | [packagist.org](https://packagist.org/) | Private Packagist 官方域补全（DoH 核验） |
| [Developer/VSCode](Surge/Developer/VSCode.list) | `vscode.blob.core.windows.net` | [code.visualstudio.com](https://code.visualstudio.com/docs/setup/network) | VS Code 官方网络文档中的安装包存储主机补全（DoH 核验） |
| [Cloud/Cloudflare](Surge/Cloud/Cloudflare.list) | `*.cloudflarestream.com`、`*.videodelivery.net`、`*.imagedelivery.net`、`*.cloudflarewarp.com`、`*.cfargotunnel.com`、`*.argotunnel.com`、`*.cloudflare.tv`、`*.cfdata.org` | [www.cloudflare.com](https://www.cloudflare.com/) | Cloudflare CSP 实测及官方 WARP / Tunnel / Stream / Images 域补全（DoH / NS 核验） |
| [Cloud/AWS](Surge/Cloud/AWS.list) | `*.aws.training`、`*.repost.aws`、`*.skillbuilder.aws` | [aws.amazon.com](https://aws.amazon.com/) | AWS re:Post 与官方培训门户域补全（DoH 核验） |
| [阿里云 · Aliyun](Surge/Cloud/Aliyun.list) | `*.aliyun.cn`、`*.aliyun-inc.com`、`*.alicloud.com`、`*.hichina.com` | [www.aliyun.com](https://www.aliyun.com/) | 阿里云国内备用域与万网（HiChina）官方域补全（ns*.aliyun.com / hichina.com，DoH 核验） |
| [百度智能云 · BaiduCloud](Surge/Cloud/BaiduCloud.list) | `*.baidubce.com`、`*.bdydns.com`、`*.baiduyundns.com` | [cloud.baidu.com](https://cloud.baidu.com/) | 百度智能云主域 baidubce.com 与官方 DNS 域补全（DoH / NS 核验） |
| [华为云 · HuaweiCloud](Surge/Cloud/HuaweiCloud.list) | `*.huaweicloud.cn`、`*.huaweicloudapis.com`、`*.huaweicloud-dns.com`、`*.huaweicloud-dns.net`、`*.huaweicloud-dns.org`、`*.huaweicloud-dns.cn`、`*.hc-cdn.com`、`*.hiascend.com`、`*.hikunpeng.com` | [www.huaweicloud.com](https://www.huaweicloud.com/) | 华为云 API / DNS / 静态 CDN 及昇腾/鲲鹏官方域补全（hwclouds-dns，DoH 核验） |
| [腾讯云 · TencentCloud](Surge/Cloud/TencentCloud.list) | `*.tencentcloud.com.cn` | [cloud.tencent.com](https://cloud.tencent.com/) | 腾讯云国内官方域补全（DoH 核验） |
| [Cloud/Netlify](Surge/Cloud/Netlify.list) | `*.netlifyglobalcdn.com`、`*.bitballoon.com` | [www.netlify.com](https://www.netlify.com/) | Netlify TLS SAN 实测全局 CDN 与历史品牌域补全（DoH 核验） |
| [Cloud/Vercel](Surge/Cloud/Vercel.list) | `*.vercel-storage.com`、`*.vercel.sh`、`*.vercel.live`、`*.nextjs.org`、`*.turborepo.com`、`*.turbo.build` | [vercel.com](https://vercel.com/) | Vercel 存储/预览域及旗下 Next.js / Turborepo 官方域补全（vercel-dns.com，DoH 核验） |
| [Cloud/Heroku](Surge/Cloud/Heroku.list) | `*.herokucdn.com`、`*.herokudns.com`、`*.herokuspace.com` | [www.heroku.com](https://www.heroku.com/) | Heroku 页面实测 CDN 与 DNS 域补全（DoH 核验） |
| [Cloud/FlyIO](Surge/Cloud/FlyIO.list) | `*.flyio.net` | [fly.io](https://fly.io/) | Fly.io 页面实测静态资源域补全（DoH 核验） |
| [Cloud/OracleCloud](Surge/Cloud/OracleCloud.list) | `*.oracleimg.com`、`*.ateam-oracle.com`、`*.java.com`、`*.java.net`、`*.mysql.com`、`*.virtualbox.org` | [www.oracle.com](https://www.oracle.com/) | Oracle TLS SAN 实测资源域及旗下 Java / MySQL / VirtualBox 官方域补全（dns.oraclecloud.net，DoH 核验） |
| [Cloud/DigitalOcean](Surge/Cloud/DigitalOcean.list) | `*.digitalocean.net` | [www.digitalocean.com](https://www.digitalocean.com/) | DigitalOcean 官方网络域补全（DoH 核验） |
| [Cloud/Linode](Surge/Cloud/Linode.list) | `*.linode.net` | [www.linode.com](https://www.linode.com/) | Linode (Akamai) 基础设施域补全（akam.net，DoH 核验） |
| [Cloud/Hetzner](Surge/Cloud/Hetzner.list) | `*.hetzner.de`、`*.your-server.de`、`*.hetzner.net` | [www.hetzner.com](https://www.hetzner.com/) | Hetzner 德国主域与服务器反向/控制域补全（second-ns / your-server.de，DoH 核验） |
| [Cloud/OVH](Surge/Cloud/OVH.list) | `*.ovh.com`、`*.ovh.net`、`*.ovh.co.uk`、`*.ovh.ie`、`*.ovh.ca`、`*.ovh.us`、`*.kimsufi.com`、`*.soyoustart.com` | [www.ovhcloud.com](https://www.ovhcloud.com/) | OVHcloud 全地区主域及旗下 Kimsufi / SoYouStart 域补全（*.ovh.net，DoH 核验） |
| [七牛云 · Qiniu](Surge/Cloud/Qiniu.list) | `*.qiniup.com`、`*.qbox.me` | [www.qiniu.com](https://www.qiniu.com/) | 七牛云官方上传入口 qiniup.com 与基础设施域 qbox.me 补全（DoH 核验） |
| [火山引擎 · Volcengine](Surge/Cloud/Volcengine.list) | `*.volces.com`、`*.volcengineapi.com`、`*.volcimagex.com`、`*.volcvod.com`、`*.volcvideo.com`、`*.bytevcloudapi.com` | [www.volcengine.com](https://www.volcengine.com/) | 火山引擎官方 API（含火山方舟 volces.com）、ImageX 与点播/视频云域补全（DoH / NS 核验） |
| [Cloud/Supabase](Surge/Cloud/Supabase.list) | `*.supabase.io`、`*.supabase.net`、`*.supabase.green` | [supabase.com](https://supabase.com/) | Supabase 官方域补全（同 neil/christina.ns.cloudflare.com，DoH 核验） |
| [Network/CloudflareDNS](Surge/Network/CloudflareDNS.list) | `*.one.one` | [one.one](https://one.one/) | Cloudflare 1.1.1.1 官方门户域 one.one 补全（DoH 核验） |
| [NextDNS](Surge/Network/NextDNS.list) | `*.nextdns.com` | [nextdns.io](https://nextdns.io/) | NextDNS 官方 .com 域补全（同 Cloudflare NS，DoH 核验） |
| [AdGuard DNS · AdGuardDNS](Surge/Network/AdGuardDNS.list) | `*.adguard.com`、`*.adguard.org`、`*.adguard.io`、`*.adguard-vpn.com`、`*.agrd.io` | [adguard-dns.io](https://adguard-dns.io/) | AdGuard 官方服务与短链域补全（同 kim/todd.ns.cloudflare.com，DoH 核验） |
| [Network/Quad9](Surge/Network/Quad9.list) | `*.quad9.org` | [www.quad9.net](https://www.quad9.net/) | Quad9 基金会官方 .org 域补全（同 PCH NS，DoH 核验） |
| [Knowledge/Wikimedia](Surge/Knowledge/Wikimedia.list) | `*.w.wiki`、`*.wikinews.org` | [www.wikimedia.org](https://www.wikimedia.org/) | 维基媒体官方短链 w.wiki 与维基新闻补全（ns*.wikimedia.org，DoH 核验） |
| [Knowledge/InternetArchive](Surge/Knowledge/InternetArchive.list) | `*.openlibrary.org`、`*.waybackmachine.org`、`*.archive-it.org` | [archive.org](https://archive.org/) | Internet Archive 旗下 Open Library / Wayback Machine / Archive-It 官方域补全（ns*.archive.org，DoH 核验） |
| [Knowledge/Duolingo](Surge/Knowledge/Duolingo.list) | `*.duolingo.net` | [www.duolingo.com](https://www.duolingo.com/) | Duolingo 官方附属域补全（DoH 核验） |
| [Knowledge/Coursera](Surge/Knowledge/Coursera.list) | `*.coursera.com` | [www.coursera.org](https://www.coursera.org/) | Coursera .com 官方跳转域补全（DoH 核验） |
| [SpeedTest/Ookla](Surge/SpeedTest/Ookla.list) | `*.speedtestcustom.com`、`*.downdetector.com`、`*.downdetector.co.uk`、`*.ookla.net` | [www.speedtest.net](https://www.speedtest.net/) | Ookla Speedtest Custom 与旗下 Downdetector 官方域补全（DoH 核验） |

## 第十六阶段 · 全库深度发现与独立核验升级（Game / China / Shopping / Finance / Productivity）

基于 TLS SAN、CSP 响应头、权威 NS 与活区 DoH 独立核验，补齐游戏、国内服务、购物、金融与效率办公 5 大类 92 份服务的第一方域名与 CDN，剔除停放域与非官方域。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Steam 共享资源 · SteamShared](Surge/Game/SteamShared.list) | `*.steamserver.net`、`*.steam.tv`、`*.steambeta.net`、`*.steam-chat.com`、`*.steamusercontent.com`、`*.s.team`、`*.valvesoftware.com`、`*.steamdeck.com`、`*.dota2.com`、`*.counter-strike.net`、`*.underlords.com`、`*.playdeadlock.com`、`shared.akamai.steamstatic.com`、`cdn.akamai.steamstatic.com`、`video.akamai.steamstatic.com`、`clientconfig.akamai.steamstatic.com`、`media.steampowered.com` | [store.steampowered.com](https://store.steampowered.com/) | Steam CSP 实测及 Valve 第一方核心域（steamserver.net / steam-chat / steamusercontent / s.team / Akamai 镜像，同 Valve Akamai NS，DoH 核验） |
| [Steam 商店 · SteamStore](Surge/Game/SteamStore.list) | `store.akamai.steamstatic.com` | [store.steampowered.com](https://store.steampowered.com/) | Steam 商店 Akamai 静态资源节点补全（DoH 核验） |
| [Steam 社区 · SteamCommunity](Surge/Game/SteamCommunity.list) | `community.akamai.steamstatic.com`、`avatars.akamai.steamstatic.com`、`clan.akamai.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com/) | Steam 社区 Akamai 静态资源节点补全（DoH 核验） |
| [蒸汽平台 · SteamChina](Surge/Game/SteamChina.list) | `*.wmsjsteam.com`、`*.pwrd.com`、`*.wanmei.com` | [store.steamchina.com](https://store.steamchina.com/) | 蒸汽平台国服域 wmsjsteam.com（同 Valve Akamai NS）与运营方完美世界官方域补全（DoH 核验） |
| [索尼 PlayStation · PlayStation](Surge/Game/PlayStation.list) | `*.gaikai.com`、`*.playstation.com.hk`、`*.playstation.com.tw` | [www.playstation.com](https://www.playstation.com/) | PlayStation 云游戏底层域 gaikai.com 与港台官方站点补全（SIE NS，DoH 核验） |
| [任天堂 · Nintendo](Surge/Game/Nintendo.list) | `*.nintendo.co.il`、`*.nintendo.at`、`*.nintendo.be`、`*.nintendo.ch`、`*.nintendo.pt`、`*.nintendo.se`、`*.nintendo.co.za`、`*.pokemon.com`、`*.pokemon.co.jp` | [www.nintendo.com](https://www.nintendo.com/) | Nintendo 各地区站点与 Pokemon 官方域补全（DoH 核验） |
| [Game/Xbox](Surge/Game/Xbox.list) | `*.xbox.co`、`*.xbox.org`、`*.elderscrollsonline.com`、`*.callofduty.com`、`*.activision.com` | [www.xbox.com](https://www.xbox.com/) | Xbox 官方短域及微软游戏旗下 Bethesda / Activision 第一方域补全（azure-dns / akam.net，DoH 核验） |
| [Game/RiotGames](Surge/Game/RiotGames.list) | `*.lolstatic.com`、`*.lolusercontent.com`、`*.tellstones.com`、`*.playtellstones.com`、`*.riotgames.jp` | [www.riotgames.com](https://www.riotgames.com/) | Riot Games TLS SAN 实测静态资源与日本站域补全（riotdns.com，DoH 核验） |
| [暴雪战网 · Blizzard](Surge/Game/Blizzard.list) | `*.playhearthstone.com`、`*.diabloimmortal.com`、`*.blizzcon.com` | [www.blizzard.com](https://www.blizzard.com/) | 暴雪娱乐炉石/暗黑不朽/暴雪嘉年华官方域补全（DoH 核验） |
| [Game/EA](Surge/Game/EA.list) | `*.dragonagekeep.com`、`*.pogo.com`、`*.eafullcircle.com`、`*.eainnovation.net`、`*.needforspeed.com` | [www.ea.com](https://www.ea.com/) | EA TLS SAN 实测与旗下游戏官方域补全（同 EA Akamai NS，DoH 核验） |
| [Game/Ubisoft](Surge/Game/Ubisoft.list) | `*.ubi.li`、`*.ubisoft.org`、`*.rainbow6.com`、`*.assassinscreed.com`、`*.trackmania.com` | [www.ubisoft.com](https://www.ubisoft.com/) | Ubisoft 官方短链 ubi.li、ubisoft.org 及旗下旗舰游戏域补全（DoH 核验） |
| [Game/EpicGames](Surge/Game/EpicGames.list) | `*.psyonix.com`、`*.harmonixmusic.com` | [www.epicgames.com](https://www.epicgames.com/) | Epic Games 旗下 Psyonix / Harmonix 官方域补全（DoH 核验） |
| [Game/Minecraft](Surge/Game/Minecraft.list) | `*.minecraftshop.com`、`*.minecraft.com`、`*.minecraft-services.net` | [www.minecraft.net](https://www.minecraft.net/) | Minecraft 官方商店与服务端点域补全（azure-dns，DoH 核验） |
| [Game/Roblox](Surge/Game/Roblox.list) | `*.robloxdev.com` | [www.roblox.com](https://www.roblox.com/) | Roblox 开发者官方域补全（nspx*.roblox.net，DoH 核验） |
| [Game/Rockstar](Surge/Game/Rockstar.list) | `*.rockstarwarehouse.com`、`*.take2games.com`、`*.2k.com` | [www.rockstargames.com](https://www.rockstargames.com/) | Rockstar / Take-Two / 2K 同权威 NS 集群官方域补全（vandalay-industries.net，DoH 核验） |
| [米哈游国际服（原神/星铁/绝区零） · HoYoverse](Surge/Game/HoYoverse.list) | `*.starrails.com`、`*.genshinimpact.com`、`*.hoyoverse.net` | [www.hoyoverse.com](https://www.hoyoverse.com/) | HoYoverse 国际服游戏官方域补全（DoH 核验） |
| [米哈游国服 · MiHoYo](Surge/Game/MiHoYo.list) | `*.juequling.com`、`*.mihayou.com`、`*.yuanshen.cn` | [www.mihoyo.com](https://www.mihoyo.com/) | 米哈游国服绝区零/原神官方域补全（DoH 核验） |
| [鸣潮 · WutheringWaves](Surge/Game/WutheringWaves.list) | `*.kurogame.com`、`*.kurogame.net`、`*.aki-game.com`、`*.aki-game.net`、`*.kurogames.net` | [www.kurogames.com](https://www.kurogames.com/) | 库洛游戏 / 鸣潮（Aki）官方服务与资源域补全（DoH 核验） |
| [Game/GOG](Surge/Game/GOG.list) | `*.gogalaxy.com`、`*.cdprojektred.com`、`*.cyberpunk.net`、`*.thewitcher.com` | [www.gog.com](https://www.gog.com/) | GOG Galaxy 与母公司 CD PROJEKT RED 旗下游戏官方域补全（DoH 核验） |
| [Game/Bungie](Surge/Game/Bungie.list) | `*.bungie.com`、`*.bungiestore.com` | [www.bungie.net](https://www.bungie.net/) | Bungie 官方主域与商店域补全（DoH 核验） |
| [Game/SquareEnix](Surge/Game/SquareEnix.list) | `*.square-enix.co.jp`、`*.sqex.to`、`*.finalfantasy.com`、`*.dragonquest.jp`、`*.playonline.com` | [www.square-enix.com](https://www.square-enix.com/) | Square Enix 日本站、短链与旗下经典游戏官方域补全（DoH 核验） |
| [Game/FinalFantasyXIV](Surge/Game/FinalFantasyXIV.list) | `*.ffxiv.com` | [www.finalfantasyxiv.com](https://www.finalfantasyxiv.com/) | 最终幻想 14 官方短域 ffxiv.com 补全（DoH 核验） |
| [Game/Warframe](Surge/Game/Warframe.list) | `*.digitalextremes.com`、`*.soulframe.com` | [www.warframe.com](https://www.warframe.com/) | Warframe 开发商 Digital Extremes 官方域补全（DoH 核验） |
| [战舰世界 · WorldOfWarships](Surge/Game/WorldOfWarships.list) | `*.wargaming.net`、`*.wargaming.com`、`*.worldoftanks.com`、`*.worldoftanks.eu`、`*.worldoftanks.asia`、`*.wgcdn.co` | [wargaming.net](https://wargaming.net/) | Wargaming 官方平台、CDN（wgcdn.co）与坦克世界域补全（ns*.wargaming.net，DoH 核验） |
| [Game/PUBG](Surge/Game/PUBG.list) | `*.krafton.com`、`*.pubg.io`、`*.battlegroundsgame.com` | [www.pubg.com](https://www.pubg.com/) | PUBG 与母公司 KRAFTON 官方域补全（DoH 核验） |
| [绝地求生手游 · PUBGMobile](Surge/Game/PUBGMobile.list) | `*.igamecj.com` | [www.pubgmobile.com](https://www.pubgmobile.com/) | PUBG Mobile 国际服联机与更新后端域 igamecj.com 补全（DoH 核验） |
| [百度 · Baidu](Surge/China/Baidu.list) | `*.baidu.cn`、`*.baidu.com.cn`、`*.baifubao.com`、`*.apollo.auto` | [www.baidu.com](https://www.baidu.com/) | 百度 TLS SAN 实测国内备用域、度小满/百付宝与 Apollo 域补全（ns*.baidu.com，DoH 核验） |
| [华为 · Huawei](Surge/China/Huawei.list) | `*.hisilicon.com`、`*.dbankcloud.com`、`*.dbankcloud.cn`、`*.dbankedge.cn`、`*.dbankedge.net`、`*.huawei.com.cn`、`*.huawei.cn` | [www.huawei.com](https://www.huawei.com/) | 华为终端云服务（dbankcloud/dbankedge）、海思与国内域补全（huawei/huaweicloud-dns，DoH 核验） |
| [荣耀 · Honor](Surge/China/Honor.list) | `*.hihonor.com`、`*.hihonorcloud.com`、`*.honor.cn` | [www.honor.com](https://www.honor.com/) | 荣耀商城与荣耀云服务官方域补全（DoH 核验） |
| [OPPO手机 · OPPO](Surge/China/OPPO.list) | `*.allawnfs.com`、`*.allawno.com`、`*.allawnofs.com`、`*.allawntech.com`、`*.heytapmobi.com`、`*.heytapcs.com`、`*.heytapdownload.com`、`*.myoppo.com`、`*.oneplus.com`、`*.oneplus.cn`、`*.oneplus.net`、`*.opstatics.com`、`*.realme.com`、`*.realmemobile.com` | [www.oppo.com](https://www.oppo.com/) | OPPO TLS SAN 实测欢太云（allawn* / heytap*）与同生态一加/真我官方域补全（DoH 核验） |
| [vivo手机 · Vivo](Surge/China/Vivo.list) | `*.iqoo.com`、`*.vivoglobal.cn`、`*.vivo.cn` | [www.vivo.com](https://www.vivo.com/) | vivo 官网实测引用子品牌 iQOO 与国内域补全（DoH 核验） |
| [小米云服务 · XiaomiCloud](Surge/China/XiaomiCloud.list) | `*.xiaomi.cn`、`*.mi-idc.com`、`*.mi.cn`、`*.mifile.cn`、`*.mioffice.cn`、`*.mipay.com`、`*.mitvos.com`、`*.xiaomicp.com`、`*.xiaomiev.com`、`*.xiaomiyoupin.com`、`*.duokan.com` | [www.mi.com](https://www.mi.com/) | 小米生态（米家/小米汽车/小米有品/小米电视/小米钱包/多看/云服务）官方域补全（DoH 核验） |
| [携程 · Ctrip](Surge/China/Ctrip.list) | `*.ctrip.com.hk`、`*.ctrip.sg`、`*.ctrip.my`、`*.ctrip.co.kr`、`*.ctrip.co.id`、`*.ctrip.net`、`*.tripcdn.cn`、`*.ctrip-ttd.hk` | [www.ctrip.com](https://www.ctrip.com/) | 携程 TLS SAN 实测区域域与国内静态 CDN tripcdn.cn 补全（ns*.xiecheng.com，DoH 核验） |
| [美团 · Meituan](Surge/China/Meituan.list) | `*.meituan.org.cn`、`*.neixin.cn` | [www.meituan.com](https://www.meituan.com/) | 美团官方附属域补全（DoH 核验） |
| [滴滴出行 · DiDi](Surge/China/DiDi.list) | `*.didi.cn`、`*.didialift.com`、`*.didiauto.com`、`*.didiyun.com`、`*.kuaidadi.com` | [www.didiglobal.com](https://www.didiglobal.com/) | 滴滴出行官方域补全（ns*.didiwuxian.com，DoH 核验） |
| [快手 · Kuaishou](Surge/China/Kuaishou.list) | `*.kuaishouzt.com`、`*.kuaishoupay.com`、`*.kwaishop.com`、`*.chenzhongtech.com` | [www.kuaishou.com](https://www.kuaishou.com/) | 快手小店/支付/主体域补全（DoH 核验） |
| [腾讯 QQ · QQ](Surge/China/QQ.list) | `tim.qq.com`、`imtt.qq.com` | [im.qq.com](https://im.qq.com/) | QQ TIM 与腾讯 TBS/浏览器内核服务主机补全（DoH 核验） |
| [QQ 邮箱 · QQMail](Surge/China/QQMail.list) | `*.foxmail.com` | [mail.qq.com](https://mail.qq.com/) | Foxmail 官方域补全（ns*.qq.com，DoH 核验） |
| [腾讯共享服务 · Tencent](Surge/China/Tencent.list) | `*.tencent.com.cn`、`*.tencent.cn`、`*.sogou.com`、`*.sogoucdn.com`、`*.soso.com` | [www.tencent.com](https://www.tencent.com/) | 腾讯国内官网域及旗下搜狗/搜搜官方域补全（DoH 核验） |
| [顺丰速运 · SFExpress](Surge/China/SFExpress.list) | `*.sf-express.com.cn`、`*.sf-financial.com` | [www.sf-express.com](https://www.sf-express.com/) | 顺丰国内备用域与顺丰金融官方域补全（DoH 核验） |
| [中国移动 · ChinaMobile](Surge/China/ChinaMobile.list) | `*.chinamobile.com`、`*.chinamobileltd.com`、`*.139.com` | [www.10086.cn](https://www.10086.cn/) | 中国移动官网与 139 邮箱官方域补全（mailns*.10086.cn，DoH 核验） |
| [中国电信 · ChinaTelecom](Surge/China/ChinaTelecom.list) | `*.chinatelecom.cn`、`*.chinatelecom-h.com`、`*.21cn.com`、`*.ct10000.com` | [www.189.cn](https://www.189.cn/) | 中国电信官网、天翼 21CN 与 10000 客服官方域补全（DoH 核验） |
| [中国联通 · ChinaUnicom](Surge/China/ChinaUnicom.list) | `*.chinaunicom.com`、`*.chinaunicom.cn`、`*.chinaunicom.com.cn`、`*.wo.cn`、`*.wo.com.cn`、`*.10010.cn` | [www.10010.com](https://www.10010.com/) | 中国联通官网与沃邮箱/沃云官方域补全（ns*.bta.net.cn，DoH 核验） |
| [豆瓣 · Douban](Surge/China/Douban.list) | `*.douban.fm`、`*.douban.cn` | [www.douban.com](https://www.douban.com/) | 豆瓣 FM 与短域补全（DoH 核验） |
| [IT之家 · ITHome](Surge/China/ITHome.list) | `*.ruanmei.com`、`*.lapin365.com` | [www.ithome.com](https://www.ithome.com/) | IT 之家母公司软媒与辣品官方域补全（DoH 核验） |
| [网易邮箱 · NetEaseMail](Surge/China/NetEaseMail.list) | `*.126.com`、`*.188.com`、`vip.163.com`、`ym.163.com`、`qiye.163.com` | [mail.163.com](https://mail.163.com/) | 网易 126/188 邮箱升级完整后缀及 VIP/企业邮箱主机补全（ns*.166.com / nease.net，DoH 核验） |
| [迅雷 · Xunlei](Surge/China/Xunlei.list) | `*.xunlei.cn`、`*.kanimg.com`、`*.onethingcloud.com`、`*.onethingpcs.com` | [www.xunlei.com](https://www.xunlei.com/) | 迅雷及网心云官方域补全（DoH 核验） |
| [亚马逊 · Amazon](Surge/Shopping/Amazon.list) | `*.amzn.com`、`*.amzn.asia`、`*.amazon.com.mx`、`*.amazon.com.br`、`*.amazon.nl`、`*.amazon.se`、`*.amazon.pl`、`*.amazon.ae`、`*.amazon.sa`、`*.amazon.com.tr`、`*.amazon.com.be`、`*.amazon.eg`、`*.media-amazon.com`、`*.images-amazon.com`、`*.aboutamazon.com`、`*.wholefoodsmarket.com`、`*.zappos.com`、`*.woot.com`、`*.goodreads.com`、`*.imdb.com` | [www.amazon.com](https://www.amazon.com/) | Amazon 全球各站点、媒体资源 CDN（media-amazon/images-amazon）及旗下 IMDb/Goodreads/Whole Foods 补全（DoH 核验） |
| [Shopping/eBay](Surge/Shopping/eBay.list) | `*.ebay.at`、`*.ebay.be`、`*.ebay.ch`、`*.ebay.co.il`、`*.ebay.co.nz`、`*.ebay.com.hk`、`*.ebay.com.my`、`*.ebay.com.ph`、`*.ebay.com.sg`、`*.ebay.es`、`*.ebay.fr`、`*.ebay.ie`、`*.ebay.it`、`*.ebay.nl`、`*.ebay.pl`、`*.ebayinc.com`、`*.ebaydesc.com` | [www.ebay.com](https://www.ebay.com/) | eBay TLS SAN 实测全球各地区站点与商品描述域 ebaydesc.com 补全（ns*.ebaydns.com，DoH 核验） |
| [速卖通 · AliExpress](Surge/Shopping/AliExpress.list) | `*.aliexpress-media.com`、`*.aliexpress.fr`、`*.aliexpress.ru` | [www.aliexpress.com](https://www.aliexpress.com/) | AliExpress TLS SAN 实测媒体资源与地区域补全（alibabadns，DoH 核验） |
| [Shopping/Walmart](Surge/Shopping/Walmart.list) | `*.wal-mart.com`、`*.samsclub.com`、`*.wal.co`、`*.walmart.net`、`*.walmart.ca`、`*.walmart.com.mx`、`*.walmart.pharmacy` | [www.walmart.com](https://www.walmart.com/) | Walmart TLS SAN / CSP 实测及山姆会员店、北美站官方域补全（pdnswm*.ultradns，DoH 核验） |
| [淘宝 · Taobao](Surge/Shopping/Taobao.list) | `*.aliimg.com`、`*.juhuasuan.com`、`*.tao.co`、`*.alibaba.com`、`*.taobao.org` | [www.taobao.com](https://www.taobao.com/) | 淘宝 TLS SAN 实测图片 CDN、聚划算、国际站与短域补全（ns*.taobao.com / alibabadns，DoH 核验） |
| [京东 · JD](Surge/Shopping/JD.list) | `*.jd.cn`、`*.jdx.com`、`*.baitiao.com`、`*.7fresh.com`、`*.buyjingxi.com`、`*.chinabank.com.cn`、`*.joybuy.com`、`*.jdwl.com`、`*.yiyaojd.com`、`*.jdhealth.com` | [www.jd.com](https://www.jd.com/) | 京东 TLS SAN 实测发现的白条/七鲜/京喜/京东健康/网银在线/物流官方域补全（ns*.jdcache.com / jd.com，DoH 核验） |
| [拼多多 · Pinduoduo](Surge/Shopping/Pinduoduo.list) | `*.duoduocdn.com` | [www.pinduoduo.com](https://www.pinduoduo.com/) | 拼多多静态资源 CDN 补全（DoH 核验） |
| [Shopping/Shein](Surge/Shopping/Shein.list) | `*.shein.co.uk`、`*.shein.com.mx`、`*.shein.com.hk`、`*.shein.de`、`*.shein.fr`、`*.shein.tw`、`*.shein.es`、`*.shein.se`、`*.sheincorp.com` | [www.shein.com](https://www.shein.com/) | SHEIN 全球主要地区官方站点与集团域补全（已剔除停放/非官方域，DoH 核验） |
| [Shopping/Costco](Surge/Shopping/Costco.list) | `*.costco.ca`、`*.costco.co.uk`、`*.costco.co.jp`、`*.costco.com.au`、`*.costco.com.mx`、`*.costco.com.tw`、`*.costco.co.kr`、`*.costco.fr`、`*.costco.es`、`*.costcotravel.com`、`*.costcobusinessdelivery.com` | [www.costco.com](https://www.costco.com/) | Costco 全球各地区站点与商业配送/旅游官方域补全（DoH 核验） |
| [Shopping/BestBuy](Surge/Shopping/BestBuy.list) | `*.bestbuy.ca`、`*.bbycastatic.ca`、`*.geeksquad.com` | [www.bestbuy.com](https://www.bestbuy.com/) | Best Buy 加拿大站、静态 CDN 与 Geek Squad 官方域补全（DoH 核验） |
| [Shopping/Etsy](Surge/Shopping/Etsy.list) | `*.etsy.me` | [www.etsy.com](https://www.etsy.com/) | Etsy 官方短链域补全（DoH 核验） |
| [Shopping/Rakuten](Surge/Shopping/Rakuten.list) | `*.r10s.jp`、`*.rakuten-static.com`、`*.rakuten.ne.jp`、`*.rakuten.jp` | [www.rakuten.co.jp](https://www.rakuten.co.jp/) | 日本乐天静态资源 CDN（r10s.jp / rakuten-static.com）与官方域补全（ns*.rakuten.co.jp，DoH 核验） |
| [苏宁易购 · Suning](Surge/Shopping/Suning.list) | `*.suning.cn`、`*.suningcloud.com`、`*.cnsuning.com` | [www.suning.com](https://www.suning.com/) | 苏宁易购官方资源与备用域补全（zdnscloud 同集群，DoH 核验） |
| [唯品会 · Vipshop](Surge/Shopping/Vipshop.list) | `*.vipstatic.com`、`*.appsimg.com` | [www.vip.com](https://www.vip.com/) | 唯品会静态资源 CDN 补全（DoH 核验） |
| [当当网 · Dangdang](Surge/Shopping/Dangdang.list) | `*.ddimg.cn` | [www.dangdang.com](https://www.dangdang.com/) | 当当网静态图片 CDN 补全（DoH 核验） |
| [什么值得买 · SMZDM](Surge/Shopping/SMZDM.list) | `*.zdmimg.com` | [www.smzdm.com](https://www.smzdm.com/) | 什么值得买图片 CDN 补全（DoH 核验） |
| [Finance/PayPal](Surge/Finance/PayPal.list) | `*.braintreepayments.com`、`*.braintreegateway.com`、`*.braintree-api.com`、`*.hyperwallet.com`、`*.joinhoney.com`、`*.paypal-gifts.com`、`*.venmo.com`、`*.xoom.com`、`*.zettle.com` | [www.paypal.com](https://www.paypal.com/) | PayPal TLS SAN 实测发现的 Braintree / Venmo / Xoom / Hyperwallet / Honey / Zettle 生态域补全（paypal.com NS，DoH 核验） |
| [Finance/Stripe](Surge/Finance/Stripe.list) | `*.stripeassets.com`、`*.stripe.dev`、`*.stripe.global`、`*.stripe.partners`、`*.link.com`、`*.stripe.me` | [stripe.com](https://stripe.com/) | Stripe CSP / 页面实测资源域与 Stripe Link 快捷结账域 link.com 补全（DoH 核验） |
| [Finance/Wise](Surge/Finance/Wise.list) | `*.wiseconnect.io`、`*.wise.jobs` | [wise.com](https://wise.com/) | Wise 官方附属域补全（DoH 核验） |
| [Finance/Adyen](Surge/Finance/Adyen.list) | `*.adyenpayments.com`、`*.adyen.net` | [www.adyen.com](https://www.adyen.com/) | Adyen 支付网关域 adyenpayments.com 与 adyen.net 补全（DoH 核验） |
| [Finance/Amex](Surge/Finance/Amex.list) | `*.aexp-static.com`、`*.amex.com`、`*.americanexpress.co.uk`、`*.americanexpress.ca`、`*.americanexpress.com.au`、`*.americanexpress.co.jp` | [www.americanexpress.com](https://www.americanexpress.com/) | 美国运通静态资源 CDN 与全球主要地区站补全（DoH 核验） |
| [Finance/Visa](Surge/Finance/Visa.list) | `*.visa.co.uk`、`*.visa.ca`、`*.visa.com.au`、`*.visa.co.jp`、`*.visa.com.hk`、`*.visa.com.sg`、`*.visa.com.tw`、`*.visa.de`、`*.visa.fr`、`*.visa.eu` | [www.visa.com](https://www.visa.com/) | Visa 全球各地区官方站点补全（ns*.dnsvisa.com，DoH 核验） |
| [Finance/Mastercard](Surge/Finance/Mastercard.list) | `*.mastercard.us`、`*.mastercard.co.uk`、`*.mastercard.com.au`、`*.mastercard.ca`、`*.mastercard.de`、`*.mastercard.fr`、`*.mastercard.co.jp`、`*.mastercard.com.hk`、`*.mastercard.com.sg`、`*.mastercard.com.tw`、`*.priceless.com` | [www.mastercard.com](https://www.mastercard.com/) | Mastercard 全球地区站与 Priceless 权益域补全（DoH 核验） |
| [支付宝 · Alipay](Surge/Finance/Alipay.list) | `*.alipaydev.com`、`*.alipaydns.com`、`*.mybank.cn`、`*.koubei.com`、`*.zmxy.com.cn` | [www.alipay.com](https://www.alipay.com/) | 蚂蚁集团网商银行、芝麻信用、口碑与支付宝开发/DNS 域补全（ns*.alipay.com / taobao.com，DoH 核验） |
| [招商银行 · ChinaMerchantsBank](Surge/Finance/ChinaMerchantsBank.list) | `*.cmbchina.cn`、`*.cmbwinglungbank.com`、`*.cmbimg.com` | [www.cmbchina.com](https://www.cmbchina.com/) | 招商银行静态资源域、国内短域与招商永隆银行域补全（ns*.cmbchina.com，DoH 核验） |
| [中国工商银行 · ICBC](Surge/Finance/ICBC.list) | `*.icbcasia.com`、`*.icbc-ltd.com`、`*.icbc.com.hk`、`*.icbc.com.sg` | [www.icbc.com.cn](https://www.icbc.com.cn/) | 中国工商银行官方域与工银亚洲/新加坡域补全（严格排除非工行的 icbc.com，DoH 核验） |
| [中国银行 · BankOfChina](Surge/Finance/BankOfChina.list) | `*.bank-of-china.com`、`*.bochk.com`、`*.bocmacau.com` | [www.bankofchina.com](https://www.bankofchina.com/) | 中国银行备用域及中银香港/澳门官方域补全（DoH 核验） |
| [中国建设银行 · CCB](Surge/Finance/CCB.list) | `*.ccb.cn`、`*.ccbintl.com` | [www.ccb.com](https://www.ccb.com/) | 中国建设银行国内短域与建银国际域补全（ns*.ccb.cn，DoH 核验） |
| [中国农业银行 · ABC](Surge/Finance/ABC.list) | `*.95599.cn` | [www.abchina.com](https://www.abchina.com/) | 中国农业银行 95599 官方域补全（ns*.95599.cn，DoH 核验） |
| [中信银行 · CITIC](Surge/Finance/CITIC.list) | `*.ecitic.com`、`*.cncbinternational.com` | [www.citicbank.com](https://www.citicbank.com/) | 中信银行官方主域 ecitic.com 与中信银行（国际）域补全（ns*.ecitic.com，DoH 核验） |
| [中国银联 · UnionPay](Surge/Finance/UnionPay.list) | `*.95516.com`、`*.cup.com.cn`、`*.unionpay.cn`、`*.unionpaysecure.com` | [www.unionpay.com](https://www.unionpay.com/) | 中国银联云闪付/95516/安全支付官方域补全（DoH 核验） |
| [京东支付 · JDPay](Surge/Finance/JDPay.list) | `*.wangyin.com` | [www.jdpay.com](https://www.jdpay.com/) | 京东支付旗下网银在线官方域补全（ns*.jdcache.com，DoH 核验） |
| [Atlassian 与 Trello · Atlassian](Surge/Productivity/Atlassian.list) | `*.atl-paas.net`、`*.atlassian-isolated.net`、`*.atlassian.co.jp`、`*.atlassian.com.au`、`*.atlassian.io`、`*.atlassian.site`、`*.jira.com`、`*.statuspage.io`、`*.opsgenie.com`、`*.loom.com`、`*.trellocdn.com` | [www.atlassian.com](https://www.atlassian.com/) | Atlassian TLS SAN / CSP 实测基础设施域及旗下 Jira / Trello CDN / Statuspage / Opsgenie / Loom 补全（DoH 核验） |
| [1Password](Surge/Productivity/1Password.list) | `*.1passwordservices.com`、`*.1password.community`、`*.1password.dev`、`*.1password.partners`、`*.agilebits.com` | [1password.com](https://1password.com/) | 1Password CSP 实测后端域与母公司 AgileBits 域补全（DoH 核验） |
| [Bitwarden](Surge/Productivity/Bitwarden.list) | `*.bitwarden.net` | [bitwarden.com](https://bitwarden.com/) | Bitwarden 官方基础设施域 bitwarden.net 补全（DoH 核验） |
| [Productivity/Dropbox](Surge/Productivity/Dropbox.list) | `*.docsend.com`、`*.dropbox.jp`、`*.hellosign.com`、`*.hellofax.com`、`*.dropbox.tech` | [www.dropbox.com](https://www.dropbox.com/) | Dropbox CSP 实测旗下 DocSend / HelloSign (Dropbox Sign) / HelloFax 官方域补全（DoH 核验） |
| [Linear](Surge/Productivity/Linear.list) | `*.linear.dev`、`*.linear.run`、`*.linearstatus.com` | [linear.app](https://linear.app/) | Linear CSP 实测发现的开发/状态官方域补全（同 Cloudflare NS，DoH 核验） |
| [Productivity/ProtonMail](Surge/Productivity/ProtonMail.list) | `*.pr.tn`、`*.getproton.me`、`*.protonweb.com`、`*.protonvpn.com`、`*.protonvpn.net`、`*.protonvpn.ch`、`*.simplelogin.io`、`*.simplelogin.co`、`*.standardnotes.com` | [proton.me](https://proton.me/) | Proton TLS SAN / CSP 实测短链 pr.tn、Proton VPN 及旗下 SimpleLogin / Standard Notes 补全（DoH 核验） |
| [Productivity/Slack](Surge/Productivity/Slack.list) | `*.slackdemo.com`、`*.slackatwork.com` | [slack.com](https://slack.com/) | Slack 官方演示与认证域补全（slackdns.com，DoH 核验） |
| [Productivity/Zoom](Surge/Productivity/Zoom.list) | `*.zoomdev.us` | [zoom.us](https://zoom.us/) | Zoom 官网实测引用域 zoomdev.us 补全（DoH 核验） |
| [Productivity/Canva](Surge/Productivity/Canva.list) | `*.canva.dev`、`*.canva.me` | [www.canva.com](https://www.canva.com/) | Canva 官方开发者与短链域补全（DoH 核验） |
| [Productivity/Figma](Surge/Productivity/Figma.list) | `*.fig.design` | [www.figma.com](https://www.figma.com/) | Figma 官方短域 fig.design 补全（DoH 核验） |
| [Productivity/Notion](Surge/Productivity/Notion.list) | `*.notion.new`、`*.cron.com` | [www.notion.so](https://www.notion.so/) | Notion 快捷创建域与旗下 Notion Calendar (Cron) 域补全（DoH 核验） |
| [飞书 · Feishu](Surge/Productivity/Feishu.list) | `*.byted-static.com`、`*.feishudoc.com` | [www.feishu.cn](https://www.feishu.cn/) | 飞书 CSP 实测静态资源与文档域补全（DoH 核验） |
| [飞书国际版 · Lark](Surge/Productivity/Lark.list) | `*.larksuitecdn.com`、`*.larkenterprise.com`、`*.larksuite.us`、`*.larkofficecdn.com`、`*.larkofficepkg.com`、`*.larkofficeimg.com` | [www.larksuite.com](https://www.larksuite.com/) | Lark 国际版 CSP 实测静态资源、安装包与美区官方域补全（volc-dns / akam.net，DoH 核验） |
| [钉钉 · DingTalk](Surge/Productivity/DingTalk.list) | `*.dingtalk.jp`、`*.dingtalk.com.cn`、`*.qwenwork.cn` | [www.dingtalk.com](https://www.dingtalk.com/) | 钉钉官方备用域与官网引用生态域补全（alibabadns / taobao.com，DoH 核验） |
| [WPS 国内版与金山文档 · WPSCN](Surge/Productivity/WPSCN.list) | `*.wpscdn.cn`、`*.wpscdn.com`、`*.kingsoft.com`、`*.ksord.com`、`*.qwps.cn`、`*.wps.com.cn` | [www.wps.cn](https://www.wps.cn/) | 金山办公 WPS 国内静态 CDN、在线文档与母公司官方域补全（kingsoft/kingclouddns，DoH 核验） |
| [阿里云盘 · AliyunDrive](Surge/Productivity/AliyunDrive.list) | `*.aliyundrive.net` | [www.alipan.com](https://www.alipan.com/) | 阿里云盘官方基础设施域 aliyundrive.net 补全（alibabadns，DoH 核验） |

## 第十六阶段 · 全库深度发现与独立核验升级（Airlines / Transit / Travel / Food / Logistics）

基于 TLS SAN、权威 NS 与活区 DoH 独立核验，补齐航空、交通、旅行、餐饮与物流 5 大生活服务分类 59 份服务的第一方域名与地区站，严格保持国内/海外边界与公共政务域边界。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [飞猪 · Fliggy](Surge/Travel/Fliggy.list) | `*.alitrip.com`、`*.feizhu.cn`、`*.feizhu.com`、`*.fliggy.hk` | [www.fliggy.com](https://www.fliggy.com/) | 飞猪 TLS SAN 实测发现的阿里旅行与香港域补全（taobao.com / alibabadns，DoH 核验） |
| [Booking.com · Booking](Surge/Travel/Booking.list) | `*.priceline.com`、`*.kayak.com`、`*.rentalcars.com` | [www.booking.com](https://www.booking.com/) | Booking Holdings 旗下 Priceline / KAYAK / Rentalcars 官方域补全（DoH 核验） |
| [爱彼迎 · Airbnb](Surge/Travel/Airbnb.list) | `*.airbnb.co.uk`、`*.airbnb.ca`、`*.airbnb.com.au`、`*.airbnb.jp`、`*.airbnb.de`、`*.airbnb.fr`、`*.airbnb.es`、`*.airbnb.it`、`*.airbnb.co.kr`、`*.airbnb.com.tw`、`*.airbnb.com.hk`、`*.airbnb.com.sg`、`*.abnb.me` | [www.airbnb.com](https://www.airbnb.com/) | Airbnb 全球主要地区站点与短链 abnb.me 补全（DoH 核验） |
| [Travel/Agoda](Surge/Travel/Agoda.list) | `*.agoda.com.hk`、`*.agoda.jp` | [www.agoda.com](https://www.agoda.com/) | Agoda 香港与日本站官方域补全（ultradns，DoH 核验） |
| [Travel/Expedia](Surge/Travel/Expedia.list) | `*.expedia.co.uk`、`*.expedia.ca`、`*.expedia.co.jp`、`*.expedia.com.au`、`*.expedia.de`、`*.expedia.fr`、`*.expedia.com.hk`、`*.expedia.com.sg`、`*.expedia.com.tw`、`*.expedia.co.kr`、`*.vrbo.com`、`*.orbitz.com`、`*.travelocity.com`、`*.hotwire.com`、`*.expediagroup.com` | [www.expedia.com](https://www.expedia.com/) | Expedia Group 全球地区站及旗下 Vrbo / Orbitz / Travelocity / Hotwire 补全（ultradns2，DoH 核验） |
| [Hotels.com · Hotels](Surge/Travel/Hotels.list) | `*.hotels.co.uk` | [www.hotels.com](https://www.hotels.com/) | Hotels.com 英国官方站补全（ultradns2，DoH 核验） |
| [万豪 · Marriott](Surge/Travel/Marriott.list) | `*.marriott.co.jp`、`*.marriott.co.uk`、`*.marriott.de`、`*.marriottbonvoy.com`、`*.ritzcarlton.com` | [www.marriott.com](https://www.marriott.com/) | 万豪旅享家与丽思卡尔顿官方域补全（DoH 核验） |
| [希尔顿 · Hilton](Surge/Travel/Hilton.list) | `*.hilton.co.uk`、`*.hilton.co.jp`、`*.hiltonhonors.com`、`*.waldorfastoria.com` | [www.hilton.com](https://www.hilton.com/) | 希尔顿荣誉客会与华尔道夫官方域补全（DoH 核验） |
| [凯悦 · Hyatt](Surge/Travel/Hyatt.list) | `*.hyatt.co.jp`、`*.worldofhyatt.com` | [www.hyatt.com](https://www.hyatt.com/) | 凯悦天地与日本站官方域补全（DoH 核验） |
| [雅高 · Accor](Surge/Travel/Accor.list) | `*.accorhotels.com`、`*.all.com` | [all.accor.com](https://all.accor.com/) | 雅高心悦界 ALL 与雅高酒店官方域补全（DoH 核验） |
| [客路 · Klook](Surge/Travel/Klook.list) | `*.klook.io`、`*.klktech.com` | [www.klook.com](https://www.klook.com/) | 客路 Klook 静态/技术域补全（DoH 核验） |
| [Travel/KKday](Surge/Travel/KKday.list) | `*.kkday.me` | [www.kkday.com](https://www.kkday.com/) | KKday 官方短链域补全（DoH 核验） |
| [天巡 · Skyscanner](Surge/Travel/Skyscanner.list) | `*.skyscanner.co.uk`、`*.skyscanner.jp`、`*.skyscanner.com.hk`、`*.skyscanner.com.sg`、`*.skyscanner.com.tw`、`*.skyscanner.de`、`*.skyscanner.fr`、`*.skyscanner.com.au`、`*.skyscanner.ca`、`*.skyscanner.co.kr`、`*.skyscnr.com` | [www.skyscanner.com](https://www.skyscanner.com/) | Skyscanner 全球各地区站与静态资源域 skyscnr.com 补全（DoH 核验） |
| [马蜂窝 · Mafengwo](Surge/Travel/Mafengwo.list) | `*.mafengwo.com`、`*.mafengwo.net` | [www.mafengwo.cn](https://www.mafengwo.cn/) | 马蜂窝静态资源域与 .com 官方域补全（DoH 核验） |
| [同程旅行 · Tongcheng](Surge/Travel/Tongcheng.list) | `*.17u.cn`、`*.17u.com`、`*.17usoft.com`、`*.ly.cn` | [www.ly.com](https://www.ly.com/) | 同程旅行 17u / 17usoft / ly.cn 官方域补全（DoH 核验） |
| [华住 · HWorld](Surge/Travel/HWorld.list) | `*.huazhu.cn` | [www.huazhu.com](https://www.huazhu.com/) | 华住会国内短域 huazhu.cn 补全（DoH 核验） |
| [锦江 · JinJiang](Surge/Travel/JinJiang.list) | `*.jinjiang.com` | [www.jinjianghotels.com](https://www.jinjianghotels.com/) | 锦江集团官方主域 jinjiang.com 补全（DoH 核验） |
| [途家 · Tujia](Surge/Travel/Tujia.list) | `*.tujia.cn` | [www.tujia.com](https://www.tujia.com/) | 途家民宿国内域补全（DoH 核验） |
| [优步 · Uber](Surge/Transit/Uber.list) | `*.uberinternal.com`、`*.uber-assets.com` | [www.uber.com](https://www.uber.com/) | Uber 静态资源与接口域补全（与 UberEats 保持 uber.com 精确拆分，DoH 核验） |
| [Grab](Surge/Transit/Grab.list) | `*.grabtaxi.com`、`*.myteksi.com`、`*.grabpay.com` | [www.grab.com](https://www.grab.com/) | Grab 旗下 GrabTaxi / GrabPay / MyTeksi 官方域补全（与 GrabFood 保持 grab.com 精确拆分，DoH 核验） |
| [Transit/Lyft](Surge/Transit/Lyft.list) | `*.lyft.net` | [www.lyft.com](https://www.lyft.com/) | Lyft 官方基础设施域 lyft.net 补全（DoH 核验） |
| [Transit/Gojek](Surge/Transit/Gojek.list) | `*.gojek.io`、`*.gojekapi.com`、`*.gopay.co.id` | [www.gojek.com](https://www.gojek.com/) | Gojek API 与 GoPay 官方域补全（DoH 核验） |
| [赫兹 · Hertz](Surge/Transit/Hertz.list) | `*.hertz.co.uk`、`*.hertz.ca`、`*.hertz.com.au`、`*.hertz.de`、`*.hertz.fr` | [www.hertz.com](https://www.hertz.com/) | 赫兹租车主要海外地区站补全（ns*.hertz.com，DoH 核验） |
| [安飞士 · Avis](Surge/Transit/Avis.list) | `*.avis.co.uk`、`*.avis.ca`、`*.avis.com.au`、`*.budget.com` | [www.avis.com](https://www.avis.com/) | Avis Budget Group 官方域补全（DoH 核验） |
| [Transit/Enterprise](Surge/Transit/Enterprise.list) | `*.enterprise.co.uk`、`*.enterprise.ca`、`*.alamo.com`、`*.nationalcar.com` | [www.enterprise.com](https://www.enterprise.com/) | Enterprise Holdings 及旗下 Alamo / National 租车官方域补全（ns*.enterprise.com，DoH 核验） |
| [Sixt租车 · Sixt](Surge/Transit/Sixt.list) | `*.sixt.de`、`*.sixt.co.uk`、`*.sixt.fr`、`*.sixt.es`、`*.sixt.it` | [www.sixt.com](https://www.sixt.com/) | Sixt 欧洲地区官方站点补全（ns14.net，DoH 核验） |
| [德铁 · DeutscheBahn](Surge/Transit/DeutscheBahn.list) | `*.deutschebahn.com`、`*.db.de`、`*.bahn.com` | [www.bahn.de](https://www.bahn.de/) | 德国铁路 Deutsche Bahn 官方主域与短域补全（DoH 核验） |
| [Transit/Trainline](Surge/Transit/Trainline.list) | `*.trainline.com`、`*.trainline.eu`、`*.trainline.fr` | [www.thetrainline.com](https://www.thetrainline.com/) | Trainline 欧洲多地区官方域补全（同 Cloudflare NS，DoH 核验） |
| [Food/DoorDash](Surge/Food/DoorDash.list) | `*.cdn4dd.com`、`*.caviar.com`、`*.wolt.com` | [www.doordash.com](https://www.doordash.com/) | DoorDash 静态资源 CDN（cdn4dd.com）及旗下 Wolt / Caviar 官方域补全（DoH 核验） |
| [Food/Deliveroo](Surge/Food/Deliveroo.list) | `*.deliveroo.fr`、`*.deliveroo.it`、`*.deliveroo.com.sg`、`*.deliveroo.hk`、`*.deliveroo.ae`、`*.roocdn.com` | [deliveroo.co.uk](https://deliveroo.co.uk/) | Deliveroo 各地区站点与静态 CDN roocdn.com 补全（同 mona/phil.ns.cloudflare.com，DoH 核验） |
| [Food/Grubhub](Surge/Food/Grubhub.list) | `*.seamless.com` | [www.grubhub.com](https://www.grubhub.com/) | Grubhub 旗下 Seamless 官方域补全（DoH 核验） |
| [Food/JustEat](Surge/Food/JustEat.list) | `*.just-eat.com`、`*.just-eat.es`、`*.just-eat.it`、`*.justeattakeaway.com`、`*.takeaway.com`、`*.lieferando.de`、`*.thuisbezorgd.nl`、`*.skipthedishes.com` | [www.just-eat.co.uk](https://www.just-eat.co.uk/) | Just Eat Takeaway 集团旗下欧洲与加拿大品牌官方域补全（DoH 核验） |
| [星巴克 · Starbucks](Surge/Food/Starbucks.list) | `*.starbucks.co.jp`、`*.starbucks.co.uk`、`*.starbucks.ca`、`*.starbucks.com.hk`、`*.starbucks.com.sg`、`*.starbucks.com.tw`、`*.sbux.co` | [www.starbucks.com](https://www.starbucks.com/) | 星巴克海外地区官方站点与短链 sbux.co 补全（中国区已独立为 StarbucksChina，DoH 核验） |
| [麦当劳 · McDonalds](Surge/Food/McDonalds.list) | `*.mcdonalds.co.uk`、`*.mcdonalds.co.jp`、`*.mcdonalds.de`、`*.mcdonalds.fr`、`*.mcdonalds.com.au`、`*.mcdonalds.com.hk`、`*.mcdonalds.com.sg`、`*.mcdonalds.com.tw`、`*.mcd.com` | [www.mcdonalds.com](https://www.mcdonalds.com/) | 麦当劳海外各地区官方站点与 mcd.com 补全（中国区已独立为 McDonaldsChina，DoH 核验） |
| [达美乐 · Dominos](Surge/Food/Dominos.list) | `*.dominos.co.uk`、`*.dominos.ca`、`*.dominos.com.au`、`*.dominos.jp` | [www.dominos.com](https://www.dominos.com/) | 达美乐主要海外地区官方域补全（DoH 核验） |
| [瑞幸咖啡 · Luckin](Surge/Food/Luckin.list) | `*.luckincoffee.com` | [www.lkcoffee.com](https://www.lkcoffee.com/) | 瑞幸咖啡官方主域 luckincoffee.com 补全（DoH 核验） |
| [盒马 · Hema](Surge/Food/Hema.list) | `*.freshhema.com` | [www.freshippo.com](https://www.freshippo.com/) | 盒马鲜生官方主域 freshhema.com 补全（ns*.taobao.com，DoH 核验） |
| [DHL](Surge/Logistics/DHL.list) | `*.dhl.de`、`*.dhl.co.uk`、`*.dhl.fr`、`*.dhl.nl`、`*.dhl.it`、`*.dhl.es`、`*.dhl.com.hk`、`*.dhl.com.sg`、`*.dhl.com.tw`、`*.dhl.co.jp`、`*.dhl.com.au`、`*.dhl.ca` | [www.dhl.com](https://www.dhl.com/) | DHL 全球主要地区官方站点补全（f5clouddns，DoH 核验） |
| [Logistics/FedEx](Surge/Logistics/FedEx.list) | `*.fedex.ca`、`*.fedex.co.jp`、`*.tnt.com` | [www.fedex.com](https://www.fedex.com/) | FedEx 地区站及旗下 TNT 官方域补全（*.dns.fedex.com，DoH 核验） |
| [Logistics/UPS](Surge/Logistics/UPS.list) | `*.upsmailinnovations.com` | [www.ups.com](https://www.ups.com/) | UPS Mail Innovations 官方域补全（ns*.ups.com，DoH 核验） |
| [美国邮政 · USPS](Surge/Logistics/USPS.list) | `*.usps.gov` | [www.usps.com](https://www.usps.com/) | USPS 官方政府域 usps.gov 补全（dns*.usps.com，DoH 核验） |
| [皇家邮政 · RoyalMail](Surge/Logistics/RoyalMail.list) | `*.parcelforce.com` | [www.royalmail.com](https://www.royalmail.com/) | 英国皇家邮政旗下 Parcelforce 官方域补全（consignia.com，DoH 核验） |
| [日本邮便 · JapanPost](Surge/Logistics/JapanPost.list) | `*.yu-bin.jp` | [www.post.japanpost.jp](https://www.post.japanpost.jp/) | 日本邮便官方服务域 yu-bin.jp 补全（DoH 核验） |
| [中通快递 · ZTO](Surge/Logistics/ZTO.list) | `*.zto.cn` | [www.zto.com](https://www.zto.com/) | 中通快递国内短域 zto.cn 补全（DoH 核验） |
| [韵达快递 · Yunda](Surge/Logistics/Yunda.list) | `*.yundasys.com` | [www.yundaex.com](https://www.yundaex.com/) | 韵达快递官方系统域 yundasys.com 补全（DoH 核验） |
| [邮政速递 · EMS](Surge/Logistics/EMS.list) | `*.11183.com.cn` | [www.ems.com.cn](https://www.ems.com.cn/) | 中国邮政速递物流 EMS 11183 官方域补全（DoH 核验） |
| [中国国航 · AirChina](Surge/Airlines/AirChina.list) | `*.airchina.com`、`*.airchina.us`、`*.airchina.de`、`*.airchina.co.uk` | [www.airchina.com.cn](https://www.airchina.com.cn/) | 中国国际航空国际站点公式域补全（DoH 核验） |
| [南方航空 · ChinaSouthern](Surge/Airlines/ChinaSouthern.list) | `*.cs-air.com` | [www.csair.com](https://www.csair.com/) | 中国南方航空基础设施域 cs-air.com 补全（DoH 核验） |
| [全日空 · ANA](Surge/Airlines/ANA.list) | `*.anaskyweb.com` | [www.ana.co.jp](https://www.ana.co.jp/) | 全日空 ANA Sky Web 官方订票域补全（DoH 核验） |
| [日本航空 · JAL](Surge/Airlines/JAL.list) | `*.jal.com` | [www.jal.co.jp](https://www.jal.co.jp/) | 日本航空 JAL 国际主域 jal.com 补全（DoH 核验） |
| [美联航 · United](Surge/Airlines/United.list) | `*.ual.com` | [www.united.com](https://www.united.com/) | 美联航 United Airlines 官方域 ual.com 补全（DoH 核验） |
| [汉莎航空 · Lufthansa](Surge/Airlines/Lufthansa.list) | `*.lufthansagroup.com`、`*.miles-and-more.com` | [www.lufthansa.com](https://www.lufthansa.com/) | 汉莎航空集团与 Miles & More 常旅客官方域补全（DoH 核验） |
| [阿联酋航空 · Emirates](Surge/Airlines/Emirates.list) | `*.ek.ae` | [www.emirates.com](https://www.emirates.com/) | 阿联酋航空官方短域 ek.ae 补全（DoH 核验） |
| [英国航空 · BritishAirways](Surge/Airlines/BritishAirways.list) | `*.ba.com` | [www.britishairways.com](https://www.britishairways.com/) | 英国航空官方短域 ba.com 补全（ns2.britishairways.com，DoH 核验） |
| [国泰航空 · Cathay](Surge/Airlines/Cathay.list) | `*.cathay.com`、`*.asiamiles.com` | [www.cathaypacific.com](https://www.cathaypacific.com/) | 国泰航空 cathay.com 与亚洲万里通官方域补全（DoH 核验） |
| [美国航空 · AmericanAir](Surge/Airlines/AmericanAir.list) | `*.americanairlines.co.uk`、`*.americanairlines.jp` | [www.aa.com](https://www.aa.com/) | 美国航空英日地区站官方域补全（DoH 核验） |
| [新加坡航空 · SingaporeAir](Surge/Airlines/SingaporeAir.list) | `*.krisflyer.com` | [www.singaporeair.com](https://www.singaporeair.com/) | 新加坡航空 KrisFlyer 常旅客官方域补全（DoH 核验） |

## 第十七阶段 · Google 全球官方域名清单与生态全家桶根后缀升格

基于 Google 官方 `supported_domains` 清单、权威 NS 与活区 DoH 独立核验，补齐全部剩余 139 个海外地区 ccTLD 与 54 个 Google 旗下第一方域，同时为生态全家桶聚合包配置第一方根后缀升格。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [Google/Search](Surge/Google/Search.list) | `*.google.ad`、`*.google.al`、`*.google.am`、`*.google.as`、`*.google.az`、`*.google.ba`、`*.google.bf`、`*.google.bg`、`*.google.bi`、`*.google.bj`、`*.google.bs`、`*.google.bt`、`*.google.by`、`*.google.cat`、`*.google.cd`、`*.google.cf`、`*.google.cg`、`*.google.ci`、`*.google.cl`、`*.google.cm`、`*.google.co.ao`、`*.google.co.bw`、`*.google.co.ck`、`*.google.co.cr`、`*.google.co.ke`、`*.google.co.ls`、`*.google.co.ma`、`*.google.co.mz`、`*.google.co.tz`、`*.google.co.ug`、`*.google.co.uz`、`*.google.co.vi`、`*.google.co.zm`、`*.google.co.zw`、`*.google.com.af`、`*.google.com.ag`、`*.google.com.bd`、`*.google.com.bh`、`*.google.com.bn`、`*.google.com.bo`、`*.google.com.bz`、`*.google.com.cu`、`*.google.com.cy`、`*.google.com.do`、`*.google.com.ec`、`*.google.com.et`、`*.google.com.fj`、`*.google.com.gh`、`*.google.com.gi`、`*.google.com.gt`、`*.google.com.jm`、`*.google.com.kh`、`*.google.com.kw`、`*.google.com.lb`、`*.google.com.ly`、`*.google.com.mm`、`*.google.com.mt`、`*.google.com.na`、`*.google.com.ni`、`*.google.com.np`、`*.google.com.om`、`*.google.com.pa`、`*.google.com.pe`、`*.google.com.pg`、`*.google.com.pr`、`*.google.com.py`、`*.google.com.qa`、`*.google.com.sb`、`*.google.com.sl`、`*.google.com.sv`、`*.google.com.tj`、`*.google.com.ua`、`*.google.com.uy`、`*.google.com.vc`、`*.google.cv`、`*.google.dj`、`*.google.dm`、`*.google.dz`、`*.google.ee`、`*.google.fm`、`*.google.ga`、`*.google.ge`、`*.google.gg`、`*.google.gl`、`*.google.gm`、`*.google.gy`、`*.google.hn`、`*.google.hr`、`*.google.ht`、`*.google.hu`、`*.google.im`、`*.google.iq`、`*.google.is`、`*.google.je`、`*.google.jo`、`*.google.kg`、`*.google.ki`、`*.google.kz`、`*.google.la`、`*.google.li`、`*.google.lk`、`*.google.lt`、`*.google.lu`、`*.google.lv`、`*.google.md`、`*.google.me`、`*.google.mg`、`*.google.mk`、`*.google.ml`、`*.google.mn`、`*.google.mu`、`*.google.mv`、`*.google.mw`、`*.google.ne`、`*.google.nr`、`*.google.nu`、`*.google.pn`、`*.google.ps`、`*.google.rs`、`*.google.ru`、`*.google.rw`、`*.google.sc`、`*.google.sh`、`*.google.si`、`*.google.sk`、`*.google.sm`、`*.google.sn`、`*.google.so`、`*.google.sr`、`*.google.st`、`*.google.td`、`*.google.tg`、`*.google.tl`、`*.google.tm`、`*.google.tn`、`*.google.to`、`*.google.tt`、`*.google.vu`、`*.google.ws` | [www.google.com/supported_domains](https://www.google.com/supported_domains) | Google 官方 supported_domains 清单剩余全部 139 个海外地区搜索 ccTLD 完整后缀（DoH 100% 存活，排除 google.cn） |
| [Google/Search](Surge/Google/Search.list) | `*.ai.google`、`*.research.google`、`*.design.google`、`*.grow.google`、`*.store.google`、`*.tv.google`、`*.home.google`、`*.health.google`、`*.quantumai.google`、`*.crisisresponse.google`、`*.sustainability.google`、`*.environment.google`、`*.privacy.google`、`*.security.google`、`*.families.google`、`*.lens.google`、`*.google.org`、`*.google.net`、`*.google.io`、`*.googlecommerce.com`、`*.googleartproject.com`、`*.googleinsidesearch.com`、`*.googlestore.com`、`*.madebygoogle.com`、`*.feedburner.com`、`*.deja.com`、`*.whatbrowser.org`、`*.picasa.com`、`*.picasaweb.com`、`*.panoramio.com`、`*.snapseed.com`、`*.stadia.com`、`*.265.com`、`*.googlefiber.com` | [about.google](https://about.google/products/) | Google 官方 .google 品牌域及经 ns*.google.com / zdns.google 核验的第一方产品与历史域补全（DoH 核验） |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `*.gvt5.com`、`*.gvt6.com`、`*.gvt7.com`、`*.gvt9.com`、`*.gmodules.com`、`*.widevine.com`、`*.recaptcha.com`、`*.virustotal.com`、`*.chromeexperiments.com`、`*.keyhole.com` | [about.google](https://about.google/products/) | Google CDN（gvt5/6/7/9）、Widevine DRM、reCAPTCHA、VirusTotal 等第一方域补全（不含广告域，DoH / NS 核验） |
| [Google/Developers](Surge/Google/Developers.list) | `*.developers.google`、`*.v8.dev`、`*.polymer-project.org`、`*.lit.dev` | [developers.google.com](https://developers.google.com/) | Google 开发者品牌域与 V8 / Polymer / Lit 官方域补全（DoH / NS 核验） |
| [谷歌办公套件 · Workspace](Surge/Google/Workspace.list) | `*.workspace.google`、`*.googleworkspace.com`、`*.gsuite.com`、`*.googleapps.com` | [workspace.google.com](https://workspace.google.com/) | Google Workspace / G Suite 官方域补全（DoH / NS 核验） |
| [Google/Play](Surge/Google/Play.list) | `*.play.google`、`*.googleplay.com` | [play.google.com](https://play.google.com/) | Google Play 品牌域补全（DoH / NS 核验） |
| [Google/Scholar](Surge/Google/Scholar.list) | `*.googlescholar.com` | [scholar.google.com](https://scholar.google.com/) | Google Scholar 官方域补全（DoH / NS 核验） |
| [Google/Wallet](Surge/Google/Wallet.list) | `*.pay.google` | [pay.google.com](https://pay.google.com/) | Google Pay 官方品牌域补全（DoH / NS 核验） |
| [Google/Meet](Surge/Google/Meet.list) | `*.meet.google` | [meet.google.com](https://meet.google.com/) | Google Meet 官方品牌域补全（DoH / NS 核验） |
| [Google/Cloud](Surge/Google/Cloud.list) | `*.apigee.com`、`*.apigee.net`、`*.dialogflow.com`、`*.looker.com`、`*.mandiant.com`、`*.chronicle.security` | [cloud.google.com](https://cloud.google.com/) | Google Cloud 旗下 Apigee / Dialogflow / Looker / Mandiant / Chronicle 官方域补全（DoH 核验） |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `*.firebase.com` | [firebase.google.com](https://firebase.google.com/) | Firebase 官方品牌域补全（DoH / NS 核验） |
| [AI/DeepMind](Surge/AI/DeepMind.list) | `*.deepmind.com` | [deepmind.google](https://deepmind.google/) | Google DeepMind 官方 .com 域补全（DoH / NS 核验） |

## 第十七阶段 · Google 功能域补充（方案 C 核对）

对照 Google 实际流量/旧规则差异复核，补入经 DoH 与权威 NS 独立核验的 4 个非广告第一方功能域。

| 规则文件 | 匹配范围 | 官方依据 | 核对内容 |
| --- | --- | --- | --- |
| [谷歌共享服务 · SharedServices](Surge/Google/SharedServices.list) | `*.bdn.dev`、`*.floonet.goog` | [about.google](https://about.google/products/) | Google 下载重定向域 bdn.dev（YouTube TLS SAN / ns*.google.com）与联邦学习服务端域 floonet.goog（ns*.google.com，DoH 核验） |
| [Google/Search](Surge/Google/Search.list) | `*.googleflights.net` | [www.google.com/travel/flights](https://www.google.com/travel/flights) | Google Flights QPX 机票引擎域 googleflights.net（ns*.googledomains.com，DoH 核验） |
| [Cloud/Firebase](Surge/Cloud/Firebase.list) | `*.crashlytics.com` | [firebase.google.com/products/crashlytics](https://firebase.google.com/products/crashlytics) | Firebase Crashlytics 官方 SDK 配置与崩溃上报域（ns*.google.com，DoH 核验） |

## Apple 服务补充 · 2026-12-21

| 规则文件 | 匹配范围 | 依据 | 范围说明 |
| --- | --- | --- | --- |
| [Apple/AppleCore](Surge/Apple/AppleCore.list) | `news-assets.apple.com` | [Apple](https://news-assets.apple.com/) | Apple News 资源主机。Apple 域名、双 DoH 与 HTTPS 验证，仅匹配该主机，根路径返回 400。 |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `beta.itunes.apple.com` | [Apple](https://beta.itunes.apple.com/) | Apple 官方 TestFlight 入口，HTTPS 页面标题及描述明确标注 TestFlight。 |
| [Apple/iCloud](Surge/Apple/iCloud.list) | `findmy.apple.com` | [Apple](https://findmy.apple.com/) | 查找服务主机。Apple 域名、双 DoH 与 HTTPS 验证，根路径返回 400。 |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `apple-pay-gateway.apple.com`、`cn-apple-pay-gateway.apple.com` | [Apple](https://developer.apple.com/documentation/applepayontheweb/requesting-an-apple-pay-payment-session) | Apple Pay 官方支付会话网关，区分全球与中国大陆入口。 |

## 独立服务 IP 数据源

[Google 官方说明](https://docs.cloud.google.com/vpc/docs/configure-private-google-access) 定义了 [goog.json](https://www.gstatic.com/ipranges/goog.json) 与 [cloud.json](https://www.gstatic.com/ipranges/cloud.json) 的关系。Google-IP 使用同批次的两个集合做 IPv4 和 IPv6 地址差集，排除 Google Cloud 客户可用地址。原始覆盖范围经无损合并后保存在 [Google 地址快照](tools/google_ip.json)。它可能覆盖不同 Google 产品及公共 DNS。

OpenAI [官方网络说明](https://help.openai.com/en/articles/9247338) 列出的 [ChatGPT 语音地址](https://openai.com/chatgpt-voice.json) 经单地址检查写入 [语音快照](tools/voice_ip.json)。地址订阅匹配所有端口。APNs-IP 与 Telegram-IP 直接从已核验的 [Apple 推送](Surge/Apple/Push.list) 和 [Telegram](Surge/Social/Telegram.list) 主库提取，压缩相邻网段后地址集合不变。

[公共后缀表](https://publicsuffix.org/list/) 只用于提示域名边界，未将其作为分流数据导入。Google 搜索范围另与 [官方地区清单](https://www.google.com/supported_domains) 比较，保留 google.cn 不整体升格的约定。
