# 域名依据

下表只列出已对照服务商资料的规则。未列出的条目沿用首版草稿，仍待核对。链接指向服务商原文，规则文件不依赖这些链接。

带 `*.` 的条目采用 `DOMAIN-SUFFIX`，覆盖根域及其子域。官方通配符是归类依据，根域能否访问、所有子域是否专属以及实际业务覆盖率仍需实测。其余条目为 `DOMAIN` 精确匹配。

## [Apple · 企业网络主机清单](https://support.apple.com/en-us/101555)

| 规则文件 | 匹配范围 |
| --- | --- |
| [Apple/AppleIntelligence](Surge/Apple/AppleIntelligence.list) | `apple-relay.apple.com`、`apple-relay.cloudflare.com`、`apple-relay.fastly-edge.com`、`cp4.cloudflare.com` |
| [Apple/Siri](Surge/Apple/Siri.list) | `guzzoni.apple.com` |
| [Apple/Search](Surge/Apple/Search.list) | `*.smoot.apple.com` |
| [Apple/AppleAccount](Surge/Apple/AppleAccount.list) | `account.apple.com`、`idmsa.apple.com`、`appleid.cdn-apple.com`、`gsa.apple.com` |
| [Apple/AppStore](Surge/Apple/AppStore.list) | `*.apps.apple.com` |
| [Apple/StoreAssets](Surge/Apple/StoreAssets.list) | `*.mzstatic.com` |
| [Apple/AppleMaps](Surge/Apple/AppleMaps.list) | `*.apple-mapkit.com` |
| [Apple/Push](Surge/Apple/Push.list) | `*.push.apple.com` |
| [Apple/iCloud](Surge/Apple/iCloud.list) | `*.icloud.com`、`*.icloud.com.cn`、`*.icloud-content.com`、`*.icloud.apple.com`、`*.apple-cloudkit.com`、`*.apple-livephotoskit.com`、`*.apzones.com`、`*.iwork.apple.com` |
| [Apple/SoftwareUpdate](Surge/Apple/SoftwareUpdate.list) | `appldnld.apple.com`、`configuration.apple.com`、`gdmf.apple.com`、`gg.apple.com`、`ig.apple.com`、`mesu.apple.com`、`oscdn.apple.com`、`osrecovery.apple.com`、`skl.apple.com`、`swcdn.apple.com`、`swdist.apple.com`、`swdownload.apple.com`、`swscan.apple.com`、`updates-http.cdn-apple.com`、`updates.cdn-apple.com`、`gdmf-ados.apple.com`、`gsra.apple.com`、`wkms-public.apple.com`、`fcs-keys-pub-prod.cdn-apple.com` |
| [Apple/Beta](Surge/Apple/Beta.list) | `bpapi.apple.com`、`cssubmissions.apple.com`、`fba.apple.com` |
| [Apple/ContentCaching](Surge/Apple/ContentCaching.list) | `lcdn-registration.apple.com`、`suconfig.apple.com`、`lcdn-locator.apple.com`、`serverstatus.apple.com` |
| [Apple/DeviceSetup](Surge/Apple/DeviceSetup.list) | `albert.apple.com`、`captive.apple.com`、`sq-device.apple.com` |
| [Apple/DeviceManagement](Surge/Apple/DeviceManagement.list) | `deviceenrollment.apple.com`、`deviceservices-external.apple.com`、`iprofiles.apple.com`、`mdmenrollment.apple.com`、`axm-servicediscovery.apple.com`、`axm-adm-enroll.apple.com`、`axm-adm-mdm.apple.com`、`axm-adm-scep.apple.com` |
| [Apple/Business](Surge/Apple/Business.list) | `*.business.apple.com`、`api-business.apple.com`、`api.ent.apple.com` |
| [Apple/Education](Surge/Apple/Education.list) | `*.school.apple.com`、`api-school.apple.com`、`api.edu.apple.com`、`upload.appleschoolcontent.com`、`pg-bootstrap.itunes.apple.com`、`cls-iosclient.itunes.apple.com`、`cls-ingest.itunes.apple.com` |
| [Apple/Time](Surge/Apple/Time.list) | `time.apple.com`、`time-ios.apple.com`、`time-macos.apple.com` |
| [Apple/Certificates](Surge/Apple/Certificates.list) | `certs.apple.com`、`crl.apple.com`、`ocsp.apple.com`、`ocsp2.apple.com`、`valid.apple.com` |
| [Apple/AppValidation](Surge/Apple/AppValidation.list) | `ppq.apple.com`、`*.appattest.apple.com` |
| [Apple/AssociatedDomains](Surge/Apple/AssociatedDomains.list) | `app-site-association.cdn-apple.com`、`app-site-association.networking.apple` |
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
| [Google/Sites](Surge/Google/Sites.list) | `*.sites.google.com` |
| [Google/AppsScript](Surge/Google/AppsScript.list) | `script.google.com` |
| [Google/Takeout](Surge/Google/Takeout.list) | `takeout.google.com` |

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
| [Microsoft/OneNote](Surge/Microsoft/OneNote.list) | `*.onenote.com` |
| [Microsoft/SharePoint](Surge/Microsoft/SharePoint.list) | `*.sharepoint.com`、`*.sharepointonline.com`、`spoprod-a.akamaihd.net` |
| [Microsoft/Graph](Surge/Microsoft/Graph.list) | `graph.microsoft.com`、`graph.windows.net` |
| [Microsoft/PowerPlatform](Surge/Microsoft/PowerPlatform.list) | `*.flow.microsoft.com`、`*.powerapps.com`、`*.powerautomate.com` |
| [Microsoft/Sway](Surge/Microsoft/Sway.list) | `sway.com`、`www.sway.com`、`eus-www.sway-cdn.com`、`wus-www.sway-cdn.com`、`eus-www.sway-extensions.com`、`wus-www.sway-extensions.com` |
