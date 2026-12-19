# 变更记录

## 第三阶段 · 服务扩充

- 新增国内服务、金融与支付、购物、云计算、网络测速五类共 111 份文件、370 条精确匹配规则。没有新增整域后缀。
- 将 b23.tv、tidalhifi.com 和 www.jetbrains.net 的依据记入[来源索引](SOURCES.md#第三阶段复核)。原来的三个后缀收窄到已确认主机，其他子域不再匹配。
- 新增[规则目录](CATALOG.md)，按服务展示规则数、待补证数和原文链接。打包时核对目录是否与文件一致。
- [待补证条目](REVIEW.md#待补证)由 33 条降至 30 条。DNS 记录只用于复核，尚未进行 Surge 真机测试。

## 第二阶段 · APNIC 20261220

- 新增八个地区的 16 个 IP 规则文件，含 20,145 个 IPv4 网段及 5,941 个 IPv6 网段。地区数据按 APNIC 登记分配记录整理。
- 保留第一阶段的 173 份域名规则文件，未根据单次 DNS 结果删除条目。
- 增加 DNS 复核、地区数据更新、统计刷新、三种规则包导出及离线测试。Surge 真机验证待完成。

## [第一阶段 · bb9a827](https://github.com/Luke-Lab666/FlowAtlas/commit/bb9a827)

核对 358 条规则，调整 5 条，新增 12 个主机。详见[第一阶段记录](REVIEW.md)。

## [补充官方资料 · 60febd8](https://github.com/Luke-Lab666/FlowAtlas/commit/60febd8)

增加来源索引和离线校验，覆盖 172 份文件、564 条规则。

## [首版 · dc27e0e](https://github.com/Luke-Lab666/FlowAtlas/commit/dc27e0e)

收录 150 份文件、408 条规则。
