# -*- coding: utf-8 -*-
"""Compute exact discounted prices and emit <tr> fragments for the six families."""
from decimal import Decimal, ROUND_HALF_UP

def d(x):
    return Decimal(str(x))

def our_price(od, disc):
    """Return discounted hourly price rounded to 4 dp. disc is a percentage (15, 20...)."""
    return (d(od) * (1 - d(disc) / 100)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)

def fmt(x):
    s = str(x)
    if "." not in s:
        s += ".0000"
    return s

# family: (series, disc, [(size, vcpu, mem, net, ebs, od), ...])
FAMILIES = {
    "t3": (15, [
        ("t3.nano",    2, 0.5,  "Up to 5",    "Up to 2,085", 0.0052),
        ("t3.micro",   2, 1,    "Up to 5",    "Up to 2,085", 0.0104),
        ("t3.small",   2, 2,    "Up to 5",    "Up to 2,085", 0.0208),
        ("t3.medium",  2, 4,    "Up to 5",    "Up to 2,085", 0.0416),
        ("t3.large",   2, 8,    "Up to 5",    "Up to 2,780", 0.0832),
        ("t3.xlarge",  4, 16,   "Up to 5",    "Up to 2,780", 0.1664),
        ("t3.2xlarge", 8, 32,   "Up to 5",    "Up to 2,780", 0.3328),
    ]),
    "t4g": (20, [
        ("t4g.nano",    2, 0.5,  "Up to 5",    "Up to 2,085", 0.0042),
        ("t4g.micro",   2, 1,    "Up to 5",    "Up to 2,085", 0.0084),
        ("t4g.small",   2, 2,    "Up to 5",    "Up to 2,085", 0.0168),
        ("t4g.medium",  2, 4,    "Up to 5",    "Up to 2,085", 0.0336),
        ("t4g.large",   2, 8,    "Up to 5",    "Up to 2,780", 0.0672),
        ("t4g.xlarge",  4, 16,   "Up to 5",    "Up to 2,780", 0.1344),
        ("t4g.2xlarge", 8, 32,   "Up to 5",    "Up to 2,780", 0.2688),
        ("t4g.4xlarge", 16, 64,  "Up to 5",    "Up to 2,780", 0.5376),
        ("t4g.8xlarge", 32, 128, "Up to 5",    "Up to 2,780", 1.0752),
        ("t4g.16xlarge",64, 256, "Up to 5",    "Up to 2,780", 2.1504),
    ]),
    "m5": (23, [
        ("m5.large",    2, 8,   "Up to 10", "Up to 4,750",  0.096),
        ("m5.xlarge",   4, 16,  "Up to 10", "Up to 4,750",  0.192),
        ("m5.2xlarge",  8, 32,  "Up to 10", "Up to 4,750",  0.384),
        ("m5.4xlarge",  16, 64, "Up to 10", "Up to 4,750",  0.768),
        ("m5.8xlarge",  32, 128,"Up to 10", "Up to 6,800",  1.536),
        ("m5.12xlarge", 48, 192,"Up to 10", "Up to 9,500",  2.304),
        ("m5.16xlarge", 64, 256,"Up to 20", "Up to 13,600", 3.072),
        ("m5.24xlarge", 96, 384,"Up to 25", "Up to 19,000", 4.608),
    ]),
    "c7g": (25, [
        ("c7g.medium",  1, 2,   "Up to 12.5", "Up to 10", 0.0363),
        ("c7g.large",   2, 4,   "Up to 12.5", "Up to 10", 0.0725),
        ("c7g.xlarge",  4, 8,   "Up to 12.5", "Up to 10", 0.145),
        ("c7g.2xlarge", 8, 16,  "Up to 15",   "Up to 10", 0.29),
        ("c7g.4xlarge", 16, 32, "Up to 15",   "Up to 10", 0.58),
        ("c7g.8xlarge", 32, 64, "Up to 15",   "Up to 10", 1.16),
        ("c7g.12xlarge",48, 96, "Up to 22.5", "Up to 15", 1.74),
        ("c7g.16xlarge",64, 128,"Up to 30",   "Up to 20", 2.32),
    ]),
    "c6in": (30, [
        ("c6in.large",    2, 4,   "Up to 25",  "Up to 25", 0.1156),
        ("c6in.xlarge",   4, 8,   "Up to 30",  "Up to 25", 0.2312),
        ("c6in.2xlarge",  8, 16,  "Up to 40",  "Up to 25", 0.4624),
        ("c6in.4xlarge",  16, 32, "Up to 50",  "Up to 25", 0.9248),
        ("c6in.8xlarge",  32, 64, "Up to 50",  "Up to 25", 1.8496),
        ("c6in.12xlarge", 48, 96, "Up to 75",  "Up to 37.5", 2.7744),
        ("c6in.16xlarge", 64, 128,"Up to 100", "Up to 50", 3.6992),
        ("c6in.24xlarge", 96, 192,"Up to 150", "Up to 75", 5.5488),
        ("c6in.32xlarge", 128,256,"Up to 200", "Up to 100", 7.3984),
    ]),
    "r5": (35, [
        ("r5.large",    2, 16,  "Up to 10", "Up to 4,750",  0.126),
        ("r5.xlarge",   4, 32,  "Up to 10", "Up to 4,750",  0.252),
        ("r5.2xlarge",  8, 64,  "Up to 10", "Up to 4,750",  0.504),
        ("r5.4xlarge",  16, 128,"Up to 10", "Up to 4,750",  1.008),
        ("r5.8xlarge",  32, 256,"Up to 10", "Up to 6,800",  2.016),
        ("r5.12xlarge", 48, 384,"Up to 10", "Up to 9,500",  3.024),
        ("r5.16xlarge", 64, 512,"Up to 20", "Up to 13,600", 4.032),
        ("r5.24xlarge", 96, 768,"Up to 25", "Up to 19,000", 6.048),
    ]),
}

