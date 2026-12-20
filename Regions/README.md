# APNIC 地址分配规则

[地区和网段统计](../README.md#地区-ip-规则) · [文件摘要](APNIC/manifest.json) · [APNIC 原始数据目录](https://ftp.apnic.net/stats/apnic/) · [Surge IP 规则语法](https://manual.nssurge.com/rules/ip.html)

每份文件按 APNIC 报告中的地区代码和地址族划分，并为每个地区同步生成合并了 IPv4 与 IPv6 的单文件（如 `CN.list`）。首批包含中国大陆（CN）、中国香港（HK）、中国澳门（MO）、中国台湾（TW）、日本（JP）、韩国（KR）、新加坡（SG）和澳大利亚（AU）。其他注册机构登记的同代码地址不在本批范围内。

## `no-resolve` 使用说明

本目录下的 `.list` 文件不包含 `,no-resolve` 选项，便于在 Surge 配置中按规则位置灵活控制：

- **国内 IP 兜底直连**（放在全部域名规则之后，有意触发本地 DNS 以判断解析结果是否归属国内）：
  ```ini
  RULE-SET,https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Regions/APNIC/CN.list,DIRECT
  ```
- **境外地区 IP 或防本地 DNS 泄露场景**（只匹配裸 IP 连接，不对未解析域名触发本地 DNS 查询）：
  ```ini
  RULE-SET,https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Regions/APNIC/JP.list,PROXY_JP,no-resolve
  ```

## 生成方法

1. 核对报告版本、注册机构、总记录数和各类型汇总。只处理 allocated 或 assigned 状态的地址段。
2. IPv4 的数量字段表示连续地址数，按起点和数量计算闭区间，再拆成精确的 CIDR。IPv6 的数量字段直接表示前缀长度。
3. 检查重复、包含和跨地区重叠。仅在相同地区和地址族内合并完整相邻前缀，校验合并前后的地址总量。
4. 生成纯文本分协议文件与 v4+v6 合并文件，输出原始数据和各文件的 SHA-256 摘要、快照编号及网段数。生成器只使用 Python 标准库。
5. `tools/regions.py` 同样支持通过 `--registry arin|ripe --codes US,GB,DE --output ...` 在本地按相同算法处理 ARIN 与 RIPE 官方 delegated 统计文件。

APNIC 的报告描述初始分配或指派地区。实际使用地点、网络路由、地址转移与跨地区部署可能不同。APNIC 不保证报告准确性，也不对使用这些资料造成的损失负责。原始报告的使用条件适用于源数据。
