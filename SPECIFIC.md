# 服务细分规则

这里的主机已被主库中的后缀覆盖。细分文件只包含精确的 `DOMAIN` 条目，单独统计和打包。每行列出覆盖它的原文件和核对依据。官方入口、文档和页面引用只能确认主机关联，同一主机可能承担多项业务。

Surge 按顺序匹配。以 `gamejoin.roblox.com` 为例，若 RobloxJoin 排在 Roblox 前面，会先命中 RobloxJoin。若顺序相反，则先命中 Roblox。其他子域如 `www.roblox.com` 只命中 Roblox。沿用原文件时，匹配范围保持不变。

[主库目录](CATALOG.md) · [主库依据](SOURCES.md) · [维护说明](MAINTENANCE.md)

## AI

| 细分文件 | 原文件 | 精确主机 | 依据 | 纯文本 |
| --- | --- | --- | --- | --- |
| [ClaudeDownload](Specific/AI/ClaudeDownload.list) | [AI/Claude](Surge/AI/Claude.list) | `downloads.claude.ai` | [code.claude.com](https://code.claude.com/docs/en/network-config) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/ClaudeDownload.list) |
| [DeepSeekAPI](Specific/AI/DeepSeekAPI.list) | [AI/DeepSeek](Surge/AI/DeepSeek.list) | `api.deepseek.com`、`platform.deepseek.com` | [api-docs.deepseek.com](https://api-docs.deepseek.com/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/DeepSeekAPI.list) |
| [DeepSeekChat](Specific/AI/DeepSeekChat.list) | [AI/DeepSeek](Surge/AI/DeepSeek.list) | `chat.deepseek.com` | [chat.deepseek.com](https://chat.deepseek.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/DeepSeekChat.list) |
| [GrokAPI](Specific/AI/GrokAPI.list) | [AI/Grok](Surge/AI/Grok.list) | `api.grok.com` | [docs.x.ai](https://docs.x.ai/docs/overview) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/GrokAPI.list) |
| [HuggingFaceInference](Specific/AI/HuggingFaceInference.list) | [AI/HuggingFace](Surge/AI/HuggingFace.list) | `router.huggingface.co` | [huggingface.co](https://huggingface.co/docs/inference-providers/en/index) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/HuggingFaceInference.list) |
| [KimiPlatform](Specific/AI/KimiPlatform.list) | [AI/Kimi](Surge/AI/Kimi.list) | `platform.kimi.com` | [platform.moonshot.cn](https://platform.moonshot.cn) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/KimiPlatform.list) |
| [MistralChat](Specific/AI/MistralChat.list) | [AI/Mistral](Surge/AI/Mistral.list) | `chat.mistral.ai` | [chat.mistral.ai](https://chat.mistral.ai) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/MistralChat.list) |
| [PerplexityAPI](Specific/AI/PerplexityAPI.list) | [AI/Perplexity](Surge/AI/Perplexity.list) | `api.perplexity.ai` | [docs.perplexity.ai](https://docs.perplexity.ai/docs/getting-started/quickstart) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/AI/PerplexityAPI.list) |

## 游戏

| 细分文件 | 原文件 | 精确主机 | 依据 | 纯文本 |
| --- | --- | --- | --- | --- |
| [BlizzardDownload](Specific/Game/BlizzardDownload.list) | [Game/Blizzard](Surge/Game/Blizzard.list) | `download.battle.net`、`downloader.battle.net` | [download.battle.net](https://download.battle.net/en-us/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/BlizzardDownload.list) |
| [EpicConnect](Specific/Game/EpicConnect.list) | [Game/EpicGames](Surge/Game/EpicGames.list) | `api.epicgames.dev` | [dev.epicgames.com](https://dev.epicgames.com/docs/web-api-ref/connect-web-api) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/EpicConnect.list) |
| [EpicLauncher](Specific/Game/EpicLauncher.list) | [Game/EpicGames](Surge/Game/EpicGames.list) | `launcher-public-service-prod06.ol.epicgames.com` | [store.epicgames.com](https://store.epicgames.com/en-US/download) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/EpicLauncher.list) |
| [EpicStore](Specific/Game/EpicStore.list) | [Game/EpicGames](Surge/Game/EpicGames.list) | `store.epicgames.com` | [store.epicgames.com](https://store.epicgames.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/EpicStore.list) |
| [LeagueDownload](Specific/Game/LeagueDownload.list) | [Game/RiotGames](Surge/Game/RiotGames.list) | `lol.secure.dyn.riotcdn.net` | [www.leagueoflegends.com](https://www.leagueoflegends.com/en-us/download/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/LeagueDownload.list) |
| [MinecraftDownload](Specific/Game/MinecraftDownload.list) | [Game/Minecraft](Surge/Game/Minecraft.list) | `launcher.mojang.com` | [www.minecraft.net](https://www.minecraft.net/en-us/download) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/MinecraftDownload.list) |
| [NintendoAccount](Specific/Game/NintendoAccount.list) | [Game/Nintendo](Surge/Game/Nintendo.list) | `accounts.nintendo.com` | [accounts.nintendo.com](https://accounts.nintendo.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/NintendoAccount.list) |
| [PlayStationStore](Specific/Game/PlayStationStore.list) | [Game/PlayStation](Surge/Game/PlayStation.list) | `store.playstation.com`、`direct.playstation.com` | [store.playstation.com](https://store.playstation.com)、[direct.playstation.com](https://direct.playstation.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/PlayStationStore.list) |
| [RiotAuth](Specific/Game/RiotAuth.list) | [Game/RiotGames](Surge/Game/RiotGames.list) | `auth.riotgames.com` | [developer.riotgames.com](https://developer.riotgames.com/docs/lol) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/RiotAuth.list) |
| [RobloxAssets](Specific/Game/RobloxAssets.list) | [Game/Roblox](Surge/Game/Roblox.list) | `assetdelivery.roblox.com` | [www.roblox.com](https://www.roblox.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/RobloxAssets.list) |
| [RobloxAuth](Specific/Game/RobloxAuth.list) | [Game/Roblox](Surge/Game/Roblox.list) | `auth.roblox.com` | [www.roblox.com](https://www.roblox.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/RobloxAuth.list) |
| [RobloxJoin](Specific/Game/RobloxJoin.list) | [Game/Roblox](Surge/Game/Roblox.list) | `gamejoin.roblox.com` | [www.roblox.com](https://www.roblox.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/RobloxJoin.list) |
| [UbisoftConnect](Specific/Game/UbisoftConnect.list) | [Game/Ubisoft](Surge/Game/Ubisoft.list) | `connect.ubisoft.com`、`account.ubisoft.com` | [www.ubisoft.com](https://www.ubisoft.com/en-us/ubisoft-connect) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/UbisoftConnect.list) |
| [ValorantDownload](Specific/Game/ValorantDownload.list) | [Game/RiotGames](Surge/Game/RiotGames.list) | `valorant.secure.dyn.riotcdn.net` | [playvalorant.com](https://playvalorant.com/en-us/download/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/ValorantDownload.list) |
| [XboxAccount](Specific/Game/XboxAccount.list) | [Game/Xbox](Surge/Game/Xbox.list) | `account.xbox.com` | [www.xbox.com](https://www.xbox.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/XboxAccount.list) |
| [XboxSessions](Specific/Game/XboxSessions.list) | [Game/Xbox](Surge/Game/Xbox.list) | `sessiondirectory.xboxlive.com` | [learn.microsoft.com](https://learn.microsoft.com/en-us/gaming/gdk/docs/services/multiplayer/mpsd/live-mpsd-overview) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Game/XboxSessions.list) |

## 流媒体

| 细分文件 | 原文件 | 精确主机 | 依据 | 纯文本 |
| --- | --- | --- | --- | --- |
| [BilibiliDownload](Specific/Media/BilibiliDownload.list) | [Media/Bilibili](Surge/Media/Bilibili.list) | `app.bilibili.com` | [app.bilibili.com](https://app.bilibili.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/BilibiliDownload.list) |
| [BilibiliLive](Specific/Media/BilibiliLive.list) | [Media/Bilibili](Surge/Media/Bilibili.list) | `live.bilibili.com` | [live.bilibili.com](https://live.bilibili.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/BilibiliLive.list) |
| [BilibiliPlayer](Specific/Media/BilibiliPlayer.list) | [Media/Bilibili](Surge/Media/Bilibili.list) | `player.bilibili.com` | [player.bilibili.com](https://player.bilibili.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/BilibiliPlayer.list) |
| [TwitchAPI](Specific/Media/TwitchAPI.list) | [Media/Twitch](Surge/Media/Twitch.list) | `api.twitch.tv` | [dev.twitch.tv](https://dev.twitch.tv/docs/api/get-started/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/TwitchAPI.list) |
| [TwitchAuth](Specific/Media/TwitchAuth.list) | [Media/Twitch](Surge/Media/Twitch.list) | `id.twitch.tv` | [dev.twitch.tv](https://dev.twitch.tv/docs/authentication/getting-tokens-oauth/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/TwitchAuth.list) |
| [TwitchChat](Specific/Media/TwitchChat.list) | [Media/Twitch](Surge/Media/Twitch.list) | `irc-ws.chat.twitch.tv`、`irc.chat.twitch.tv` | [dev.twitch.tv](https://dev.twitch.tv/docs/chat/irc/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/TwitchChat.list) |
| [TwitchPlayback](Specific/Media/TwitchPlayback.list) | [Media/Twitch](Surge/Media/Twitch.list) | `usher.ttvnw.net` | [www.twitch.tv](https://www.twitch.tv) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/TwitchPlayback.list) |
| [TwitchPlayer](Specific/Media/TwitchPlayer.list) | [Media/Twitch](Surge/Media/Twitch.list) | `player.twitch.tv`、`clips.twitch.tv` | [dev.twitch.tv](https://dev.twitch.tv/docs/embed/video-and-clips/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/TwitchPlayer.list) |
| [YoukuVideo](Specific/Media/YoukuVideo.list) | [Media/Youku](Surge/Media/Youku.list) | `v.youku.com` | [www.youku.com](https://www.youku.com/) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/YoukuVideo.list) |
| [YouTubeStudio](Specific/Media/YouTubeStudio.list) | [Media/YouTube](Surge/Media/YouTube.list) | `studio.youtube.com` | [developers.google.com](https://developers.google.com/youtube/iframe_api_reference) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Media/YouTubeStudio.list) |

## 音乐与音频

| 细分文件 | 原文件 | 精确主机 | 依据 | 纯文本 |
| --- | --- | --- | --- | --- |
| [NetEaseImages](Specific/Music/NetEaseImages.list) | [Media/NetEaseMusic](Surge/Media/NetEaseMusic.list) | `p1.music.126.net`、`p2.music.126.net`、`p3.music.126.net`、`p4.music.126.net`、`p5.music.126.net`、`p6.music.126.net` | [music.163.com](https://music.163.com/discover) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/NetEaseImages.list) |
| [NetEaseStatic](Specific/Music/NetEaseStatic.list) | [Media/NetEaseMusic](Surge/Media/NetEaseMusic.list) | `s1.music.126.net`、`s2.music.126.net`、`s3.music.126.net`、`s4.music.126.net` | [music.163.com](https://music.163.com/discover) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/NetEaseStatic.list) |
| [SoundCloudAPI](Specific/Music/SoundCloudAPI.list) | [Media/SoundCloud](Surge/Media/SoundCloud.list) | `api.soundcloud.com` | [developers.soundcloud.com](https://developers.soundcloud.com/docs/api/guide) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/SoundCloudAPI.list) |
| [SoundCloudPlayer](Specific/Music/SoundCloudPlayer.list) | [Media/SoundCloud](Surge/Media/SoundCloud.list) | `w.soundcloud.com` | [developers.soundcloud.com](https://developers.soundcloud.com/docs/api/html5-widget) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/SoundCloudPlayer.list) |
| [SpotifyAPI](Specific/Music/SpotifyAPI.list) | [Media/Spotify](Surge/Media/Spotify.list) | `api.spotify.com` | [developer.spotify.com](https://developer.spotify.com/documentation/web-api/reference/get-track) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/SpotifyAPI.list) |
| [SpotifyAuth](Specific/Music/SpotifyAuth.list) | [Media/Spotify](Surge/Media/Spotify.list) | `accounts.spotify.com` | [developer.spotify.com](https://developer.spotify.com/documentation/web-api/reference/get-track) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/SpotifyAuth.list) |
| [SpotifyPlayer](Specific/Music/SpotifyPlayer.list) | [Media/Spotify](Surge/Media/Spotify.list) | `open.spotify.com`、`spclient.wg.spotify.com`、`apresolve.spotify.com` | [open.spotify.com](https://open.spotify.com) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/SpotifyPlayer.list) |
| [YouTubeMusic](Specific/Music/YouTubeMusic.list) | [Media/YouTube](Surge/Media/YouTube.list) | `music.youtube.com` | [support.google.com](https://support.google.com/youtubemusic/answer/6313574?hl=en) | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Specific/Music/YouTubeMusic.list) |