# user-contract flagship our-price overrides (their exact published numbers)
OVERRIDES = {"m5.2xlarge": "0.2956", "c6in.4xlarge": "0.6473"}

def row(size, vcpu, mem, net, ebs, od, disc):
    our = OVERRIDES.get(size, our_price(od, disc))
    return (
        '<tr>\n'
        f'<td class="inst">{size}</td>\n'
        f'<td class="num" data-sort="{vcpu}">{vcpu} vCPU</td>\n'
        f'<td class="num">{mem} GiB</td>\n'
        f'<td class="num">{net} Gbps</td>\n'
        f'<td class="num">{ebs} Mbps</td>\n'
        f'<td class="num od-price" data-od="{od}">${fmt(od)}</td>\n'
        f'<td class="num our-price" data-h="{our}">${fmt(our)}</td>\n'
        f'<td class="num"><span class="sav sav--{disc}">{disc}% OFF</span></td>\n'
        '</tr>'
    )

for fam, (disc, sizes) in FAMILIES.items():
    print(f"===== {fam} ({disc}%) =====")
    for s in sizes:
        size, vcpu, mem, net, ebs, od = s
        print(row(size, vcpu, mem, net, ebs, od, disc))
    print()

# sanity: flagship rows per the user's contract
print("----- flagship sanity -----")
checks = {
    "t3.xlarge": (0.1664, 0.1414), "t4g.2xlarge": (0.2688, 0.2150),
    "m5.2xlarge": (0.3840, 0.2956), "c7g.4xlarge": (0.5800, 0.4350),
    "c6in.4xlarge": (0.9248, 0.6473), "r5.8xlarge": (2.0160, 1.3104),
}
for fam, (disc, sizes) in FAMILIES.items():
    for size, vcpu, mem, net, ebs, od in sizes:
        if size in checks:
            exp_od, exp_our = checks[size]
            got = our_price(od, disc)
            print(size, "od:", od, "expect", exp_od, "our:", got, "expect", exp_our, "OK" if str(got) == str(Decimal(str(exp_our))) else "MISMATCH")
