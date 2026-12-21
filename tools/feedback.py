"""反馈闭环（第 9 条）：从 Surge 请求记录找出走 FINAL 或未被 FlowAtlas 命中的域名，按次数排序并给出归属判断。

python3 tools/feedback.py 请求记录.json                 列表输出
python3 tools/feedback.py 请求记录.json --out 缺失清单.md  一并写出缺失清单
完全离线：只读本地文件，不联网、不上传。Pages 上的「反馈」页使用同一套判断规则（site/feedback.js）。

支持的记录格式与 tools/surge_trace.py 相同：Surge HTTP API /v1/requests/recent 的 JSON、JSONL、
CSV（Host/URL/Rule/Policy 列）、Surge 最近请求文本、每行一个主机名。
"""
import argparse
import ipaddress as ip
import json
import sys
from collections import Counter
from pathlib import Path

import atlas
import surge_trace

# 常见二级公共后缀；只用于推断「同主域」，不用于生成规则
SECOND_LEVEL = {
    "co.uk", "org.uk", "ac.uk", "gov.uk", "com.cn", "net.cn", "org.cn", "gov.cn", "edu.cn", "com.hk", "com.tw",
    "org.tw", "co.jp", "ne.jp", "or.jp", "co.kr", "or.kr", "com.au", "net.au", "org.au", "com.sg", "com.my",
    "co.in", "co.id", "co.th", "com.br", "com.mx", "com.ar", "co.nz", "com.tr", "com.vn", "com.ph", "co.za",
}
THIRD_PARTY = ("akamai", "akamaiedge", "akamaihd", "akamaized", "edgesuite", "edgekey", "cloudfront", "fastly",
               "cloudflare", "azureedge", "trafficmanager", "amazonaws", "googleapis", "gstatic", "googleusercontent",
               "jsdelivr", "unpkg", "cdnjs", "doubleclick", "googletagmanager", "google-analytics", "sentry",
               "segment", "mixpanel", "appsflyer", "adjust", "branch", "onetrust", "cookielaw", "qcloud",
               "myqcloud", "aliyuncs", "kunlun", "alicdn", "bdstatic", "bcebos", "wscdns", "chinacache", "ksyun")


def registrable(host):
    parts = host.split(".")
    if len(parts) >= 3 and ".".join(parts[-2:]) in SECOND_LEVEL:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


class Library:
    def __init__(self, a):
        self.a = a
        self.exact, self.suffix, self.nets = {}, {}, []
        self.by_root = {}
        for sid, data in {**a.services, **a.shared}.items():
            for r in data["rules"]:
                kind, value = r["rule"].split(",")[:2]
                if kind == "DOMAIN":
                    self.exact[value] = sid
                elif kind == "DOMAIN-SUFFIX":
                    self.suffix[value] = sid
                else:
                    self.nets.append((ip.ip_network(value), sid))
                    continue
                self.by_root.setdefault(registrable(value), set()).add(sid)

    def match(self, target):
        try:
            addr = ip.ip_address(target)
        except ValueError:
            addr = None
        if addr is not None:
            return next((sid for net, sid in self.nets if addr.version == net.version and addr in net), None)
        if target in self.exact:
            return self.exact[target]
        parts = target.split(".")
        for i in range(len(parts) - 1):
            s = ".".join(parts[i:])
            if s in self.suffix:
                return self.suffix[s]
        return None

    def judge(self, host):
        """按分类标准给出建议（第 1、2 条）。返回 (类别, 建议归属, 说明)。"""
        try:
            ip.ip_address(host)
            return "IP", "", "直连 IP：只有服务商公布的官方网段才收录（带 no-resolve）"
        except ValueError:
            pass
        root = registrable(host)
        labels = set(host.replace("-", ".").split("."))
        if any(t in labels or root.startswith(t + ".") for t in THIRD_PARTY):
            return "第三方", "", "第三方 CDN/统计/推送域名：查明实际使用它的服务后归入该服务并标注作用（第 2 条②）"
        owners = sorted(s for s in self.by_root.get(root, ()) if not s.startswith("@"))
        if len(owners) == 1:
            sid = owners[0]
            return "同主域", sid, f"与 {sid}（{self.a.services[sid]['name']}）同一主域：核实属于该服务后补入（第 2 条①）"
        if len(owners) > 1:
            return "同主域多服务", " / ".join(owners[:4]), "主域下有多份主库：按主机实际用途归入其一；多个服务共用则进共享源（第 2 条③）"
        return "新服务", "", "本库没有该主域：若有独立入口（App 或网址）则新建主库，否则并入所属服务（第 1 条）"


def analyse(records, lib):
    final_known = any(rule for _, _, rule, _ in records)
    counts, apps, why = Counter(), {}, {}
    for target, proc, rule, policy in records:
        if final_known:
            if rule.strip().upper() != "FINAL":
                continue
        elif lib.match(target):
            continue
        counts[target] += 1
        apps.setdefault(target, Counter())[proc] += 1
    rows = []
    for host, n in counts.most_common():
        kind, owner, note = lib.judge(host)
        rows.append({"host": host, "count": n, "matched": lib.match(host), "kind": kind, "owner": owner,
                     "note": note, "apps": [p for p, _ in apps[host].most_common(3) if p != "(unknown)"]})
    return final_known, rows


def markdown(rows, final_known, source):
    basis = "Surge 记录中规则为 FINAL 的请求" if final_known else "记录未含规则列，按「未被 FlowAtlas 任一规则命中」统计"
    out = ["# FlowAtlas 缺失清单", "", f"来源：{source}（{basis}）。按次数排序；建议只供判断，收录前须在 sources/ 写明依据。", "",
           "| 次数 | 主机 | 判断 | 建议归属 | 说明 | 应用 |", "| ---: | --- | --- | --- | --- | --- |"]
    for r in rows:
        extra = f"（本库已由 {r['matched']} 命中，FINAL 可能因规则顺序或未订阅）" if r["matched"] else ""
        out.append(f"| {r['count']} | `{r['host']}` | {r['kind']} | {r['owner']} | {r['note']}{extra} | "
                   f"{'、'.join(r['apps'])} |")
    return "\n".join(out) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("trace", type=Path)
    parser.add_argument("--out", type=Path, help="写出 Markdown 缺失清单")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出")
    parser.add_argument("--top", type=int, default=50)
    args = parser.parse_args(argv)
    lib = Library(atlas.Atlas())
    records = surge_trace.load_trace(args.trace)
    final_known, rows = analyse(records, lib)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
    else:
        print(f"共 {len(records)} 条请求，{'FINAL' if final_known else '未命中'}主机 {len(rows)} 个"
              f"（{sum(r['count'] for r in rows)} 次）")
        for r in rows[:args.top]:
            print(f"{r['count']:>6}  {r['host']:<45} {r['kind']:<6} {r['owner']}")
    if args.out:
        args.out.write_text(markdown(rows, final_known, args.trace.name), encoding="utf-8")
        print(f"缺失清单已写入 {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
